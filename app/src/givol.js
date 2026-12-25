// givol.js - runtime sampler for gibake volumes (three r187, WebGL2). 2 samplers per material.
//   const gi = await loadGI('gi/gi.json');           // gi.bin is resolved next to it (.bin may be served gzipped)
//   applyGI(material, gi);                           // Standard/Physical; keeps an earlier onBeforeCompile
//   gi.setSun(sunDirTowardSun);                      // picks and blends the two nearest baked suns
//   gi.uniforms.uSunColor.value.copy(light.color).multiplyScalar(light.intensity);
//   gi.uniforms.uLampOn.value = 1;                   // lamps: direct + bounce are baked (c in candela)
// Units: giSky factor 0..1 ; giSun irradiance per unit perpendicular sun irradiance ; giLamp irradiance.
import * as THREE from 'three';

async function getBuf(url) {
  const r = await fetch(url); if (!r.ok) throw new Error('loadGI: ' + r.status + ' ' + url);
  let b = new Uint8Array(await r.arrayBuffer());
  if (b[0] === 0x1f && b[1] === 0x8b) b = new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
  return b;
}

export async function loadGI(url, binUrl) {
  const r = await fetch(url); if (!r.ok) throw new Error('loadGI: ' + r.status + ' ' + url);
  const meta = await r.json();
  return makeGI(meta, await getBuf(binUrl || new URL(meta.bin, new URL(url, location.href)).href));
}

export function makeGI(meta, bin) {
  if (bin.length < meta.bytes) throw new Error('loadGI: gi.bin truncated');
  const [nx, ny, nz] = meta.dim, n = nx * ny * nz, ns = meta.suns.length, nl = 3 + ns;
  const ch = Object.fromEntries(meta.channels.map(c => [c.name, c]));
  const W = nx, H = ny * nl, out = new Uint8Array(n * nl * 4); // layers stacked along y: sky, lamp, lampDir, sun0..
  const clamp = v => v < 0 ? 0 : v > 255 ? 255 : v + .5 | 0;
  const lampOff = ch.lamp.offset;
  const put = (layer, f) => { // f(i,o) writes rgba of probe i at out[o]
    for (let z = 0, i = 0; z < nz; z++) for (let y = 0; y < ny; y++) { let o = (z * W * H + (y + layer * ny) * W) * 4; for (let x = 0; x < nx; x++, i++, o += 4) f(i, o); }
  };
  const raw = (c) => { const b = c.fmt === 'rgb8' ? 3 : 4, off = c.offset; return (i, o) => { const s = off + i * b; out[o] = bin[s]; out[o + 1] = bin[s + 1]; out[o + 2] = bin[s + 2]; out[o + 3] = b === 4 ? bin[s + 3] : 255; }; };
  put(0, raw(ch.sky)); put(1, raw(ch.lamp)); put(2, raw(ch.lampDir));
  for (let k = 0; k < ns; k++) {
    const c = ch['sun' + k];
    if (c.fmt === 'rgba8') put(3 + k, raw(c));
    else put(3 + k, (i, o) => { // ycc16: 8 bit luma + 4+4 bit relative chroma, vertical L1 shared (lamp.a)
      const y = bin[c.offset + i * 2], q = bin[c.offset + i * 2 + 1], co = ((q >> 4) - 7) / 7 * .6 * y, cg = ((q & 15) - 7) / 7 * .4 * y;
      const t = y - cg * .5, eg = y + cg * .5;
      out[o] = clamp(t + co * .5); out[o + 1] = clamp(eg); out[o + 2] = clamp(t - co * .5); out[o + 3] = bin[lampOff + i * 4 + 3];
    });
  }
  const vol = new THREE.Data3DTexture(out, W, H, nz);
  vol.format = THREE.RGBAFormat; vol.type = THREE.UnsignedByteType; vol.minFilter = vol.magFilter = THREE.LinearFilter;
  vol.generateMipmaps = false; vol.unpackAlignment = 1; vol.needsUpdate = true;
  const cb = new Uint8Array(n * 8); // two texels per cell along x: wall positions, snap bits per side
  for (let i = 0; i < n; i++) { const s = ch.cell.offset + i * 4, e = ch.sides.offset + i * 3; for (let k = 0; k < 4; k++) cb[i * 8 + k] = bin[s + k]; for (let k = 0; k < 3; k++) cb[i * 8 + 4 + k] = bin[e + k]; }
  const cell = new THREE.Data3DTexture(cb, nx * 2, ny, nz);
  cell.format = THREE.RGBAFormat; cell.type = THREE.UnsignedByteType; cell.minFilter = cell.magFilter = THREE.NearestFilter;
  cell.generateMipmaps = false; cell.unpackAlignment = 1; cell.needsUpdate = true;
  const V3 = a => new THREE.Vector3(...a);
  const uniforms = {
    tGiVol: { value: vol }, tGiCell: { value: cell },
    uGiMin: { value: V3(meta.min) }, uGiStep: { value: new THREE.Vector3(meta.size[0] / nx, meta.size[1] / ny, meta.size[2] / nz) }, uGiDim: { value: V3(meta.dim) },
    uGiScale: { value: new THREE.Vector4(nl, meta.skyScale, meta.lampScale, meta.groundLum) },
    uGiA: { value: 0 }, uGiB: { value: 0 }, uGiMix: { value: 0 }, uGiSunScale: { value: new THREE.Vector2(1, 1) }, uGiOpenSun: { value: new THREE.Vector3() },
    uSunColor: { value: new THREE.Color(0, 0, 0) }, uLampOn: { value: 0 }, uGiStrength: { value: 1 }, // 0 = GI off (open sky)
  };
  const dirs = meta.suns.map(s => V3(s.dir).normalize());
  const gi = {
    meta, textures: { vol, cell }, uniforms, suns: dirs,
    setLayers(a, b, mix) { // explicit layer indices
      const A = meta.suns[a], B = meta.suns[b]; if (!A || !B) return gi;
      uniforms.uGiA.value = a; uniforms.uGiB.value = b; uniforms.uGiMix.value = mix;
      uniforms.uGiSunScale.value.set(A.scale, B.scale); uniforms.uGiOpenSun.value.set(...A.open).lerp(V3(B.open), mix); return gi;
    },
    setSun(d) { // the consecutive pair whose arc lies closest to d (suns are baked in time order)
      if (dirs.length < 2) return gi.setLayers(0, 0, 0);
      let best = 1e9, a = 0, m = 0; const p = new THREE.Vector3(), q = d.clone().normalize(), e = new THREE.Vector3();
      for (let i = 0; i + 1 < dirs.length; i++) { e.copy(dirs[i + 1]).sub(dirs[i]); const t = Math.min(1, Math.max(0, p.copy(q).sub(dirs[i]).dot(e) / Math.max(e.lengthSq(), 1e-9))); const c = p.copy(dirs[i]).addScaledVector(e, t).normalize().distanceToSquared(q); if (c < best) { best = c; a = i; m = t; } }
      return gi.setLayers(a, a + 1, m);
    },
    dispose() { vol.dispose(); cell.dispose(); },
  };
  return gi.setLayers(0, 0, 0);
}

