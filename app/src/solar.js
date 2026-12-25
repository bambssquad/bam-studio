import * as THREE from 'three';
import { LOK as P } from './P.js';
const D2R = Math.PI / 180, th = P.theta * D2R;
export function solar(doy, hour) { // WIB -> {el, az (dari utara searah jarum jam), dir lokal}
  const B = (360 / 365) * (doy - 81) * D2R, eot = 9.87 * Math.sin(2 * B) - 7.53 * Math.cos(B) - 1.5 * Math.sin(B); const lst = hour + (4 * (P.lon - 105) + eot) / 60; const ha = (lst - 12) * 15 * D2R, dec = 23.45 * D2R * Math.sin(B), la = P.lat * D2R;
  const se = Math.sin(la) * Math.sin(dec) + Math.cos(la) * Math.cos(dec) * Math.cos(ha), el = Math.asin(se); let az = Math.atan2(Math.sin(ha), Math.cos(ha) * Math.sin(la) - Math.tan(dec) * Math.cos(la)) + Math.PI; const e = Math.sin(az) * Math.cos(el), n = Math.cos(az) * Math.cos(el);
  return { el: el / D2R, az: az / D2R, dir: new THREE.Vector3(e * Math.cos(th) - n * Math.sin(th), se, -e * Math.sin(th) - n * Math.cos(th)) }; }
