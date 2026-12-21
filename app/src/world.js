import { P, sheetY } from './params.js';
const B = (x0, x1, z0, z1, y0, y1) => ({ x0, x1, z0, z1, y0, y1 });
// kotak tabrakan; pintu dinamis
class WorldK { constructor(S) { this.S = S; this.limit = [-60, 120, -34, 84.6]; this.door = { b: 0, a: 0, g: 0 }; const D = P.door, w = .12; const st = this.st = [];
    const wall = (x0, x1, z0, z1, y1 = 6, y0 = 0) => st.push(B(Math.min(x0, x1) - (x0 === x1 ? w : 0), Math.max(x0, x1) + (x0 === x1 ? w : 0), Math.min(z0, z1) - (z0 === z1 ? w : 0), Math.max(z0, z1) + (z0 === z1 ? w : 0), y0, y1));
    wall(19, D.x0, 22, 22); wall(D.x1, 40, 22, 22); wall(40, 40, 22, 82); wall(19, 40, 52, 52); st[st.length - 1].back = 1; wall(19, 19, 22, 22.35); wall(19, 19, 27.85, 82); wall(1, 1, 22, 82); wall(1, 12.2, 22, 22); wall(17.2, 19, 22, 22); wall(1, 7, 58, 58); wall(13, 19, 58, 58); wall(1, 40, 82, 82);
    for (const x of [19, 40]) for (const z of [22, 28, 34, 40, 46, 52]) st.push(B(x - .24, x + .24, z - .18, z + .18, 0, 13)); for (let z = 22.3; z < 82; z += 5.9) { st.push(B(1, 1.4, z - .1, z + .1, 0, 13)); }
    const hut = (x0, x1, z0, z1) => st.push(B(x0 - .1, x1 + .1, z0 - .1, z1 + .1, 0, 3.4)); hut(4, 10, 12, 22); hut(10, 15, 17, 22); hut(22.1, 25.1, 1, 5); hut(1.7, 5.85, 1.1, 5.15); hut(6.9, 10.35, 1.1, 4.15); hut(34.6, 39.9, 14.15, 17);
    wall(0, 26.6, 0, 0, 3); wall(37.4, 40, 0, 0, 3); wall(0, 0, 0, 85, 3); wall(40, 40, 0, 17, 3); wall(0, 40, 85, 85, 3); for (const x of [11.5, 15.5, 19.4]) for (const z of [1.3, 6.8]) st.push(B(x - .06, x + .06, z - .06, z + .06, 0, 2.8)); st.push(B(12.0, 14.0, 1.6, 5.9, 0, 1.6));
    this.D = [B(19, D.x0, 16.88, 17.12, 0, 6), B(D.x1, 40, 16.88, 17.12, 0, 6), B(18.88, 19.12, 17, 22, 0, 6), B(39.88, 40.12, 17, 22, 0, 6), B(18.76, 19.24, 16.82, 17.18, 0, 13), B(39.76, 40.24, 16.82, 17.18, 0, 13)]; this.props = []; }
  boxes() { const D = P.door, a = this.st.filter(b => !(b.back && this.S.back !== 'closed' && this.S.stage > .7)).concat(this.props); if (this.S.opt === 'D') a.push(...this.D); if (this.S.stage < 1.5) return this.S.stage > .75 ? a : this.S.stage < -.09 ? a.filter(b => b.z1 < 16.5 || b.x1 < 18.5).concat(this.eks || []) : a.filter(b => b.z1 < 16.5 || b.x1 < 18.5); const dz = (z, t) => a.push(B(D.x0 + t * 6, D.x1 + t * 6, z - .26, z - .1, 0, 5)); dz(22, this.door.b); if (this.S.opt === 'D') dz(17, this.door.a); const g = this.door.g; if (g < .95) a.push(B(27, 37 - 10 * g, .2, .4, 0, 2.6)); return a; }
  hit(q, r) { for (const b of this._c || (this._c = this.boxes())) if (q.x > b.x0 - r && q.x < b.x1 + r && q.z > b.z0 - r && q.z < b.z1 + r && q.y > b.y0 - r && q.y < b.y1 + r) return true; return q.z > 16 && q.z < 82 && q.x > 1 && q.x < 41 && q.y > sheetY(q.x) - .3 && q.x > 19; }
  tick() { this._c = null; } }
const insideK = (p, opt, eks) => (p.x > 19 && p.x < 40 && p.z > (eks ? 52.3 : opt === 'D' ? 17 : 22) && p.z < 82 && p.y < 15) || (p.x > 1 && p.x < 19 && p.z > 22 && p.z < 82 && p.y < 14);

import * as GW from './genscene.js'; import { LEGACY } from './project.js';
export const World = LEGACY ? WorldK : GW.World; export const inside = LEGACY ? insideK : GW.inside;