export const GI_GLSL = /* glsl */`
#ifndef GIVOL
#define GIVOL
uniform highp sampler3D tGiVol;   // sky | lamp | lampDir | sun0.. stacked along y, linear
uniform highp sampler3D tGiCell;  // per cell wall position on each axis, nearest
uniform vec3 uGiMin, uGiStep, uGiDim, uGiOpenSun, uSunColor;
uniform vec4 uGiScale;            // layers, sky scale, lamp scale, ground luminance
uniform int uGiA, uGiB;
uniform float uGiMix, uLampOn, uGiStrength;
uniform vec2 uGiSunScale;
// Lookup position in probe space. xyz = texel coordinate, w = weight inside the volume.
// Where a wall crosses the cell the coordinate snaps to the probes on the fragment's own side.
vec4 giCoord( vec3 p, vec3 N ) {
	vec3 toCam = cameraPosition - p; // the pull grows with the pixel footprint: distant floor pixels must not read behind a thin wall
	vec3 q = p + N * 0.22 * min( uGiStep.x, min( uGiStep.y, uGiStep.z ) ) + toCam * ( ( 0.04 + min( length( fwidth( p ) ), 0.6 ) ) / max( length( toCam ), 0.7 ) );
	vec3 t = ( q - uGiMin ) / uGiStep - 0.5;
	vec3 e = min( t + 0.5, uGiDim - 0.5 - t ); e.y = uGiDim.y - 0.5 - t.y;
	float w = smoothstep( 0.0, 2.0, min( e.x, min( e.y, e.z ) ) );
	t = clamp( t, vec3( 0.0 ), uGiDim - 1.001 );
	vec3 c = floor( t ), f = t - c;
	ivec3 ci = ivec3( int( c.x ) * 2, int( c.y ), int( c.z ) );
	vec4 s = floor( texelFetch( tGiCell, ci, 0 ) * 255.0 + 0.5 );
	vec3 k = s.xyz / 127.0 - 0.5;
	k.y += ( floor( s.w / 16.0 ) - 8.0 ) * 0.125 * ( f.x - 0.5 ) + ( mod( s.w, 16.0 ) - 8.0 ) * 0.125 * ( f.z - 0.5 );
	if ( min( s.x, min( s.y, s.z ) ) < 254.5 ) {
		ivec3 eb = ivec3( texelFetch( tGiCell, ci + ivec3( 1, 0, 0 ), 0 ).rgb * 255.0 + 0.5 );
		ivec3 hi = ivec3( greaterThanEqual( f, k ) ) * ivec3( lessThan( s.xyz, vec3( 254.5 ) ) );
		int m = ( eb.x | ( eb.y << 8 ) | ( eb.z << 16 ) ) >> ( 3 * ( hi.x + 2 * hi.y + 4 * hi.z ) );
		f = mix( f, vec3( hi ), bvec3( ( m & 1 ) != 0, ( m & 2 ) != 0, ( m & 4 ) != 0 ) );
	}
	return vec4( c + f, w );
}
vec4 giCoordL( vec3 p, vec3 N ) { vec3 t = ( p + N * 0.22 * min( uGiStep.x, min( uGiStep.y, uGiStep.z ) ) - uGiMin ) / uGiStep - 0.5, e = min( t + 0.5, uGiDim - 0.5 - t ); e.y = uGiDim.y - 0.5 - t.y; return vec4( clamp( t, vec3( 0.0 ), uGiDim - 1.001 ), smoothstep( 0.0, 2.0, min( e.x, min( e.y, e.z ) ) ) ); } // tanpa jepitan dinding: halus
vec4 giTap( vec3 t, float layer ) { // t stays inside texel centres, so layers never bleed into each other
	return textureLod( tGiVol, vec3( t.x + 0.5, t.y + 0.5 + layer * uGiDim.y, t.z + 0.5 ) / vec3( uGiDim.x, uGiDim.y * uGiScale.x, uGiDim.z ), 0.0 );
}
vec3 giDir( vec3 c ) { return ( c * 255.0 - 127.0 ) / 127.0; }
// L1 irradiance reconstruction that stays positive (Geomerics / Enlighten). r = |L1|/L0 in 0..1
float giL1( vec3 m, vec3 N ) {
	float r = min( length( m ), 0.98 ); if ( r < 1e-3 ) return 1.0;
	float q = 0.5 + 0.5 * dot( m, N ) / max( length( m ), 1e-4 ), a = ( 1.0 - r ) / ( 1.0 + r ), p = 1.0 + 2.0 * r;
	return a + ( 1.0 - a ) * ( p + 1.0 ) * pow( max( q, 1e-4 ), p );
}
vec4 giSkyRaw( vec4 t ) { vec4 s = giTap( t.xyz, 0.0 ); return vec4( giDir( s.yzw ), s.x * s.x * uGiScale.y ); }
float giSkyEval( vec4 s, float w, vec3 N ) {
	float g = uGiScale.w, open = ( 0.5 + 0.5 * g ) * giL1( vec3( 0.0, 0.5 * ( 1.0 - g ) / ( 1.0 + g ), 0.0 ), N );
	return mix( 1.0, clamp( s.w * giL1( s.xyz, N ) / open, 0.0, 1.0 ), w * uGiStrength );
}
float giSunV( float a, float ny ) { return max( 0.1, 1.0 + 2.0 * ( a * 255.0 - 127.0 ) / 127.0 * ny ); }
vec3 giSunT( vec4 t, vec3 N ) {
	vec4 a = giTap( t.xyz, 3.0 + float( uGiA ) ), b = giTap( t.xyz, 3.0 + float( uGiB ) );
	vec3 e = mix( a.rgb * a.rgb * ( uGiSunScale.x * giSunV( a.a, N.y ) ), b.rgb * b.rgb * ( uGiSunScale.y * giSunV( b.a, N.y ) ), uGiMix );
	return mix( uGiOpenSun * ( 1.0 - N.y ), e, t.w ) * uGiStrength;
}
vec3 giLampT( vec4 t, vec3 N ) {
	vec3 c = giTap( t.xyz, 1.0 ).rgb;
	return c * c * ( uGiScale.z * giL1( giDir( giTap( t.xyz, 2.0 ).rgb ), N ) * t.w );
}
vec3 giSky( vec3 worldPos, vec3 N ) { vec4 t = giCoord( worldPos, N ); return vec3( giSkyEval( giSkyRaw( t ), t.w, N ) ); }
vec3 giSun( vec3 p, vec3 N ) { return giSunT( giCoord( p, N ), N ); }
vec3 giLamp( vec3 p, vec3 N ) { return giLampT( giCoord( p, N ), N ); }
#endif
`;

