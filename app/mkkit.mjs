// Tulis src/kit.js sesuai mode proyek: legacy-kig memakai modul KIG asli, selain itu generator generik.
import fs from 'fs'; const PJ = JSON.parse(fs.readFileSync('src/_project.json', 'utf8')); const L = PJ.mode === 'legacy-kig';
const m = L ? ['./building.js', './site.js', './eks.js', './dak.js'] : ['./gen/portal.js', './gen/site.js', './gen/eks.js', './gen/dak.js'];
fs.writeFileSync('src/kit.js', `// dibuat mkkit.mjs (mode ${PJ.mode || 'generik'})\nexport { buildNew, doorLeaf, CATS } from '${m[0]}';\nexport { buildSite, gateLeaf, SITECATS } from '${m[1]}';\nexport { buildEks, EKSCATS, RENOV, RMIN, EKSBOX } from '${m[2]}';\nexport { buildDak, DAKCAT, DAKBOX, DAK } from '${m[3]}';\n`);
console.log('kit', L ? 'legacy' : 'generik');
