// Paket aset: aset generik (app/assets) + aset proyek ($PROJ/assets: ctx, gi, dwg, gal, vid). File proyek menimpa generik.
import fs from 'fs'; import path from 'path';
const ext = process.argv[2] || 'bin', out = 'dist/assets', PRJ = (process.env.PROJ || '../projects/kig') + '/assets';
fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out + '/font', { recursive: true }); fs.mkdirSync(out + '/dwg');
const root = (f) => fs.existsSync(path.join(PRJ, f)) ? PRJ : 'assets';
const ls = (d) => { const S = new Set(); for (const r of ['assets', PRJ]) { const p = path.join(r, d); if (fs.existsSync(p)) for (const f of fs.readdirSync(p)) if ((/\.(webp|json|glb)$/.test(f) || (d === 'imp' && /\.bin$/.test(f))) && !/CREDITS|char_info/.test(f)) S.add(d + '/' + f); } return [...S].sort(); };
const has = (f) => fs.existsSync(path.join(root(f), f));
const gi = (k) => has(`gi/${k}/gi.json`) && has(`gi/${k}/gi.bin`) ? [`gi/${k}/gi.json`, `gi/${k}/gi.bin`] : [];
const GP = gi('P'), IMP = ls('imp'); const G = { base: [...ls('ctx'), ...ls('sky'), ...GP, ...IMP], basel: [...ls('ctx'), ...ls('skyl'), ...GP, ...IMP, 'tex/index.json', ...ls('tex/512')], dyn: [...ls('char'), ...ls('prop')], gid: gi('D'), gie: [...gi('E'), ...gi('O')], veg: ls('veg'), vegl: [...ls('veg').filter(f => !/_hi\./.test(f)), ...ls('vegm')], tex1k: ['tex/index.json', ...ls('tex/1k')], tex2k: ['tex/index.json', 'tex/1k/water_n_n.webp', ...ls('tex/2k')] }; const S = {};
const GII = fs.existsSync(PRJ + '/gi') ? fs.readdirSync(PRJ + '/gi').filter(d => /^i_/.test(d)).flatMap(gi) : []; if (GII.length || ls('propi').length) { const X = [...ls('propi'), ...GII, ...(has('texi/index.json') ? ['texi/index.json'] : [])]; G.int = [...X, ...ls('texi/1k'), ...ls('lm')]; G.intl = [...X, ...ls('texi/512'), ...ls('lml')]; }
for (const [k, L] of Object.entries(G)) { if (!L.length) continue; const H = {}, D = []; let o = 0; for (const f of L) { const b = fs.readFileSync(path.join(root(f), f)); H[f] = [o, b.length]; D.push(b); o += b.length; const p = (4 - o % 4) % 4; if (p) { D.push(Buffer.alloc(p)); o += p; } } let h = Buffer.from(JSON.stringify(H)); const p = (4 - (h.length) % 4) % 4; h = Buffer.concat([h, Buffer.alloc(p, 32)]); const l = Buffer.alloc(4); l.writeUInt32LE(h.length); const b = Buffer.from(Buffer.concat([l, h, ...D]).toString('base64')); fs.writeFileSync(`${out}/${k}.${ext}`, b); S[k] = b.length; }
fs.copyFileSync('assets/font/archivo.woff2', out + '/font/archivo.woff2');
for (const d of ['dwg', 'gal', 'vid']) { const p = path.join(PRJ, d); if (fs.existsSync(p)) fs.cpSync(p, path.join(out, d), { recursive: true }); else fs.mkdirSync(path.join(out, d), { recursive: true }); }
fs.writeFileSync('dist/sizes.json', JSON.stringify(S)); console.log(S);