const VPARS = 'varying vec3 vGiPos;\n';
const VMAIN = /* glsl */`
	{ vec4 giW = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		giW = batchingMatrix * giW;
	#endif
	#ifdef USE_INSTANCING
		giW = instanceMatrix * giW;
	#endif
	vGiPos = ( modelMatrix * giW ).xyz; }
`;
// after lights_fragment_maps: irradiance, iblIrradiance, radiance and clearcoatRadiance are all known
const FMAIN = /* glsl */`
#if defined( RE_IndirectDiffuse )
	{
		vec3 giN = inverseTransformDirection( geometryNormal, viewMatrix );
		vec3 giNg = inverseTransformDirection( nonPerturbedNormal, viewMatrix );
		vec4 giT = giCoord( vGiPos, giNg );
		vec4 giS = giSkyRaw( giT );
		float giOcc = giSkyEval( giS, giT.w, giN );
		irradiance *= giOcc; iblIrradiance *= giOcc;
		vec3 giE = uSunColor * giSunT( giT, giN );
		if ( uLampOn > 0.0 ) giE += uLampOn * giLampT( giT, giN );
		irradiance += giE;
		#if defined( RE_IndirectSpecular )
			// visibility toward the (roughness bent) reflection vector; smooth surfaces get a tighter lobe
			vec3 giR = normalize( mix( reflect( - inverseTransformDirection( geometryViewDir, viewMatrix ), giN ), giN, material.roughness * material.roughness ) );
			float giSpec = giSkyEval( giS, giT.w, giR );
			giSpec *= mix( smoothstep( 0.0, 0.6, giSpec ), 1.0, material.roughness );
			radiance = radiance * giSpec + giE * RECIPROCAL_PI * 0.6;
			clearcoatRadiance *= giSpec;
		#endif
	}
#endif
`;
const inject = (src, marker, code, name) => {
  if (!src.includes(marker)) { console.warn('applyGI: ' + marker + ' missing in ' + name + ', GI not applied'); return null; }
  return src.replace(marker, marker + '\n' + code);
};

