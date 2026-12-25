// paket aset: [u32 panjang header][JSON {nama:[offset,panjang]}][data]
const F = new Map(), urls = new Map(); let got = 0, tot = 1; export const prog = { f: null, set(t) { tot = t; got = 0; } };
const T = { webp: 'image/webp', json: 'application/json', glb: 'model/gltf-binary' };
const LUT = new Uint8Array(256); 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/'.split('').forEach((c, i) => LUT[c.charCodeAt(0)] = i);
const b64 = (a) => { let n = a.length; while (n && (a[n - 1] === 61 || a[n - 1] < 33)) n--; const o = new Uint8Array(n * 3 >> 2); let j = 0; for (let i = 0; i < n; i += 4) { const v = LUT[a[i]] << 18 | LUT[a[i + 1]] << 12 | LUT[a[i + 2]] << 6 | LUT[a[i + 3]]; o[j++] = v >> 16; o[j++] = v >> 8 & 255; o[j++] = v & 255; } return o; };
export const drop = () => { F.clear(); for (const u of urls.values()) URL.revokeObjectURL(u); urls.clear(); };
export async function loadPack(url, size, onp) { const r = await fetch(url); if (!r.ok) throw new Error(`${r.status} ${url}`); let buf; if (r.body && r.body.getReader) { const rd = r.body.getReader(), ch = []; let n = 0; for (; ;) { const { done, value } = await rd.read(); if (done) break; ch.push(value); n += value.length; got += value.length; onp ? onp(Math.min(1, n / size)) : prog.f && prog.f(Math.min(1, got / tot)); } buf = new Uint8Array(n); let o = 0; for (const c of ch) { buf.set(c, o); o += c.length; } } else buf = new Uint8Array(await r.arrayBuffer()); buf = b64(buf); const hl = new DataView(buf.buffer).getUint32(0, true), H = JSON.parse(new TextDecoder().decode(buf.subarray(4, 4 + hl))); for (const k in H) F.set(k, buf.subarray(4 + hl + H[k][0], 4 + hl + H[k][0] + H[k][1])); }
export const bytes = (n) => { const b = F.get(n); if (!b) throw new Error('aset hilang: ' + n); return b; }; export const has = (n) => F.has(n); export const put = (n, u8) => F.set(n, u8); export const json = (n) => JSON.parse(new TextDecoder().decode(bytes(n)));
export const url = (n) => { if (!urls.has(n)) urls.set(n, URL.createObjectURL(new Blob([bytes(n)], { type: T[n.split('.').pop()] || '' }))); return urls.get(n); };
export const buffer = (n) => { const b = bytes(n); return b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength); };
export const gunzip = async (n) => new Uint8Array(await new Response(new Blob([bytes(n)]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());

export const daftar = (a) => [...F.keys()].filter(k => k.startsWith(a));