export function applyGI(material, gi) {
  if (material.userData.giApplied) { material.userData.giApplied.gi = gi; material.needsUpdate = true; return material; }
  const st = { gi }, prev = material.onBeforeCompile, prevKey = material.customProgramCacheKey;
  Object.defineProperty(material.userData, 'giApplied', { value: st, enumerable: false, configurable: true });
  material.onBeforeCompile = function (shader, renderer) {
    if (prev) prev.call(this, shader, renderer);
    const v = inject(shader.vertexShader, '#include <project_vertex>', VMAIN, 'vertex shader');
    const f = inject(shader.fragmentShader, '#include <lights_fragment_maps>', FMAIN, 'fragment shader');
    if (!v || !f) return;
    Object.assign(shader.uniforms, st.gi.uniforms);
    shader.vertexShader = VPARS + v;
    const g = shader.fragmentShader.includes('#define GIVOL') ? '' : GI_GLSL;
    shader.fragmentShader = f.replace('#include <common>', '#include <common>\n' + VPARS + g);
  };
  // three's default key prints this.onBeforeCompile, which is now the wrapper, so add the wrapped function itself
  material.customProgramCacheKey = function () { return prevKey.call(this) + '|' + (prev ? prev.toString() : '') + '|givol1'; };
  material.needsUpdate = true;
  return material;
}

/* gibake cfg.json, beyond the required fields:
   half:true (2 byte suns), bounces, rays, indoorMul (dense rays for dark probes, 16), denoise (passes, 4), threads (2),
   lampClear (m, shadow rays stop this far from the lamp so its own housing does not block it, 0.2), dump:1 (raw float32),
   lamps[].rt:1 = the lamp is lit at runtime by a real light, bake only its bounce.
   Suns must be listed in time order. Probes sit at min + (i+0.5)*size/dim.
   Scene flags: 1 translucent (45%), 2 foliage (50%), 4 single sheet (back side is not "inside a solid"). */
