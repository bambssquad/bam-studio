var Pt={base:2010576,basel:3841504,dyn:4135564,gid:1407624,gie:2801452,veg:5382872,vegl:3522632,tex1k:5216652,tex2k:22275244};var Rp=0,gh=1,Cp=2;var nr=1,Pp=2,Zr=3,On=0,Qt=1,en=2,ir=0,Qr=1,bh=2,xh=3,vh=4,Lp=5;var sr=100,Ip=101,Dp=102,Fp=103,Np=104,kp=200,Up=201,Op=202,Bp=203,_h=204,yh=205,zp=206,Gp=207,Hp=208,Vp=209,Wp=210,qp=211,Xp=212,Kp=213,jp=214,xc=0,vc=1,_c=2,Ir=3,yc=4,Mc=5,Sc=6,wc=7,Mh=0,Yp=1,Jp=2,ii=0,Sh=1,wh=2,Eh=3,Th=4,Ah=5,Rh=6,Ch=7,nh="attached",$p="detached",Ph=300,rr=301,ea=302,Kc=303,jc=304,Rn=1e3,$n=1001,Dr=1002,It=1003,Yc=1004;var ar=1005;var Ut=1006,ta=1007;var Mn=1008;var gn=1009,Lh=1010,Ih=1011,na=1012,Jc=1013,_i=1014,jn=1015,Ln=1016,$c=1017,Zc=1018,ss=1020,Dh=35902,Fh=35899,Nh=1021,kh=1022,bn=1023,Yi=1026,yi=1027,Qc=1028,el=1029,Cs=1030,tl=1031;var nl=1033,po=33776,mo=33777,go=33778,bo=33779,il=35840,sl=35841,rl=35842,al=35843,ol=36196,cl=37492,ll=37496,ul=37488,hl=37489,xo=37490,dl=37491,fl=37808,pl=37809,ml=37810,gl=37811,bl=37812,xl=37813,vl=37814,_l=37815,yl=37816,Ml=37817,Sl=37818,wl=37819,El=37820,Tl=37821,Al=36492,Rl=36494,Cl=36495,Pl=36283,Ll=36284,vo=36285,Il=36286,Dl=2200,Zp=2201,Qp=2202,Ks=2300,js=2301,gc=2302,ih=2303,Ws=2400,qs=2401,ka=2402,Fl=2500,em=2501,Uh=0,_o=1,ia=2,Nl=3200;var kl=0,tm=1,Mi="",jt="srgb",Cn="srgb-linear",Ua="linear",Tt="srgb";var yo=0,bc=7680,Oh=7681;var Bh=34055,zh=34056;var Ul=517;var Ol=519,nm=512,im=513,sm=514,Gh=515,rm=516,am=517,Hh=518,Vh=519,Wh=35044;var qh="300 es",Zn=2e3,ws=2001;function d0(s){for(let e=s.length-1;e>=0;--e)if(s[e]>=65535)return!0;return!1}function f0(s){return ArrayBuffer.isView(s)&&!(s instanceof DataView)}function Fr(s){return document.createElementNS("http://www.w3.org/1999/xhtml",s)}function om(){let s=Fr("canvas");return s.style.display="block",s}var Ff={},Nr=null;function Oa(...s){let e="THREE."+s.shift();Nr?Nr("log",e,...s):console.log(e,...s)}function cm(s){let e=s[0];if(typeof e=="string"&&e.startsWith("TSL:")){let t=s[1];t&&t.isStackTrace?s[0]+=" "+t.getLocation():s[1]='Stack trace not available. Enable "THREE.Node.captureStackTrace" to capture stack traces.'}return s}function Je(...s){s=cm(s);let e="THREE."+s.shift();if(Nr)Nr("warn",e,...s);else{let t=s[0];t&&t.isStackTrace?console.warn(t.getError(e)):console.warn(e,...s)}}function nt(...s){s=cm(s);let e="THREE."+s.shift();if(Nr)Nr("error",e,...s);else{let t=s[0];t&&t.isStackTrace?console.error(t.getError(e)):console.error(e,...s)}}function Xs(...s){let e=s.join(" ");e in Ff||(Ff[e]=!0,Je(...s))}function lm(s,e,t){return new Promise(function(n,i){function r(){switch(s.clientWaitSync(e,s.SYNC_FLUSH_COMMANDS_BIT,0)){case s.WAIT_FAILED:i();break;case s.TIMEOUT_EXPIRED:setTimeout(r,t);break;default:n()}}setTimeout(r,t)})}var um={[xc]:xc,[_c]:Sc,[yc]:yc,[Ir]:Mc,[vc]:vc,[Sc]:_c,[wc]:wc,[Mc]:Ir},mi=class{addEventListener(e,t){this._listeners===void 0&&(this._listeners={});let n=this._listeners;n[e]===void 0&&(n[e]=[]),n[e].indexOf(t)===-1&&n[e].push(t)}hasEventListener(e,t){let n=this._listeners;return n===void 0?!1:n[e]!==void 0&&n[e].indexOf(t)!==-1}removeEventListener(e,t){let n=this._listeners;if(n===void 0)return;let i=n[e];if(i!==void 0){let r=i.indexOf(t);r!==-1&&i.splice(r,1)}}dispatchEvent(e){let t=this._listeners;if(t===void 0)return;let n=t[e.type];if(n!==void 0){e.target=this;let i=n.slice(0);for(let r=0,a=i.length;r<a;r++)i[r].call(this,e);e.target=null}}},_n=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"],Nf=1234567,Ia=Math.PI/180,Ys=180/Math.PI;function Si(){let s=Math.random()*4294967295|0,e=Math.random()*4294967295|0,t=Math.random()*4294967295|0,n=Math.random()*4294967295|0;return(_n[s&255]+_n[s>>8&255]+_n[s>>16&255]+_n[s>>24&255]+"-"+_n[e&255]+_n[e>>8&255]+"-"+_n[e>>16&15|64]+_n[e>>24&255]+"-"+_n[t&63|128]+_n[t>>8&255]+"-"+_n[t>>16&255]+_n[t>>24&255]+_n[n&255]+_n[n>>8&255]+_n[n>>16&255]+_n[n>>24&255]).toLowerCase()}function dt(s,e,t){return Math.max(e,Math.min(t,s))}function Xh(s,e){return(s%e+e)%e}function p0(s,e,t,n,i){return n+(s-e)*(i-n)/(t-e)}function m0(s,e,t){return s!==e?(t-s)/(e-s):0}function Da(s,e,t){return(1-t)*s+t*e}function g0(s,e,t,n){return Da(s,e,1-Math.exp(-t*n))}function b0(s,e=1){return e-Math.abs(Xh(s,e*2)-e)}function x0(s,e,t){return s<=e?0:s>=t?1:(s=(s-e)/(t-e),s*s*(3-2*s))}function v0(s,e,t){return s<=e?0:s>=t?1:(s=(s-e)/(t-e),s*s*s*(s*(s*6-15)+10))}function _0(s,e){return s+Math.floor(Math.random()*(e-s+1))}function y0(s,e){return s+Math.random()*(e-s)}function M0(s){return s*(.5-Math.random())}function S0(s){s!==void 0&&(Nf=s);let e=Nf+=1831565813;return e=Math.imul(e^e>>>15,e|1),e^=e+Math.imul(e^e>>>7,e|61),((e^e>>>14)>>>0)/4294967296}function w0(s){return s*Ia}function E0(s){return s*Ys}function T0(s){return s>0&&Number.isInteger(s)&&2**Math.round(Math.log2(s))===s}function A0(s){return Math.pow(2,Math.ceil(Math.log(s)/Math.LN2))}function Kh(s){return Math.pow(2,Math.floor(Math.log(s)/Math.LN2))}function R0(s,e,t,n,i){let r=Math.cos,a=Math.sin,o=r(t/2),c=a(t/2),l=r((e+n)/2),u=a((e+n)/2),h=r((e-n)/2),d=a((e-n)/2),f=r((n-e)/2),p=a((n-e)/2);switch(i){case"XYX":s.set(o*u,c*h,c*d,o*l);break;case"YZY":s.set(c*d,o*u,c*h,o*l);break;case"ZXZ":s.set(c*h,c*d,o*u,o*l);break;case"XZX":s.set(o*u,c*p,c*f,o*l);break;case"YXY":s.set(c*f,o*u,c*p,o*l);break;case"ZYZ":s.set(c*p,c*f,o*u,o*l);break;default:Je("MathUtils: .setQuaternionFromProperEuler() encountered an unknown order: "+i)}}function Bl(s){switch(s.constructor){case Uint32Array:return 4294967295;case Uint16Array:return 65535;case Uint8Array:case Uint8ClampedArray:return 255;case Int32Array:return 2147483647;case Int16Array:return 32767;case Int8Array:return 127;default:return}}function jh(s,e){if(e.constructor===Float32Array)return s;let t=Bl(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.max(s/t,-1)}function Yh(s,e){if(e.constructor===Float32Array)return s;let t=Bl(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.round(s*t)}var sa={DEG2RAD:Ia,RAD2DEG:Ys,generateUUID:Si,clamp:dt,euclideanModulo:Xh,mapLinear:p0,inverseLerp:m0,lerp:Da,damp:g0,pingpong:b0,smoothstep:x0,smootherstep:v0,randInt:_0,randFloat:y0,randFloatSpread:M0,seededRandom:S0,degToRad:w0,radToDeg:E0,isPowerOfTwo:T0,ceilPowerOfTwo:A0,floorPowerOfTwo:Kh,setQuaternionFromProperEuler:R0,normalize:Yh,denormalize:jh},_e=class{static{this.prototype.isVector2=!0}constructor(e=0,t=0){this.x=e,this.y=t}get width(){return this.x}set width(e){this.x=e}get height(){return this.y}set height(e){this.y=e}set(e,t){return this.x=e,this.y=t,this}setScalar(e){return this.x=e,this.y=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;default:throw new Error("THREE.Vector2: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;default:throw new Error("THREE.Vector2: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y)}copy(e){return this.x=e.x,this.y=e.y,this}add(e){return this.x+=e.x,this.y+=e.y,this}addScalar(e){return this.x+=e,this.y+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this}subScalar(e){return this.x-=e,this.y-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this}multiply(e){return this.x*=e.x,this.y*=e.y,this}multiplyScalar(e){return this.x*=e,this.y*=e,this}divide(e){return this.x/=e.x,this.y/=e.y,this}divideScalar(e){return this.multiplyScalar(1/e)}applyMatrix3(e){let t=this.x,n=this.y,i=e.elements;return this.x=i[0]*t+i[3]*n+i[6],this.y=i[1]*t+i[4]*n+i[7],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this}clamp(e,t){return this.x=dt(this.x,e.x,t.x),this.y=dt(this.y,e.y,t.y),this}clampScalar(e,t){return this.x=dt(this.x,e,t),this.y=dt(this.y,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(dt(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(e){return this.x*e.x+this.y*e.y}cross(e){return this.x*e.y-this.y*e.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let n=this.dot(e)/t;return Math.acos(dt(n,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,n=this.y-e.y;return t*t+n*n}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this}equals(e){return e.x===this.x&&e.y===this.y}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this}rotateAround(e,t){let n=Math.cos(t),i=Math.sin(t),r=this.x-e.x,a=this.y-e.y;return this.x=r*n-a*i+e.x,this.y=r*i+a*n+e.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},un=class{constructor(e=0,t=0,n=0,i=1){this.isQuaternion=!0,this._x=e,this._y=t,this._z=n,this._w=i}static slerpFlat(e,t,n,i,r,a,o){let c=n[i+0],l=n[i+1],u=n[i+2],h=n[i+3],d=r[a+0],f=r[a+1],p=r[a+2],v=r[a+3];if(h!==v||c!==d||l!==f||u!==p){let g=c*d+l*f+u*p+h*v;g<0&&(d=-d,f=-f,p=-p,v=-v,g=-g);let m=1-o;if(g<.9995){let _=Math.acos(g),w=Math.sin(_);m=Math.sin(m*_)/w,o=Math.sin(o*_)/w,c=c*m+d*o,l=l*m+f*o,u=u*m+p*o,h=h*m+v*o}else{c=c*m+d*o,l=l*m+f*o,u=u*m+p*o,h=h*m+v*o;let _=1/Math.sqrt(c*c+l*l+u*u+h*h);c*=_,l*=_,u*=_,h*=_}}e[t]=c,e[t+1]=l,e[t+2]=u,e[t+3]=h}static multiplyQuaternionsFlat(e,t,n,i,r,a){let o=n[i],c=n[i+1],l=n[i+2],u=n[i+3],h=r[a],d=r[a+1],f=r[a+2],p=r[a+3];return e[t]=o*p+u*h+c*f-l*d,e[t+1]=c*p+u*d+l*h-o*f,e[t+2]=l*p+u*f+o*d-c*h,e[t+3]=u*p-o*h-c*d-l*f,e}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get w(){return this._w}set w(e){this._w=e,this._onChangeCallback()}set(e,t,n,i){return this._x=e,this._y=t,this._z=n,this._w=i,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(e){return this._x=e.x,this._y=e.y,this._z=e.z,this._w=e.w,this._onChangeCallback(),this}setFromEuler(e,t=!0){let n=e._x,i=e._y,r=e._z,a=e._order,o=Math.cos,c=Math.sin,l=o(n/2),u=o(i/2),h=o(r/2),d=c(n/2),f=c(i/2),p=c(r/2);switch(a){case"XYZ":this._x=d*u*h+l*f*p,this._y=l*f*h-d*u*p,this._z=l*u*p+d*f*h,this._w=l*u*h-d*f*p;break;case"YXZ":this._x=d*u*h+l*f*p,this._y=l*f*h-d*u*p,this._z=l*u*p-d*f*h,this._w=l*u*h+d*f*p;break;case"ZXY":this._x=d*u*h-l*f*p,this._y=l*f*h+d*u*p,this._z=l*u*p+d*f*h,this._w=l*u*h-d*f*p;break;case"ZYX":this._x=d*u*h-l*f*p,this._y=l*f*h+d*u*p,this._z=l*u*p-d*f*h,this._w=l*u*h+d*f*p;break;case"YZX":this._x=d*u*h+l*f*p,this._y=l*f*h+d*u*p,this._z=l*u*p-d*f*h,this._w=l*u*h-d*f*p;break;case"XZY":this._x=d*u*h-l*f*p,this._y=l*f*h-d*u*p,this._z=l*u*p+d*f*h,this._w=l*u*h+d*f*p;break;default:Je("Quaternion: .setFromEuler() encountered an unknown order: "+a)}return t===!0&&this._onChangeCallback(),this}setFromAxisAngle(e,t){let n=t/2,i=Math.sin(n);return this._x=e.x*i,this._y=e.y*i,this._z=e.z*i,this._w=Math.cos(n),this._onChangeCallback(),this}setFromRotationMatrix(e){let t=e.elements,n=t[0],i=t[4],r=t[8],a=t[1],o=t[5],c=t[9],l=t[2],u=t[6],h=t[10],d=n+o+h;if(d>0){let f=.5/Math.sqrt(d+1);this._w=.25/f,this._x=(u-c)*f,this._y=(r-l)*f,this._z=(a-i)*f}else if(n>o&&n>h){let f=2*Math.sqrt(1+n-o-h);this._w=(u-c)/f,this._x=.25*f,this._y=(i+a)/f,this._z=(r+l)/f}else if(o>h){let f=2*Math.sqrt(1+o-n-h);this._w=(r-l)/f,this._x=(i+a)/f,this._y=.25*f,this._z=(c+u)/f}else{let f=2*Math.sqrt(1+h-n-o);this._w=(a-i)/f,this._x=(r+l)/f,this._y=(c+u)/f,this._z=.25*f}return this._onChangeCallback(),this}setFromUnitVectors(e,t){let n=e.dot(t)+1;return n<1e-8?(n=0,Math.abs(e.x)>Math.abs(e.z)?(this._x=-e.y,this._y=e.x,this._z=0,this._w=n):(this._x=0,this._y=-e.z,this._z=e.y,this._w=n)):(this._x=e.y*t.z-e.z*t.y,this._y=e.z*t.x-e.x*t.z,this._z=e.x*t.y-e.y*t.x,this._w=n),this.normalize()}angleTo(e){return 2*Math.acos(Math.abs(dt(this.dot(e),-1,1)))}rotateTowards(e,t){let n=this.angleTo(e);if(n===0)return this;let i=Math.min(1,t/n);return this.slerp(e,i),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(e){return this._x*e._x+this._y*e._y+this._z*e._z+this._w*e._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let e=this.length();return e===0?(this._x=0,this._y=0,this._z=0,this._w=1):(e=1/e,this._x=this._x*e,this._y=this._y*e,this._z=this._z*e,this._w=this._w*e),this._onChangeCallback(),this}multiply(e){return this.multiplyQuaternions(this,e)}premultiply(e){return this.multiplyQuaternions(e,this)}multiplyQuaternions(e,t){let n=e._x,i=e._y,r=e._z,a=e._w,o=t._x,c=t._y,l=t._z,u=t._w;return this._x=n*u+a*o+i*l-r*c,this._y=i*u+a*c+r*o-n*l,this._z=r*u+a*l+n*c-i*o,this._w=a*u-n*o-i*c-r*l,this._onChangeCallback(),this}slerp(e,t){let n=e._x,i=e._y,r=e._z,a=e._w,o=this.dot(e);o<0&&(n=-n,i=-i,r=-r,a=-a,o=-o);let c=1-t;if(o<.9995){let l=Math.acos(o),u=Math.sin(l);c=Math.sin(c*l)/u,t=Math.sin(t*l)/u,this._x=this._x*c+n*t,this._y=this._y*c+i*t,this._z=this._z*c+r*t,this._w=this._w*c+a*t,this._onChangeCallback()}else this._x=this._x*c+n*t,this._y=this._y*c+i*t,this._z=this._z*c+r*t,this._w=this._w*c+a*t,this.normalize();return this}slerpQuaternions(e,t,n){return this.copy(e).slerp(t,n)}random(){let e=2*Math.PI*Math.random(),t=2*Math.PI*Math.random(),n=Math.random(),i=Math.sqrt(1-n),r=Math.sqrt(n);return this.set(i*Math.sin(e),i*Math.cos(e),r*Math.sin(t),r*Math.cos(t))}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._w===this._w}fromArray(e,t=0){return this._x=e[t],this._y=e[t+1],this._z=e[t+2],this._w=e[t+3],this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._w,e}fromBufferAttribute(e,t){return this._x=e.getX(t),this._y=e.getY(t),this._z=e.getZ(t),this._w=e.getW(t),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},q=class{static{this.prototype.isVector3=!0}constructor(e=0,t=0,n=0){this.x=e,this.y=t,this.z=n}set(e,t,n){return n===void 0&&(n=this.z),this.x=e,this.y=t,this.z=n,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;default:throw new Error("THREE.Vector3: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("THREE.Vector3: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this}multiplyVectors(e,t){return this.x=e.x*t.x,this.y=e.y*t.y,this.z=e.z*t.z,this}applyEuler(e){return this.applyQuaternion(kf.setFromEuler(e))}applyAxisAngle(e,t){return this.applyQuaternion(kf.setFromAxisAngle(e,t))}applyMatrix3(e){let t=this.x,n=this.y,i=this.z,r=e.elements;return this.x=r[0]*t+r[3]*n+r[6]*i,this.y=r[1]*t+r[4]*n+r[7]*i,this.z=r[2]*t+r[5]*n+r[8]*i,this}applyNormalMatrix(e){return this.applyMatrix3(e).normalize()}applyMatrix4(e){let t=this.x,n=this.y,i=this.z,r=e.elements,a=1/(r[3]*t+r[7]*n+r[11]*i+r[15]);return this.x=(r[0]*t+r[4]*n+r[8]*i+r[12])*a,this.y=(r[1]*t+r[5]*n+r[9]*i+r[13])*a,this.z=(r[2]*t+r[6]*n+r[10]*i+r[14])*a,this}applyQuaternion(e){let t=this.x,n=this.y,i=this.z,r=e.x,a=e.y,o=e.z,c=e.w,l=2*(a*i-o*n),u=2*(o*t-r*i),h=2*(r*n-a*t);return this.x=t+c*l+a*h-o*u,this.y=n+c*u+o*l-r*h,this.z=i+c*h+r*u-a*l,this}project(e){return this.applyMatrix4(e.matrixWorldInverse).applyMatrix4(e.projectionMatrix)}unproject(e){return this.applyMatrix4(e.projectionMatrixInverse).applyMatrix4(e.matrixWorld)}transformDirection(e){let t=this.x,n=this.y,i=this.z,r=e.elements;return this.x=r[0]*t+r[4]*n+r[8]*i,this.y=r[1]*t+r[5]*n+r[9]*i,this.z=r[2]*t+r[6]*n+r[10]*i,this.normalize()}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this}divideScalar(e){return this.multiplyScalar(1/e)}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this}clamp(e,t){return this.x=dt(this.x,e.x,t.x),this.y=dt(this.y,e.y,t.y),this.z=dt(this.z,e.z,t.z),this}clampScalar(e,t){return this.x=dt(this.x,e,t),this.y=dt(this.y,e,t),this.z=dt(this.z,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(dt(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this.z=e.z+(t.z-e.z)*n,this}cross(e){return this.crossVectors(this,e)}crossVectors(e,t){let n=e.x,i=e.y,r=e.z,a=t.x,o=t.y,c=t.z;return this.x=i*c-r*o,this.y=r*a-n*c,this.z=n*o-i*a,this}projectOnVector(e){let t=e.lengthSq();if(t===0)return this.set(0,0,0);let n=e.dot(this)/t;return this.copy(e).multiplyScalar(n)}projectOnPlane(e){return Cu.copy(this).projectOnVector(e),this.sub(Cu)}reflect(e){return this.sub(Cu.copy(e).multiplyScalar(2*this.dot(e)))}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let n=this.dot(e)/t;return Math.acos(dt(n,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,n=this.y-e.y,i=this.z-e.z;return t*t+n*n+i*i}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)+Math.abs(this.z-e.z)}setFromSpherical(e){return this.setFromSphericalCoords(e.radius,e.phi,e.theta)}setFromSphericalCoords(e,t,n){let i=Math.sin(t)*e;return this.x=i*Math.sin(n),this.y=Math.cos(t)*e,this.z=i*Math.cos(n),this}setFromCylindrical(e){return this.setFromCylindricalCoords(e.radius,e.theta,e.y)}setFromCylindricalCoords(e,t,n){return this.x=e*Math.sin(t),this.y=n,this.z=e*Math.cos(t),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this}setFromMatrixScale(e){let t=this.setFromMatrixColumn(e,0).length(),n=this.setFromMatrixColumn(e,1).length(),i=this.setFromMatrixColumn(e,2).length();return this.x=t,this.y=n,this.z=i,this}setFromMatrixColumn(e,t){return this.fromArray(e.elements,t*4)}setFromMatrix3Column(e,t){return this.fromArray(e.elements,t*3)}setFromEuler(e){return this.x=e._x,this.y=e._y,this.z=e._z,this}setFromColor(e){return this.x=e.r,this.y=e.g,this.z=e.b,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let e=Math.random()*Math.PI*2,t=Math.random()*2-1,n=Math.sqrt(1-t*t);return this.x=n*Math.cos(e),this.y=t,this.z=n*Math.sin(e),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},Cu=new q,kf=new un,rt=class{static{this.prototype.isMatrix3=!0}constructor(e,t,n,i,r,a,o,c,l){this.elements=[1,0,0,0,1,0,0,0,1],e!==void 0&&this.set(e,t,n,i,r,a,o,c,l)}set(e,t,n,i,r,a,o,c,l){let u=this.elements;return u[0]=e,u[1]=i,u[2]=o,u[3]=t,u[4]=r,u[5]=c,u[6]=n,u[7]=a,u[8]=l,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(e){let t=this.elements,n=e.elements;return t[0]=n[0],t[1]=n[1],t[2]=n[2],t[3]=n[3],t[4]=n[4],t[5]=n[5],t[6]=n[6],t[7]=n[7],t[8]=n[8],this}extractBasis(e,t,n){return e.setFromMatrix3Column(this,0),t.setFromMatrix3Column(this,1),n.setFromMatrix3Column(this,2),this}setFromMatrix4(e){let t=e.elements;return this.set(t[0],t[4],t[8],t[1],t[5],t[9],t[2],t[6],t[10]),this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let n=e.elements,i=t.elements,r=this.elements,a=n[0],o=n[3],c=n[6],l=n[1],u=n[4],h=n[7],d=n[2],f=n[5],p=n[8],v=i[0],g=i[3],m=i[6],_=i[1],w=i[4],M=i[7],C=i[2],S=i[5],x=i[8];return r[0]=a*v+o*_+c*C,r[3]=a*g+o*w+c*S,r[6]=a*m+o*M+c*x,r[1]=l*v+u*_+h*C,r[4]=l*g+u*w+h*S,r[7]=l*m+u*M+h*x,r[2]=d*v+f*_+p*C,r[5]=d*g+f*w+p*S,r[8]=d*m+f*M+p*x,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[3]*=e,t[6]*=e,t[1]*=e,t[4]*=e,t[7]*=e,t[2]*=e,t[5]*=e,t[8]*=e,this}determinant(){let e=this.elements,t=e[0],n=e[1],i=e[2],r=e[3],a=e[4],o=e[5],c=e[6],l=e[7],u=e[8];return t*a*u-t*o*l-n*r*u+n*o*c+i*r*l-i*a*c}invert(){let e=this.elements,t=e[0],n=e[1],i=e[2],r=e[3],a=e[4],o=e[5],c=e[6],l=e[7],u=e[8],h=u*a-o*l,d=o*c-u*r,f=l*r-a*c,p=t*h+n*d+i*f;if(p===0)return this.set(0,0,0,0,0,0,0,0,0);let v=1/p;return e[0]=h*v,e[1]=(i*l-u*n)*v,e[2]=(o*n-i*a)*v,e[3]=d*v,e[4]=(u*t-i*c)*v,e[5]=(i*r-o*t)*v,e[6]=f*v,e[7]=(n*c-l*t)*v,e[8]=(a*t-n*r)*v,this}transpose(){let e,t=this.elements;return e=t[1],t[1]=t[3],t[3]=e,e=t[2],t[2]=t[6],t[6]=e,e=t[5],t[5]=t[7],t[7]=e,this}getNormalMatrix(e){return this.setFromMatrix4(e).invert().transpose()}transposeIntoArray(e){let t=this.elements;return e[0]=t[0],e[1]=t[3],e[2]=t[6],e[3]=t[1],e[4]=t[4],e[5]=t[7],e[6]=t[2],e[7]=t[5],e[8]=t[8],this}setUvTransform(e,t,n,i,r,a,o){let c=Math.cos(r),l=Math.sin(r);return this.set(n*c,n*l,-n*(c*a+l*o)+a+e,-i*l,i*c,-i*(-l*a+c*o)+o+t,0,0,1),this}scale(e,t){return Xs("Matrix3: .scale() is deprecated. Use .makeScale() instead."),this.premultiply(Pu.makeScale(e,t)),this}rotate(e){return Xs("Matrix3: .rotate() is deprecated. Use .makeRotation() instead."),this.premultiply(Pu.makeRotation(-e)),this}translate(e,t){return Xs("Matrix3: .translate() is deprecated. Use .makeTranslation() instead."),this.premultiply(Pu.makeTranslation(e,t)),this}makeTranslation(e,t){return e.isVector2?this.set(1,0,e.x,0,1,e.y,0,0,1):this.set(1,0,e,0,1,t,0,0,1),this}makeRotation(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,-n,0,n,t,0,0,0,1),this}makeScale(e,t){return this.set(e,0,0,0,t,0,0,0,1),this}equals(e){let t=this.elements,n=e.elements;for(let i=0;i<9;i++)if(t[i]!==n[i])return!1;return!0}fromArray(e,t=0){for(let n=0;n<9;n++)this.elements[n]=e[n+t];return this}toArray(e=[],t=0){let n=this.elements;return e[t]=n[0],e[t+1]=n[1],e[t+2]=n[2],e[t+3]=n[3],e[t+4]=n[4],e[t+5]=n[5],e[t+6]=n[6],e[t+7]=n[7],e[t+8]=n[8],e}clone(){return new this.constructor().fromArray(this.elements)}},Pu=new rt,Uf=new rt().set(.4123908,.3575843,.1804808,.212639,.7151687,.0721923,.0193308,.1191948,.9505322),Of=new rt().set(3.2409699,-1.5373832,-.4986108,-.9692436,1.8759675,.0415551,.0556301,-.203977,1.0569715);function C0(){let s={enabled:!0,workingColorSpace:Cn,spaces:{},convert:function(i,r,a){return this.enabled===!1||r===a||!r||!a||(this.spaces[r].transfer===Tt&&(i.r=ji(i.r),i.g=ji(i.g),i.b=ji(i.b)),this.spaces[r].primaries!==this.spaces[a].primaries&&(i.applyMatrix3(this.spaces[r].toXYZ),i.applyMatrix3(this.spaces[a].fromXYZ)),this.spaces[a].transfer===Tt&&(i.r=Lr(i.r),i.g=Lr(i.g),i.b=Lr(i.b))),i},workingToColorSpace:function(i,r){return this.convert(i,this.workingColorSpace,r)},colorSpaceToWorking:function(i,r){return this.convert(i,r,this.workingColorSpace)},getPrimaries:function(i){return this.spaces[i].primaries},getTransfer:function(i){return i===Mi?Ua:this.spaces[i].transfer},getToneMappingMode:function(i){return this.spaces[i].outputColorSpaceConfig.toneMappingMode||"standard"},getLuminanceCoefficients:function(i,r=this.workingColorSpace){return i.fromArray(this.spaces[r].luminanceCoefficients)},define:function(i){Object.assign(this.spaces,i)},_getMatrix:function(i,r,a){return i.copy(this.spaces[a].fromXYZ).multiply(this.spaces[r].toXYZ)},_getDrawingBufferColorSpace:function(i){return this.spaces[i].outputColorSpaceConfig.drawingBufferColorSpace},_getUnpackColorSpace:function(i=this.workingColorSpace){return this.spaces[i].workingColorSpaceConfig.unpackColorSpace}},e=[.64,.33,.3,.6,.15,.06],t=[.2126,.7152,.0722],n=[.3127,.329];return s.define({[Cn]:{primaries:e,whitePoint:n,transfer:Ua,toXYZ:Uf,fromXYZ:Of,luminanceCoefficients:t,workingColorSpaceConfig:{unpackColorSpace:jt},outputColorSpaceConfig:{drawingBufferColorSpace:jt}},[jt]:{primaries:e,whitePoint:n,transfer:Tt,toXYZ:Uf,fromXYZ:Of,luminanceCoefficients:t,outputColorSpaceConfig:{drawingBufferColorSpace:jt}}}),s}var ht=C0();function ji(s){return s<.04045?s*.0773993808:Math.pow(s*.9478672986+.0521327014,2.4)}function Lr(s){return s<.0031308?s*12.92:1.055*Math.pow(s,.41666)-.055}var br,Ec=class{static getDataURL(e,t="image/png"){if(/^data:/i.test(e.src)||typeof HTMLCanvasElement>"u")return e.src;let n;if(e instanceof HTMLCanvasElement)n=e;else{br===void 0&&(br=Fr("canvas")),br.width=e.width,br.height=e.height;let i=br.getContext("2d");e instanceof ImageData?i.putImageData(e,0,0):i.drawImage(e,0,0,e.width,e.height),n=br}return n.toDataURL(t)}static sRGBToLinear(e){if(typeof HTMLImageElement<"u"&&e instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&e instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&e instanceof ImageBitmap){let t=Fr("canvas");t.width=e.width,t.height=e.height;let n=t.getContext("2d");n.drawImage(e,0,0,e.width,e.height);let i=n.getImageData(0,0,e.width,e.height),r=i.data;for(let a=0;a<r.length;a++)r[a]=ji(r[a]/255)*255;return n.putImageData(i,0,0),t}else if(e.data){let t=e.data.slice(0);for(let n=0;n<t.length;n++)t instanceof Uint8Array||t instanceof Uint8ClampedArray?t[n]=Math.floor(ji(t[n]/255)*255):t[n]=ji(t[n]);return{data:t,width:e.width,height:e.height}}else return Je("ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),e}},P0=0,kr=class{constructor(e=null){this.isTextureSource=!0,Object.defineProperty(this,"id",{value:P0++}),this.uuid=Si(),this.data=e,this.dataReady=!0,this.version=0}getSize(e){let t=this.data;return typeof HTMLVideoElement<"u"&&t instanceof HTMLVideoElement?e.set(t.videoWidth,t.videoHeight,0):typeof VideoFrame<"u"&&t instanceof VideoFrame?e.set(t.displayWidth,t.displayHeight,0):t!==null?e.set(t.width||0,t.height||0,t.depth||0):e.set(0,0,0),e}set needsUpdate(e){e===!0&&this.version++}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.images[this.uuid]!==void 0)return e.images[this.uuid];let n={uuid:this.uuid,url:""},i=this.data;if(i!==null){let r;if(Array.isArray(i)){r=[];for(let a=0,o=i.length;a<o;a++)i[a].isDataTexture?r.push(Lu(i[a].image)):r.push(Lu(i[a]))}else r=Lu(i);n.url=r}return t||(e.images[this.uuid]=n),n}};function Lu(s){return typeof HTMLImageElement<"u"&&s instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&s instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&s instanceof ImageBitmap?Ec.getDataURL(s):s.data?{data:Array.from(s.data),width:s.width,height:s.height,type:s.data.constructor.name}:(Je("Texture: Unable to serialize Texture."),{})}var L0=0,Iu=new q,hn=class s extends mi{constructor(e=s.DEFAULT_IMAGE,t=s.DEFAULT_MAPPING,n=$n,i=$n,r=Ut,a=Mn,o=bn,c=gn,l=s.DEFAULT_ANISOTROPY,u=Mi){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:L0++}),this.uuid=Si(),this.name="",this.source=new kr(e),this.mipmaps=[],this.mapping=t,this.channel=0,this.wrapS=n,this.wrapT=i,this.magFilter=r,this.minFilter=a,this.anisotropy=l,this.format=o,this.internalFormat=null,this.type=c,this.offset=new _e(0,0),this.repeat=new _e(1,1),this.center=new _e(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new rt,this.generateMipmaps=!0,this.mipmapsAutoUpdate=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,this.colorSpace=u,this.userData={},this.updateRanges=[],this.version=0,this.onUpdate=null,this.renderTarget=null,this.isRenderTargetTexture=!1,this.isArrayTexture=!!(e&&e.depth&&e.depth>1),this.pmremVersion=0,this.isPMREMTexture=!1,this.normalized=!1}get width(){return this.source.getSize(Iu).x}get height(){return this.source.getSize(Iu).y}get depth(){return this.source.getSize(Iu).z}get image(){return this.source.data}set image(e){this.source.data=e}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}clone(){return new this.constructor().copy(this)}copy(e){return this.name=e.name,this.source=e.source,this.mipmaps=e.mipmaps.slice(0),this.mapping=e.mapping,this.channel=e.channel,this.wrapS=e.wrapS,this.wrapT=e.wrapT,this.magFilter=e.magFilter,this.minFilter=e.minFilter,this.anisotropy=e.anisotropy,this.format=e.format,this.internalFormat=e.internalFormat,this.type=e.type,this.normalized=e.normalized,this.offset.copy(e.offset),this.repeat.copy(e.repeat),this.center.copy(e.center),this.rotation=e.rotation,this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrix.copy(e.matrix),this.generateMipmaps=e.generateMipmaps,this.mipmapsAutoUpdate=e.mipmapsAutoUpdate,this.premultiplyAlpha=e.premultiplyAlpha,this.flipY=e.flipY,this.unpackAlignment=e.unpackAlignment,this.colorSpace=e.colorSpace,this.renderTarget=e.renderTarget,this.isRenderTargetTexture=e.isRenderTargetTexture,this.isPMREMTexture=e.isPMREMTexture,this.isArrayTexture=e.isArrayTexture,this.userData=JSON.parse(JSON.stringify(e.userData)),this.needsUpdate=!0,this}setValues(e){for(let t in e){let n=e[t];if(n===void 0){Je(`Texture.setValues(): parameter '${t}' has value of undefined.`);continue}let i=this[t];if(i===void 0){Je(`Texture.setValues(): property '${t}' does not exist.`);continue}i&&n&&i.isVector2&&n.isVector2||i&&n&&i.isVector3&&n.isVector3||i&&n&&i.isMatrix3&&n.isMatrix3?i.copy(n):this[t]=n}}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.textures[this.uuid]!==void 0)return e.textures[this.uuid];let n={metadata:{version:4.7,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(e).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,normalized:this.normalized,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,mipmapsAutoUpdate:this.mipmapsAutoUpdate,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(n.userData=this.userData),t||(e.textures[this.uuid]=n),n}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(e){if(this.mapping!==Ph)return e;if(e.applyMatrix3(this.matrix),e.x<0||e.x>1)switch(this.wrapS){case Rn:e.x=e.x-Math.floor(e.x);break;case $n:e.x=e.x<0?0:1;break;case Dr:Math.abs(Math.floor(e.x)%2)===1?e.x=Math.ceil(e.x)-e.x:e.x=e.x-Math.floor(e.x);break}if(e.y<0||e.y>1)switch(this.wrapT){case Rn:e.y=e.y-Math.floor(e.y);break;case $n:e.y=e.y<0?0:1;break;case Dr:Math.abs(Math.floor(e.y)%2)===1?e.y=Math.ceil(e.y)-e.y:e.y=e.y-Math.floor(e.y);break}return this.flipY&&(e.y=1-e.y),e}set needsUpdate(e){e===!0&&(this.version++,this.source.needsUpdate=!0)}set needsPMREMUpdate(e){e===!0&&this.pmremVersion++}};hn.DEFAULT_IMAGE=null;hn.DEFAULT_MAPPING=Ph;hn.DEFAULT_ANISOTROPY=1;var tt=class{static{this.prototype.isVector4=!0}constructor(e=0,t=0,n=0,i=1){this.x=e,this.y=t,this.z=n,this.w=i}get width(){return this.z}set width(e){this.z=e}get height(){return this.w}set height(e){this.w=e}set(e,t,n,i){return this.x=e,this.y=t,this.z=n,this.w=i,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this.w=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setW(e){return this.w=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;case 3:this.w=t;break;default:throw new Error("THREE.Vector4: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("THREE.Vector4: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this.w=e.w!==void 0?e.w:1,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this.w+=e.w,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this.w+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this.w=e.w+t.w,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this.w+=e.w*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this.w-=e.w,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this.w-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this.w=e.w-t.w,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this.w*=e.w,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this.w*=e,this}applyMatrix4(e){let t=this.x,n=this.y,i=this.z,r=this.w,a=e.elements;return this.x=a[0]*t+a[4]*n+a[8]*i+a[12]*r,this.y=a[1]*t+a[5]*n+a[9]*i+a[13]*r,this.z=a[2]*t+a[6]*n+a[10]*i+a[14]*r,this.w=a[3]*t+a[7]*n+a[11]*i+a[15]*r,this}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this.w/=e.w,this}divideScalar(e){return this.multiplyScalar(1/e)}setAxisAngleFromQuaternion(e){this.w=2*Math.acos(e.w);let t=Math.sqrt(1-e.w*e.w);return t<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=e.x/t,this.y=e.y/t,this.z=e.z/t),this}setAxisAngleFromRotationMatrix(e){let t,n,i,r,c=e.elements,l=c[0],u=c[4],h=c[8],d=c[1],f=c[5],p=c[9],v=c[2],g=c[6],m=c[10];if(Math.abs(u-d)<.01&&Math.abs(h-v)<.01&&Math.abs(p-g)<.01){if(Math.abs(u+d)<.1&&Math.abs(h+v)<.1&&Math.abs(p+g)<.1&&Math.abs(l+f+m-3)<.1)return this.set(1,0,0,0),this;t=Math.PI;let w=(l+1)/2,M=(f+1)/2,C=(m+1)/2,S=(u+d)/4,x=(h+v)/4,y=(p+g)/4;return w>M&&w>C?w<.01?(n=0,i=.707106781,r=.707106781):(n=Math.sqrt(w),i=S/n,r=x/n):M>C?M<.01?(n=.707106781,i=0,r=.707106781):(i=Math.sqrt(M),n=S/i,r=y/i):C<.01?(n=.707106781,i=.707106781,r=0):(r=Math.sqrt(C),n=x/r,i=y/r),this.set(n,i,r,t),this}let _=Math.sqrt((g-p)*(g-p)+(h-v)*(h-v)+(d-u)*(d-u));return Math.abs(_)<.001&&(_=1),this.x=(g-p)/_,this.y=(h-v)/_,this.z=(d-u)/_,this.w=Math.acos((l+f+m-1)/2),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this.w=t[15],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this.w=Math.min(this.w,e.w),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this.w=Math.max(this.w,e.w),this}clamp(e,t){return this.x=dt(this.x,e.x,t.x),this.y=dt(this.y,e.y,t.y),this.z=dt(this.z,e.z,t.z),this.w=dt(this.w,e.w,t.w),this}clampScalar(e,t){return this.x=dt(this.x,e,t),this.y=dt(this.y,e,t),this.z=dt(this.z,e,t),this.w=dt(this.w,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(dt(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z+this.w*e.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this.w+=(e.w-this.w)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this.z=e.z+(t.z-e.z)*n,this.w=e.w+(t.w-e.w)*n,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z&&e.w===this.w}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this.w=e[t+3],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e[t+3]=this.w,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this.w=e.getW(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},Tc=class extends mi{constructor(e=1,t=1,n={}){super(),n=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:Ut,depthBuffer:!0,stencilBuffer:!1,resolveColorBuffer:!0,resolveDepthBuffer:!0,resolveStencilBuffer:!0,storeMultisampledColorBuffer:!0,storeMultisampledDepthBuffer:!0,storeMultisampledStencilBuffer:!0,depthTexture:null,samples:0,count:1,depth:1,multiview:!1,useArrayDepthTexture:!1},n),this.isRenderTarget=!0,this.width=e,this.height=t,this.depth=n.depth,this.scissor=new tt(0,0,e,t),this.scissorTest=!1,this.viewport=new tt(0,0,e,t),this.textures=[];let i=n.count;for(let r=0;r<i;r++)this.textures[r]=new hn({width:e,height:t,depth:n.depth}),this.textures[r].isRenderTargetTexture=!0,this.textures[r].renderTarget=this;this._setTextureOptions(n),this.depthBuffer=n.depthBuffer,this.stencilBuffer=n.stencilBuffer,this.resolveColorBuffer=n.resolveColorBuffer,this.resolveDepthBuffer=n.resolveDepthBuffer,this.resolveStencilBuffer=n.resolveStencilBuffer,this.storeMultisampledColorBuffer=n.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=n.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=n.storeMultisampledStencilBuffer,this._depthTexture=null,this.depthTexture=n.depthTexture,this.samples=n.samples,this.multiview=n.multiview,this.useArrayDepthTexture=n.useArrayDepthTexture}_setTextureOptions(e={}){let t={minFilter:Ut,generateMipmaps:!1,flipY:!1,internalFormat:null};e.mapping!==void 0&&(t.mapping=e.mapping),e.wrapS!==void 0&&(t.wrapS=e.wrapS),e.wrapT!==void 0&&(t.wrapT=e.wrapT),e.wrapR!==void 0&&(t.wrapR=e.wrapR),e.magFilter!==void 0&&(t.magFilter=e.magFilter),e.minFilter!==void 0&&(t.minFilter=e.minFilter),e.format!==void 0&&(t.format=e.format),e.type!==void 0&&(t.type=e.type),e.anisotropy!==void 0&&(t.anisotropy=e.anisotropy),e.colorSpace!==void 0&&(t.colorSpace=e.colorSpace),e.flipY!==void 0&&(t.flipY=e.flipY),e.generateMipmaps!==void 0&&(t.generateMipmaps=e.generateMipmaps),e.mipmapsAutoUpdate!==void 0&&(t.mipmapsAutoUpdate=e.mipmapsAutoUpdate),e.internalFormat!==void 0&&(t.internalFormat=e.internalFormat);for(let n=0;n<this.textures.length;n++)this.textures[n].setValues(t)}get texture(){return this.textures[0]}set texture(e){this.textures[0]=e}set depthTexture(e){this._depthTexture!==null&&this._depthTexture.renderTarget===this&&(this._depthTexture.renderTarget=null),e!==null&&e.renderTarget===null&&(e.renderTarget=this),this._depthTexture=e}get depthTexture(){return this._depthTexture}setSize(e,t,n=1){if(this.width!==e||this.height!==t||this.depth!==n){this.width=e,this.height=t,this.depth=n;for(let i=0,r=this.textures.length;i<r;i++)this.textures[i].image.width=e,this.textures[i].image.height=t,this.textures[i].image.depth=n,this.textures[i].isData3DTexture!==!0&&(this.textures[i].isArrayTexture=this.textures[i].image.depth>1);this.dispose()}this.viewport.set(0,0,e,t),this.scissor.set(0,0,e,t)}clone(){return new this.constructor().copy(this)}copy(e){this.width=e.width,this.height=e.height,this.depth=e.depth,this.scissor.copy(e.scissor),this.scissorTest=e.scissorTest,this.viewport.copy(e.viewport),this.textures.length=0;for(let t=0,n=e.textures.length;t<n;t++){this.textures[t]=e.textures[t].clone(),this.textures[t].isRenderTargetTexture=!0,this.textures[t].renderTarget=this;let i=Object.assign({},e.textures[t].image);this.textures[t].source=new kr(i)}if(this.depthBuffer=e.depthBuffer,this.stencilBuffer=e.stencilBuffer,this.resolveColorBuffer=e.resolveColorBuffer,this.resolveDepthBuffer=e.resolveDepthBuffer,this.resolveStencilBuffer=e.resolveStencilBuffer,this.storeMultisampledColorBuffer=e.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=e.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=e.storeMultisampledStencilBuffer,e.depthTexture!==null)if(e.depthTexture.renderTarget===e){let t=e.depthTexture.clone();t.renderTarget=null,this.depthTexture=t}else this.depthTexture=e.depthTexture;else this.depthTexture=null;return this.samples=e.samples,this.multiview=e.multiview,this.useArrayDepthTexture=e.useArrayDepthTexture,this}dispose(){this.dispatchEvent({type:"dispose"})}},qt=class extends Tc{constructor(e=1,t=1,n={}){super(e,t,n),this.isWebGLRenderTarget=!0}},Ba=class extends hn{constructor(e=null,t=1,n=1,i=1){super(null),this.isDataArrayTexture=!0,this.image={data:e,width:t,height:n,depth:i},this.magFilter=It,this.minFilter=It,this.wrapR=$n,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1,this.layerUpdates=new Set}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}addLayerUpdate(e){this.layerUpdates.add(e)}clearLayerUpdates(){this.layerUpdates.clear()}};var Js=class extends hn{constructor(e=null,t=1,n=1,i=1){super(null),this.isData3DTexture=!0,this.image={data:e,width:t,height:n,depth:i},this.magFilter=It,this.minFilter=It,this.wrapR=$n,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}};var $e=class s{static{this.prototype.isMatrix4=!0}constructor(e,t,n,i,r,a,o,c,l,u,h,d,f,p,v,g){this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],e!==void 0&&this.set(e,t,n,i,r,a,o,c,l,u,h,d,f,p,v,g)}set(e,t,n,i,r,a,o,c,l,u,h,d,f,p,v,g){let m=this.elements;return m[0]=e,m[4]=t,m[8]=n,m[12]=i,m[1]=r,m[5]=a,m[9]=o,m[13]=c,m[2]=l,m[6]=u,m[10]=h,m[14]=d,m[3]=f,m[7]=p,m[11]=v,m[15]=g,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new s().fromArray(this.elements)}copy(e){let t=this.elements,n=e.elements;return t[0]=n[0],t[1]=n[1],t[2]=n[2],t[3]=n[3],t[4]=n[4],t[5]=n[5],t[6]=n[6],t[7]=n[7],t[8]=n[8],t[9]=n[9],t[10]=n[10],t[11]=n[11],t[12]=n[12],t[13]=n[13],t[14]=n[14],t[15]=n[15],this}copyPosition(e){let t=this.elements,n=e.elements;return t[12]=n[12],t[13]=n[13],t[14]=n[14],this}setFromMatrix3(e){let t=e.elements;return this.set(t[0],t[3],t[6],0,t[1],t[4],t[7],0,t[2],t[5],t[8],0,0,0,0,1),this}extractBasis(e,t,n){return this.determinantAffine()===0?(e.set(1,0,0),t.set(0,1,0),n.set(0,0,1),this):(e.setFromMatrixColumn(this,0),t.setFromMatrixColumn(this,1),n.setFromMatrixColumn(this,2),this)}makeBasis(e,t,n){return this.set(e.x,t.x,n.x,0,e.y,t.y,n.y,0,e.z,t.z,n.z,0,0,0,0,1),this}extractRotation(e){if(e.determinantAffine()===0)return this.identity();let t=this.elements,n=e.elements,i=1/xr.setFromMatrixColumn(e,0).length(),r=1/xr.setFromMatrixColumn(e,1).length(),a=1/xr.setFromMatrixColumn(e,2).length();return t[0]=n[0]*i,t[1]=n[1]*i,t[2]=n[2]*i,t[3]=0,t[4]=n[4]*r,t[5]=n[5]*r,t[6]=n[6]*r,t[7]=0,t[8]=n[8]*a,t[9]=n[9]*a,t[10]=n[10]*a,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromEuler(e){let t=this.elements,n=e.x,i=e.y,r=e.z,a=Math.cos(n),o=Math.sin(n),c=Math.cos(i),l=Math.sin(i),u=Math.cos(r),h=Math.sin(r);if(e.order==="XYZ"){let d=a*u,f=a*h,p=o*u,v=o*h;t[0]=c*u,t[4]=-c*h,t[8]=l,t[1]=f+p*l,t[5]=d-v*l,t[9]=-o*c,t[2]=v-d*l,t[6]=p+f*l,t[10]=a*c}else if(e.order==="YXZ"){let d=c*u,f=c*h,p=l*u,v=l*h;t[0]=d+v*o,t[4]=p*o-f,t[8]=a*l,t[1]=a*h,t[5]=a*u,t[9]=-o,t[2]=f*o-p,t[6]=v+d*o,t[10]=a*c}else if(e.order==="ZXY"){let d=c*u,f=c*h,p=l*u,v=l*h;t[0]=d-v*o,t[4]=-a*h,t[8]=p+f*o,t[1]=f+p*o,t[5]=a*u,t[9]=v-d*o,t[2]=-a*l,t[6]=o,t[10]=a*c}else if(e.order==="ZYX"){let d=a*u,f=a*h,p=o*u,v=o*h;t[0]=c*u,t[4]=p*l-f,t[8]=d*l+v,t[1]=c*h,t[5]=v*l+d,t[9]=f*l-p,t[2]=-l,t[6]=o*c,t[10]=a*c}else if(e.order==="YZX"){let d=a*c,f=a*l,p=o*c,v=o*l;t[0]=c*u,t[4]=v-d*h,t[8]=p*h+f,t[1]=h,t[5]=a*u,t[9]=-o*u,t[2]=-l*u,t[6]=f*h+p,t[10]=d-v*h}else if(e.order==="XZY"){let d=a*c,f=a*l,p=o*c,v=o*l;t[0]=c*u,t[4]=-h,t[8]=l*u,t[1]=d*h+v,t[5]=a*u,t[9]=f*h-p,t[2]=p*h-f,t[6]=o*u,t[10]=v*h+d}return t[3]=0,t[7]=0,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromQuaternion(e){return this.compose(I0,e,D0)}lookAt(e,t,n){let i=this.elements;return Wn.subVectors(e,t),Wn.lengthSq()===0&&(Wn.z=1),Wn.normalize(),bs.crossVectors(n,Wn),bs.lengthSq()===0&&(Math.abs(n.z)===1?Wn.x+=1e-4:Wn.z+=1e-4,Wn.normalize(),bs.crossVectors(n,Wn)),bs.normalize(),Vo.crossVectors(Wn,bs),i[0]=bs.x,i[4]=Vo.x,i[8]=Wn.x,i[1]=bs.y,i[5]=Vo.y,i[9]=Wn.y,i[2]=bs.z,i[6]=Vo.z,i[10]=Wn.z,this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let n=e.elements,i=t.elements,r=this.elements,a=n[0],o=n[4],c=n[8],l=n[12],u=n[1],h=n[5],d=n[9],f=n[13],p=n[2],v=n[6],g=n[10],m=n[14],_=n[3],w=n[7],M=n[11],C=n[15],S=i[0],x=i[4],y=i[8],E=i[12],b=i[1],A=i[5],D=i[9],B=i[13],I=i[2],z=i[6],V=i[10],O=i[14],Y=i[3],K=i[7],Z=i[11],Q=i[15];return r[0]=a*S+o*b+c*I+l*Y,r[4]=a*x+o*A+c*z+l*K,r[8]=a*y+o*D+c*V+l*Z,r[12]=a*E+o*B+c*O+l*Q,r[1]=u*S+h*b+d*I+f*Y,r[5]=u*x+h*A+d*z+f*K,r[9]=u*y+h*D+d*V+f*Z,r[13]=u*E+h*B+d*O+f*Q,r[2]=p*S+v*b+g*I+m*Y,r[6]=p*x+v*A+g*z+m*K,r[10]=p*y+v*D+g*V+m*Z,r[14]=p*E+v*B+g*O+m*Q,r[3]=_*S+w*b+M*I+C*Y,r[7]=_*x+w*A+M*z+C*K,r[11]=_*y+w*D+M*V+C*Z,r[15]=_*E+w*B+M*O+C*Q,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[4]*=e,t[8]*=e,t[12]*=e,t[1]*=e,t[5]*=e,t[9]*=e,t[13]*=e,t[2]*=e,t[6]*=e,t[10]*=e,t[14]*=e,t[3]*=e,t[7]*=e,t[11]*=e,t[15]*=e,this}determinant(){let e=this.elements,t=e[0],n=e[4],i=e[8],r=e[12],a=e[1],o=e[5],c=e[9],l=e[13],u=e[2],h=e[6],d=e[10],f=e[14],p=e[3],v=e[7],g=e[11],m=e[15],_=c*f-l*d,w=o*f-l*h,M=o*d-c*h,C=a*f-l*u,S=a*d-c*u,x=a*h-o*u;return t*(v*_-g*w+m*M)-n*(p*_-g*C+m*S)+i*(p*w-v*C+m*x)-r*(p*M-v*S+g*x)}determinantAffine(){let e=this.elements,t=e[0],n=e[4],i=e[8],r=e[1],a=e[5],o=e[9],c=e[2],l=e[6],u=e[10];return t*(a*u-o*l)-n*(r*u-o*c)+i*(r*l-a*c)}transpose(){let e=this.elements,t;return t=e[1],e[1]=e[4],e[4]=t,t=e[2],e[2]=e[8],e[8]=t,t=e[6],e[6]=e[9],e[9]=t,t=e[3],e[3]=e[12],e[12]=t,t=e[7],e[7]=e[13],e[13]=t,t=e[11],e[11]=e[14],e[14]=t,this}setPosition(e,t,n){let i=this.elements;return e.isVector3?(i[12]=e.x,i[13]=e.y,i[14]=e.z):(i[12]=e,i[13]=t,i[14]=n),this}invert(){let e=this.elements,t=e[0],n=e[1],i=e[2],r=e[3],a=e[4],o=e[5],c=e[6],l=e[7],u=e[8],h=e[9],d=e[10],f=e[11],p=e[12],v=e[13],g=e[14],m=e[15],_=t*o-n*a,w=t*c-i*a,M=t*l-r*a,C=n*c-i*o,S=n*l-r*o,x=i*l-r*c,y=u*v-h*p,E=u*g-d*p,b=u*m-f*p,A=h*g-d*v,D=h*m-f*v,B=d*m-f*g,I=_*B-w*D+M*A+C*b-S*E+x*y;if(I===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let z=1/I;return e[0]=(o*B-c*D+l*A)*z,e[1]=(i*D-n*B-r*A)*z,e[2]=(v*x-g*S+m*C)*z,e[3]=(d*S-h*x-f*C)*z,e[4]=(c*b-a*B-l*E)*z,e[5]=(t*B-i*b+r*E)*z,e[6]=(g*M-p*x-m*w)*z,e[7]=(u*x-d*M+f*w)*z,e[8]=(a*D-o*b+l*y)*z,e[9]=(n*b-t*D-r*y)*z,e[10]=(p*S-v*M+m*_)*z,e[11]=(h*M-u*S-f*_)*z,e[12]=(o*E-a*A-c*y)*z,e[13]=(t*A-n*E+i*y)*z,e[14]=(v*w-p*C-g*_)*z,e[15]=(u*C-h*w+d*_)*z,this}scale(e){let t=this.elements,n=e.x,i=e.y,r=e.z;return t[0]*=n,t[4]*=i,t[8]*=r,t[1]*=n,t[5]*=i,t[9]*=r,t[2]*=n,t[6]*=i,t[10]*=r,t[3]*=n,t[7]*=i,t[11]*=r,this}getMaxScaleOnAxis(){let e=this.elements,t=e[0]*e[0]+e[1]*e[1]+e[2]*e[2],n=e[4]*e[4]+e[5]*e[5]+e[6]*e[6],i=e[8]*e[8]+e[9]*e[9]+e[10]*e[10];return Math.sqrt(Math.max(t,n,i))}makeTranslation(e,t,n){return e.isVector3?this.set(1,0,0,e.x,0,1,0,e.y,0,0,1,e.z,0,0,0,1):this.set(1,0,0,e,0,1,0,t,0,0,1,n,0,0,0,1),this}makeRotationX(e){let t=Math.cos(e),n=Math.sin(e);return this.set(1,0,0,0,0,t,-n,0,0,n,t,0,0,0,0,1),this}makeRotationY(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,0,n,0,0,1,0,0,-n,0,t,0,0,0,0,1),this}makeRotationZ(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,-n,0,0,n,t,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(e,t){let n=Math.cos(t),i=Math.sin(t),r=1-n,a=e.x,o=e.y,c=e.z,l=r*a,u=r*o;return this.set(l*a+n,l*o-i*c,l*c+i*o,0,l*o+i*c,u*o+n,u*c-i*a,0,l*c-i*o,u*c+i*a,r*c*c+n,0,0,0,0,1),this}makeScale(e,t,n){return this.set(e,0,0,0,0,t,0,0,0,0,n,0,0,0,0,1),this}makeShear(e,t,n,i,r,a){return this.set(1,n,r,0,e,1,a,0,t,i,1,0,0,0,0,1),this}compose(e,t,n){let i=this.elements,r=t._x,a=t._y,o=t._z,c=t._w,l=r+r,u=a+a,h=o+o,d=r*l,f=r*u,p=r*h,v=a*u,g=a*h,m=o*h,_=c*l,w=c*u,M=c*h,C=n.x,S=n.y,x=n.z;return i[0]=(1-(v+m))*C,i[1]=(f+M)*C,i[2]=(p-w)*C,i[3]=0,i[4]=(f-M)*S,i[5]=(1-(d+m))*S,i[6]=(g+_)*S,i[7]=0,i[8]=(p+w)*x,i[9]=(g-_)*x,i[10]=(1-(d+v))*x,i[11]=0,i[12]=e.x,i[13]=e.y,i[14]=e.z,i[15]=1,this}decompose(e,t,n){let i=this.elements;e.x=i[12],e.y=i[13],e.z=i[14];let r=this.determinantAffine();if(r===0)return n.set(1,1,1),t.identity(),this;let a=xr.set(i[0],i[1],i[2]).length(),o=xr.set(i[4],i[5],i[6]).length(),c=xr.set(i[8],i[9],i[10]).length();r<0&&(a=-a),di.copy(this);let l=1/a,u=1/o,h=1/c;return di.elements[0]*=l,di.elements[1]*=l,di.elements[2]*=l,di.elements[4]*=u,di.elements[5]*=u,di.elements[6]*=u,di.elements[8]*=h,di.elements[9]*=h,di.elements[10]*=h,t.setFromRotationMatrix(di),n.x=a,n.y=o,n.z=c,this}makePerspective(e,t,n,i,r,a,o=Zn,c=!1){let l=this.elements,u=2*r/(t-e),h=2*r/(n-i),d=(t+e)/(t-e),f=(n+i)/(n-i),p,v;if(c)p=r/(a-r),v=a*r/(a-r);else if(o===Zn)p=-(a+r)/(a-r),v=-2*a*r/(a-r);else if(o===ws)p=-a/(a-r),v=-a*r/(a-r);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+o);return l[0]=u,l[4]=0,l[8]=d,l[12]=0,l[1]=0,l[5]=h,l[9]=f,l[13]=0,l[2]=0,l[6]=0,l[10]=p,l[14]=v,l[3]=0,l[7]=0,l[11]=-1,l[15]=0,this}makeOrthographic(e,t,n,i,r,a,o=Zn,c=!1){let l=this.elements,u=2/(t-e),h=2/(n-i),d=-(t+e)/(t-e),f=-(n+i)/(n-i),p,v;if(c)p=1/(a-r),v=a/(a-r);else if(o===Zn)p=-2/(a-r),v=-(a+r)/(a-r);else if(o===ws)p=-1/(a-r),v=-r/(a-r);else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+o);return l[0]=u,l[4]=0,l[8]=0,l[12]=d,l[1]=0,l[5]=h,l[9]=0,l[13]=f,l[2]=0,l[6]=0,l[10]=p,l[14]=v,l[3]=0,l[7]=0,l[11]=0,l[15]=1,this}equals(e){let t=this.elements,n=e.elements;for(let i=0;i<16;i++)if(t[i]!==n[i])return!1;return!0}fromArray(e,t=0){for(let n=0;n<16;n++)this.elements[n]=e[n+t];return this}toArray(e=[],t=0){let n=this.elements;return e[t]=n[0],e[t+1]=n[1],e[t+2]=n[2],e[t+3]=n[3],e[t+4]=n[4],e[t+5]=n[5],e[t+6]=n[6],e[t+7]=n[7],e[t+8]=n[8],e[t+9]=n[9],e[t+10]=n[10],e[t+11]=n[11],e[t+12]=n[12],e[t+13]=n[13],e[t+14]=n[14],e[t+15]=n[15],e}},xr=new q,di=new $e,I0=new q(0,0,0),D0=new q(1,1,1),bs=new q,Vo=new q,Wn=new q,Bf=new $e,zf=new un,Ji=class s{constructor(e=0,t=0,n=0,i=s.DEFAULT_ORDER){this.isEuler=!0,this._x=e,this._y=t,this._z=n,this._order=i}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get order(){return this._order}set order(e){this._order=e,this._onChangeCallback()}set(e,t,n,i=this._order){return this._x=e,this._y=t,this._z=n,this._order=i,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(e){return this._x=e._x,this._y=e._y,this._z=e._z,this._order=e._order,this._onChangeCallback(),this}setFromRotationMatrix(e,t=this._order,n=!0){let i=e.elements,r=i[0],a=i[4],o=i[8],c=i[1],l=i[5],u=i[9],h=i[2],d=i[6],f=i[10];switch(t){case"XYZ":this._y=Math.asin(dt(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(-u,f),this._z=Math.atan2(-a,r)):(this._x=Math.atan2(d,l),this._z=0);break;case"YXZ":this._x=Math.asin(-dt(u,-1,1)),Math.abs(u)<.9999999?(this._y=Math.atan2(o,f),this._z=Math.atan2(c,l)):(this._y=Math.atan2(-h,r),this._z=0);break;case"ZXY":this._x=Math.asin(dt(d,-1,1)),Math.abs(d)<.9999999?(this._y=Math.atan2(-h,f),this._z=Math.atan2(-a,l)):(this._y=0,this._z=Math.atan2(c,r));break;case"ZYX":this._y=Math.asin(-dt(h,-1,1)),Math.abs(h)<.9999999?(this._x=Math.atan2(d,f),this._z=Math.atan2(c,r)):(this._x=0,this._z=Math.atan2(-a,l));break;case"YZX":this._z=Math.asin(dt(c,-1,1)),Math.abs(c)<.9999999?(this._x=Math.atan2(-u,l),this._y=Math.atan2(-h,r)):(this._x=0,this._y=Math.atan2(o,f));break;case"XZY":this._z=Math.asin(-dt(a,-1,1)),Math.abs(a)<.9999999?(this._x=Math.atan2(d,l),this._y=Math.atan2(o,r)):(this._x=Math.atan2(-u,f),this._y=0);break;default:Je("Euler: .setFromRotationMatrix() encountered an unknown order: "+t)}return this._order=t,n===!0&&this._onChangeCallback(),this}setFromQuaternion(e,t,n){return Bf.makeRotationFromQuaternion(e),this.setFromRotationMatrix(Bf,t,n)}setFromVector3(e,t=this._order){return this.set(e.x,e.y,e.z,t)}reorder(e){return zf.setFromEuler(this),this.setFromQuaternion(zf,e)}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._order===this._order}fromArray(e){return this._x=e[0],this._y=e[1],this._z=e[2],e[3]!==void 0&&(this._order=e[3]),this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._order,e}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};Ji.DEFAULT_ORDER="XYZ";var Ur=class{constructor(){this.mask=1}set(e){this.mask=(1<<e|0)>>>0}enable(e){this.mask|=1<<e|0}enableAll(){this.mask=-1}toggle(e){this.mask^=1<<e|0}disable(e){this.mask&=~(1<<e|0)}disableAll(){this.mask=0}test(e){return(this.mask&e.mask)!==0}isEnabled(e){return(this.mask&(1<<e|0))!==0}},F0=0,Gf=new q,vr=new un,Hi=new $e,Wo=new q,Ma=new q,N0=new q,k0=new un,Hf=new q(1,0,0),Vf=new q(0,1,0),Wf=new q(0,0,1),qf={type:"added"},U0={type:"removed"},_r={type:"childadded",child:null},Du={type:"childremoved",child:null},Ot=class s extends mi{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:F0++}),this.uuid=Si(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=s.DEFAULT_UP.clone();let e=new q,t=new Ji,n=new un,i=new q(1,1,1);function r(){n.setFromEuler(t,!1)}function a(){t.setFromQuaternion(n,void 0,!1)}t._onChange(r),n._onChange(a),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:e},rotation:{configurable:!0,enumerable:!0,value:t},quaternion:{configurable:!0,enumerable:!0,value:n},scale:{configurable:!0,enumerable:!0,value:i},modelViewMatrix:{value:new $e},normalMatrix:{value:new rt}}),this.matrix=new $e,this.matrixWorld=new $e,this.matrixAutoUpdate=s.DEFAULT_MATRIX_AUTO_UPDATE,this.matrixWorldAutoUpdate=s.DEFAULT_MATRIX_WORLD_AUTO_UPDATE,this.matrixWorldNeedsUpdate=!1,this.layers=new Ur,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.customDepthMaterial=void 0,this.customDistanceMaterial=void 0,this.static=!1,this.userData={},this.pivot=null}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(e){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(e),this.matrix.decompose(this.position,this.quaternion,this.scale),this.pivot!==null&&this.position.copy(this.pivot).applyMatrix4(this.matrix).sub(this.pivot)}applyQuaternion(e){return this.quaternion.premultiply(e),this}setRotationFromAxisAngle(e,t){this.quaternion.setFromAxisAngle(e,t)}setRotationFromEuler(e){this.quaternion.setFromEuler(e,!0)}setRotationFromMatrix(e){this.quaternion.setFromRotationMatrix(e)}setRotationFromQuaternion(e){this.quaternion.copy(e)}rotateOnAxis(e,t){return vr.setFromAxisAngle(e,t),this.quaternion.multiply(vr),this}rotateOnWorldAxis(e,t){return vr.setFromAxisAngle(e,t),this.quaternion.premultiply(vr),this}rotateX(e){return this.rotateOnAxis(Hf,e)}rotateY(e){return this.rotateOnAxis(Vf,e)}rotateZ(e){return this.rotateOnAxis(Wf,e)}translateOnAxis(e,t){return Gf.copy(e).applyQuaternion(this.quaternion),this.position.add(Gf.multiplyScalar(t)),this}translateX(e){return this.translateOnAxis(Hf,e)}translateY(e){return this.translateOnAxis(Vf,e)}translateZ(e){return this.translateOnAxis(Wf,e)}localToWorld(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(this.matrixWorld)}worldToLocal(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(Hi.copy(this.matrixWorld).invert())}lookAt(e,t,n){e.isVector3?Wo.copy(e):Wo.set(e,t,n);let i=this.parent;this.updateWorldMatrix(!0,!1),Ma.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?Hi.lookAt(Ma,Wo,this.up):Hi.lookAt(Wo,Ma,this.up),this.quaternion.setFromRotationMatrix(Hi),i&&(Hi.extractRotation(i.matrixWorld),vr.setFromRotationMatrix(Hi),this.quaternion.premultiply(vr.invert()))}add(e){if(arguments.length>1){for(let t=0;t<arguments.length;t++)this.add(arguments[t]);return this}return e===this?(nt("Object3D.add: object can't be added as a child of itself.",e),this):(e&&e.isObject3D?(e.removeFromParent(),e.parent=this,this.children.push(e),e.dispatchEvent(qf),_r.child=e,this.dispatchEvent(_r),_r.child=null):nt("Object3D.add: object not an instance of THREE.Object3D.",e),this)}remove(e){if(arguments.length>1){for(let n=0;n<arguments.length;n++)this.remove(arguments[n]);return this}let t=this.children.indexOf(e);return t!==-1&&(e.parent=null,this.children.splice(t,1),e.dispatchEvent(U0),Du.child=e,this.dispatchEvent(Du),Du.child=null),this}removeFromParent(){let e=this.parent;return e!==null&&e.remove(this),this}clear(){return this.remove(...this.children)}attach(e){return this.updateWorldMatrix(!0,!1),Hi.copy(this.matrixWorld).invert(),e.parent!==null&&(e.parent.updateWorldMatrix(!0,!1),Hi.multiply(e.parent.matrixWorld)),e.applyMatrix4(Hi),e.removeFromParent(),e.parent=this,this.children.push(e),e.updateWorldMatrix(!1,!0),e.dispatchEvent(qf),_r.child=e,this.dispatchEvent(_r),_r.child=null,this}getObjectById(e){return this.getObjectByProperty("id",e)}getObjectByName(e){return this.getObjectByProperty("name",e)}getObjectByProperty(e,t){if(this[e]===t)return this;for(let n=0,i=this.children.length;n<i;n++){let a=this.children[n].getObjectByProperty(e,t);if(a!==void 0)return a}}getObjectsByProperty(e,t,n=[]){this[e]===t&&n.push(this);let i=this.children;for(let r=0,a=i.length;r<a;r++)i[r].getObjectsByProperty(e,t,n);return n}getWorldPosition(e){return this.updateWorldMatrix(!0,!1),e.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Ma,e,N0),e}getWorldScale(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Ma,k0,e),e}getWorldDirection(e){this.updateWorldMatrix(!0,!1);let t=this.matrixWorld.elements;return e.set(t[8],t[9],t[10]).normalize()}raycast(){}intersectsFrustum(){return!0}traverse(e){e(this);let t=this.children;for(let n=0,i=t.length;n<i;n++)t[n].traverse(e)}traverseVisible(e){if(this.visible===!1)return;e(this);let t=this.children;for(let n=0,i=t.length;n<i;n++)t[n].traverseVisible(e)}traverseAncestors(e){let t=this.parent;t!==null&&(e(t),t.traverseAncestors(e))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale);let e=this.pivot;if(e!==null){let t=e.x,n=e.y,i=e.z,r=this.matrix.elements;r[12]+=t-r[0]*t-r[4]*n-r[8]*i,r[13]+=n-r[1]*t-r[5]*n-r[9]*i,r[14]+=i-r[2]*t-r[6]*n-r[10]*i}this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(e){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||e)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,e=!0);let t=this.children;for(let n=0,i=t.length;n<i;n++)t[n].updateMatrixWorld(e)}updateWorldMatrix(e,t,n=!1){let i=this.parent;if(e===!0&&i!==null&&i.updateWorldMatrix(!0,!1),this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||n)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,n=!0),t===!0){let r=this.children;for(let a=0,o=r.length;a<o;a++)r[a].updateWorldMatrix(!1,!0,n)}}toJSON(e){let t=e===void 0||typeof e=="string",n={};t&&(e={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},n.metadata={version:4.7,type:"Object",generator:"Object3D.toJSON"});let i={};i.uuid=this.uuid,i.type=this.type,i.name=this.name,i.castShadow=this.castShadow,i.receiveShadow=this.receiveShadow,i.visible=this.visible,i.frustumCulled=this.frustumCulled,i.renderOrder=this.renderOrder,i.static=this.static,i.matrixAutoUpdate=this.matrixAutoUpdate,Object.keys(this.userData).length>0&&(i.userData=this.userData),i.layers=this.layers.mask,i.matrix=this.matrix.toArray(),i.up=this.up.toArray(),this.pivot!==null&&(i.pivot=this.pivot.toArray()),this.morphTargetDictionary!==void 0&&(i.morphTargetDictionary=Object.assign({},this.morphTargetDictionary)),this.morphTargetInfluences!==void 0&&(i.morphTargetInfluences=this.morphTargetInfluences.slice()),this.isInstancedMesh&&(i.type="InstancedMesh",i.count=this.count,i.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(i.instanceColor=this.instanceColor.toJSON())),this.isBatchedMesh&&(i.type="BatchedMesh",i.perObjectFrustumCulled=this.perObjectFrustumCulled,i.sortObjects=this.sortObjects,i.drawRanges=this._drawRanges,i.reservedRanges=this._reservedRanges,i.geometryInfo=this._geometryInfo.map(o=>({...o,boundingBox:o.boundingBox?o.boundingBox.toJSON():void 0,boundingSphere:o.boundingSphere?o.boundingSphere.toJSON():void 0})),i.instanceInfo=this._instanceInfo.map(o=>({...o})),i.availableInstanceIds=this._availableInstanceIds.slice(),i.availableGeometryIds=this._availableGeometryIds.slice(),i.nextIndexStart=this._nextIndexStart,i.nextVertexStart=this._nextVertexStart,i.geometryCount=this._geometryCount,i.maxInstanceCount=this._maxInstanceCount,i.maxVertexCount=this._maxVertexCount,i.maxIndexCount=this._maxIndexCount,i.geometryInitialized=this._geometryInitialized,i.matricesTexture=this._matricesTexture.toJSON(e),i.indirectTexture=this._indirectTexture.toJSON(e),this._colorsTexture!==null&&(i.colorsTexture=this._colorsTexture.toJSON(e)),this.boundingSphere!==null&&(i.boundingSphere=this.boundingSphere.toJSON()),this.boundingBox!==null&&(i.boundingBox=this.boundingBox.toJSON()));function r(o,c){return o[c.uuid]===void 0&&(o[c.uuid]=c.toJSON(e)),c.uuid}if(this.isScene)this.background&&(this.background.isColor?i.background=this.background.toJSON():this.background.isTexture&&(i.background=this.background.toJSON(e).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(i.environment=this.environment.toJSON(e).uuid);else if(this.isMesh||this.isLine||this.isPoints){i.geometry=r(e.geometries,this.geometry);let o=this.geometry.parameters;if(o!==void 0&&o.shapes!==void 0){let c=o.shapes;if(Array.isArray(c))for(let l=0,u=c.length;l<u;l++){let h=c[l];r(e.shapes,h)}else r(e.shapes,c)}}if(this.isSkinnedMesh&&(i.bindMode=this.bindMode,i.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(r(e.skeletons,this.skeleton),i.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let o=[];for(let c=0,l=this.material.length;c<l;c++)o.push(r(e.materials,this.material[c]));i.material=o}else i.material=r(e.materials,this.material);if(this.children.length>0){i.children=[];for(let o=0;o<this.children.length;o++)i.children.push(this.children[o].toJSON(e).object)}if(this.animations.length>0){i.animations=[];for(let o=0;o<this.animations.length;o++){let c=this.animations[o];i.animations.push(r(e.animations,c))}}if(t){let o=a(e.geometries),c=a(e.materials),l=a(e.textures),u=a(e.images),h=a(e.shapes),d=a(e.skeletons),f=a(e.animations),p=a(e.nodes);o.length>0&&(n.geometries=o),c.length>0&&(n.materials=c),l.length>0&&(n.textures=l),u.length>0&&(n.images=u),h.length>0&&(n.shapes=h),d.length>0&&(n.skeletons=d),f.length>0&&(n.animations=f),p.length>0&&(n.nodes=p)}return n.object=i,n;function a(o){let c=[];for(let l in o){let u=o[l];delete u.metadata,c.push(u)}return c}}clone(e){return new this.constructor().copy(this,e)}copy(e,t=!0){if(this.name=e.name,this.up.copy(e.up),this.position.copy(e.position),this.rotation.order=e.rotation.order,this.quaternion.copy(e.quaternion),this.scale.copy(e.scale),this.pivot=e.pivot!==null?e.pivot.clone():null,this.matrix.copy(e.matrix),this.matrixWorld.copy(e.matrixWorld),this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrixWorldAutoUpdate=e.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=e.matrixWorldNeedsUpdate,this.layers.mask=e.layers.mask,this.visible=e.visible,this.castShadow=e.castShadow,this.receiveShadow=e.receiveShadow,this.frustumCulled=e.frustumCulled,this.renderOrder=e.renderOrder,this.static=e.static,this.animations=e.animations.slice(),this.userData=JSON.parse(JSON.stringify(e.userData)),t===!0)for(let n=0;n<e.children.length;n++){let i=e.children[n];this.add(i.clone())}return this}dispose(){this.dispatchEvent({type:"dispose"})}};Ot.DEFAULT_UP=new q(0,1,0);Ot.DEFAULT_MATRIX_AUTO_UPDATE=!0;Ot.DEFAULT_MATRIX_WORLD_AUTO_UPDATE=!0;var mt=class extends Ot{constructor(){super(),this.isGroup=!0,this.type="Group"}},O0={type:"move"},Or=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new mt,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new mt,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new q,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new q),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new mt,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new q,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new q,this._grip.eventsEnabled=!1),this._grip}dispatchEvent(e){return this._targetRay!==null&&this._targetRay.dispatchEvent(e),this._grip!==null&&this._grip.dispatchEvent(e),this._hand!==null&&this._hand.dispatchEvent(e),this}connect(e){if(e&&e.hand){let t=this._hand;if(t)for(let n of e.hand.values())this._getHandJoint(t,n)}return this.dispatchEvent({type:"connected",data:e}),this}disconnect(e){return this.dispatchEvent({type:"disconnected",data:e}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(e,t,n){let i=null,r=null,a=null,o=this._targetRay,c=this._grip,l=this._hand;if(e&&t.session.visibilityState!=="visible-blurred"){if(l&&e.hand){a=!0;for(let v of e.hand.values()){let g=t.getJointPose(v,n),m=this._getHandJoint(l,v);g!==null&&(m.matrix.fromArray(g.transform.matrix),m.matrix.decompose(m.position,m.quaternion,m.scale),m.matrixWorldNeedsUpdate=!0,m.jointRadius=g.radius),m.visible=g!==null}let u=l.joints["index-finger-tip"],h=l.joints["thumb-tip"],d=u.position.distanceTo(h.position),f=.02,p=.005;l.inputState.pinching&&d>f+p?(l.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:e.handedness,target:this})):!l.inputState.pinching&&d<=f-p&&(l.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:e.handedness,target:this}))}else c!==null&&e.gripSpace&&(r=t.getPose(e.gripSpace,n),r!==null&&(c.matrix.fromArray(r.transform.matrix),c.matrix.decompose(c.position,c.quaternion,c.scale),c.matrixWorldNeedsUpdate=!0,r.linearVelocity?(c.hasLinearVelocity=!0,c.linearVelocity.copy(r.linearVelocity)):c.hasLinearVelocity=!1,r.angularVelocity?(c.hasAngularVelocity=!0,c.angularVelocity.copy(r.angularVelocity)):c.hasAngularVelocity=!1,c.eventsEnabled&&c.dispatchEvent({type:"gripUpdated",data:e,target:this})));o!==null&&(i=t.getPose(e.targetRaySpace,n),i===null&&r!==null&&(i=r),i!==null&&(o.matrix.fromArray(i.transform.matrix),o.matrix.decompose(o.position,o.quaternion,o.scale),o.matrixWorldNeedsUpdate=!0,i.linearVelocity?(o.hasLinearVelocity=!0,o.linearVelocity.copy(i.linearVelocity)):o.hasLinearVelocity=!1,i.angularVelocity?(o.hasAngularVelocity=!0,o.angularVelocity.copy(i.angularVelocity)):o.hasAngularVelocity=!1,this.dispatchEvent(O0)))}return o!==null&&(o.visible=i!==null),c!==null&&(c.visible=r!==null),l!==null&&(l.visible=a!==null),this}_getHandJoint(e,t){if(e.joints[t.jointName]===void 0){let n=new mt;n.matrixAutoUpdate=!1,n.visible=!1,e.joints[t.jointName]=n,e.add(n)}return e.joints[t.jointName]}},hm={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},xs={h:0,s:0,l:0},qo={h:0,s:0,l:0};function Fu(s,e,t){return t<0&&(t+=1),t>1&&(t-=1),t<1/6?s+(e-s)*6*t:t<1/2?e:t<2/3?s+(e-s)*6*(2/3-t):s}var Ve=class{constructor(e,t,n){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(e,t,n)}set(e,t,n){if(t===void 0&&n===void 0){let i=e;i&&i.isColor?this.copy(i):typeof i=="number"?this.setHex(i):typeof i=="string"&&this.setStyle(i)}else this.setRGB(e,t,n);return this}setScalar(e){return this.r=e,this.g=e,this.b=e,this}setHex(e,t=jt){return e=Math.floor(e),this.r=(e>>16&255)/255,this.g=(e>>8&255)/255,this.b=(e&255)/255,ht.colorSpaceToWorking(this,t),this}setRGB(e,t,n,i=ht.workingColorSpace){return this.r=e,this.g=t,this.b=n,ht.colorSpaceToWorking(this,i),this}setHSL(e,t,n,i=ht.workingColorSpace){if(e=Xh(e,1),t=dt(t,0,1),n=dt(n,0,1),t===0)this.r=this.g=this.b=n;else{let r=n<=.5?n*(1+t):n+t-n*t,a=2*n-r;this.r=Fu(a,r,e+1/3),this.g=Fu(a,r,e),this.b=Fu(a,r,e-1/3)}return ht.colorSpaceToWorking(this,i),this}setStyle(e,t=jt){function n(r){r!==void 0&&parseFloat(r)<1&&Je("Color: Alpha component of "+e+" will be ignored.")}let i;if(i=/^(\w+)\(([^\)]*)\)/.exec(e)){let r,a=i[1],o=i[2];switch(a){case"rgb":case"rgba":if(r=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(255,parseInt(r[1],10))/255,Math.min(255,parseInt(r[2],10))/255,Math.min(255,parseInt(r[3],10))/255,t);if(r=/^\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(100,parseFloat(r[1]))/100,Math.min(100,parseFloat(r[2]))/100,Math.min(100,parseFloat(r[3]))/100,t);break;case"hsl":case"hsla":if(r=/^\s*([+-]?(?:\d+(?:\.\d+)?|\.\d+))\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(r[4]),this.setHSL(parseFloat(r[1])/360,parseFloat(r[2])/100,parseFloat(r[3])/100,t);break;default:Je("Color: Unknown color model "+e)}}else if(i=/^\#([A-Fa-f\d]+)$/.exec(e)){let r=i[1],a=r.length;if(a===3)return this.setRGB(parseInt(r.charAt(0),16)/15,parseInt(r.charAt(1),16)/15,parseInt(r.charAt(2),16)/15,t);if(a===6)return this.setHex(parseInt(r,16),t);Je("Color: Invalid hex color "+e)}else if(e&&e.length>0)return this.setColorName(e,t);return this}setColorName(e,t=jt){let n=hm[e.toLowerCase()];return n!==void 0?this.setHex(n,t):Je("Color: Unknown color "+e),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(e){return this.r=e.r,this.g=e.g,this.b=e.b,this}copySRGBToLinear(e){return this.r=ji(e.r),this.g=ji(e.g),this.b=ji(e.b),this}copyLinearToSRGB(e){return this.r=Lr(e.r),this.g=Lr(e.g),this.b=Lr(e.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(e=jt){return ht.workingToColorSpace(yn.copy(this),e),Math.round(dt(yn.r*255,0,255))*65536+Math.round(dt(yn.g*255,0,255))*256+Math.round(dt(yn.b*255,0,255))}getHexString(e=jt){return("000000"+this.getHex(e).toString(16)).slice(-6)}getHSL(e,t=ht.workingColorSpace){ht.workingToColorSpace(yn.copy(this),t);let n=yn.r,i=yn.g,r=yn.b,a=Math.max(n,i,r),o=Math.min(n,i,r),c,l,u=(o+a)/2;if(o===a)c=0,l=0;else{let h=a-o;switch(l=u<=.5?h/(a+o):h/(2-a-o),a){case n:c=(i-r)/h+(i<r?6:0);break;case i:c=(r-n)/h+2;break;case r:c=(n-i)/h+4;break}c/=6}return e.h=c,e.s=l,e.l=u,e}getRGB(e,t=ht.workingColorSpace){return ht.workingToColorSpace(yn.copy(this),t),e.r=yn.r,e.g=yn.g,e.b=yn.b,e}getStyle(e=jt){ht.workingToColorSpace(yn.copy(this),e);let t=yn.r,n=yn.g,i=yn.b;return e!==jt?`color(${e} ${t.toFixed(3)} ${n.toFixed(3)} ${i.toFixed(3)})`:`rgb(${Math.round(t*255)},${Math.round(n*255)},${Math.round(i*255)})`}offsetHSL(e,t,n){return this.getHSL(xs),this.setHSL(xs.h+e,xs.s+t,xs.l+n)}add(e){return this.r+=e.r,this.g+=e.g,this.b+=e.b,this}addColors(e,t){return this.r=e.r+t.r,this.g=e.g+t.g,this.b=e.b+t.b,this}addScalar(e){return this.r+=e,this.g+=e,this.b+=e,this}sub(e){return this.r=Math.max(0,this.r-e.r),this.g=Math.max(0,this.g-e.g),this.b=Math.max(0,this.b-e.b),this}multiply(e){return this.r*=e.r,this.g*=e.g,this.b*=e.b,this}multiplyScalar(e){return this.r*=e,this.g*=e,this.b*=e,this}lerp(e,t){return this.r+=(e.r-this.r)*t,this.g+=(e.g-this.g)*t,this.b+=(e.b-this.b)*t,this}lerpColors(e,t,n){return this.r=e.r+(t.r-e.r)*n,this.g=e.g+(t.g-e.g)*n,this.b=e.b+(t.b-e.b)*n,this}lerpHSL(e,t){this.getHSL(xs),e.getHSL(qo);let n=Da(xs.h,qo.h,t),i=Da(xs.s,qo.s,t),r=Da(xs.l,qo.l,t);return this.setHSL(n,i,r),this}setFromVector3(e){return this.r=e.x,this.g=e.y,this.b=e.z,this}applyMatrix3(e){let t=this.r,n=this.g,i=this.b,r=e.elements;return this.r=r[0]*t+r[3]*n+r[6]*i,this.g=r[1]*t+r[4]*n+r[7]*i,this.b=r[2]*t+r[5]*n+r[8]*i,this}equals(e){return e.r===this.r&&e.g===this.g&&e.b===this.b}fromArray(e,t=0){return this.r=e[t],this.g=e[t+1],this.b=e[t+2],this}toArray(e=[],t=0){return e[t]=this.r,e[t+1]=this.g,e[t+2]=this.b,e}fromBufferAttribute(e,t){return this.r=e.getX(t),this.g=e.getY(t),this.b=e.getZ(t),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},yn=new Ve;Ve.NAMES=hm;var $i=class extends Ot{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.backgroundRotation=new Ji,this.environmentIntensity=1,this.environmentRotation=new Ji,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(e,t){return super.copy(e,t),this.background=e.background!==null?e.background.clone():null,this.environment=e.environment!==null?e.environment.clone():null,this.fog=e.fog!==null?e.fog.clone():null,this.backgroundBlurriness=e.backgroundBlurriness,this.backgroundIntensity=e.backgroundIntensity,this.backgroundRotation.copy(e.backgroundRotation),this.environmentIntensity=e.environmentIntensity,this.environmentRotation.copy(e.environmentRotation),this.overrideMaterial=e.overrideMaterial!==null?e.overrideMaterial.clone():null,this.matrixAutoUpdate=e.matrixAutoUpdate,this}toJSON(e){let t=super.toJSON(e);return this.fog!==null&&(t.object.fog=this.fog.toJSON()),t.object.backgroundBlurriness=this.backgroundBlurriness,t.object.backgroundIntensity=this.backgroundIntensity,t.object.backgroundRotation=this.backgroundRotation.toArray(),t.object.environmentIntensity=this.environmentIntensity,t.object.environmentRotation=this.environmentRotation.toArray(),t}},fi=new q,Vi=new q,Nu=new q,Wi=new q,yr=new q,Mr=new q,Xf=new q,ku=new q,Uu=new q,Ou=new q,Bu=new tt,zu=new tt,Gu=new tt,Ss=class s{constructor(e=new q,t=new q,n=new q){this.a=e,this.b=t,this.c=n}static getNormal(e,t,n,i){i.subVectors(n,t),fi.subVectors(e,t),i.cross(fi);let r=i.lengthSq();return r>0?i.multiplyScalar(1/Math.sqrt(r)):i.set(0,0,0)}static getBarycoord(e,t,n,i,r){fi.subVectors(i,t),Vi.subVectors(n,t),Nu.subVectors(e,t);let a=fi.dot(fi),o=fi.dot(Vi),c=fi.dot(Nu),l=Vi.dot(Vi),u=Vi.dot(Nu),h=a*l-o*o;if(h===0)return r.set(0,0,0),null;let d=1/h,f=(l*c-o*u)*d,p=(a*u-o*c)*d;return r.set(1-f-p,p,f)}static containsPoint(e,t,n,i){return this.getBarycoord(e,t,n,i,Wi)===null?!1:Wi.x>=0&&Wi.y>=0&&Wi.x+Wi.y<=1}static getInterpolation(e,t,n,i,r,a,o,c){return this.getBarycoord(e,t,n,i,Wi)===null?(c.x=0,c.y=0,"z"in c&&(c.z=0),"w"in c&&(c.w=0),null):(c.setScalar(0),c.addScaledVector(r,Wi.x),c.addScaledVector(a,Wi.y),c.addScaledVector(o,Wi.z),c)}static getInterpolatedAttribute(e,t,n,i,r,a){return Bu.setScalar(0),zu.setScalar(0),Gu.setScalar(0),Bu.fromBufferAttribute(e,t),zu.fromBufferAttribute(e,n),Gu.fromBufferAttribute(e,i),a.setScalar(0),a.addScaledVector(Bu,r.x),a.addScaledVector(zu,r.y),a.addScaledVector(Gu,r.z),a}static isFrontFacing(e,t,n,i){return fi.subVectors(n,t),Vi.subVectors(e,t),fi.cross(Vi).dot(i)<0}set(e,t,n){return this.a.copy(e),this.b.copy(t),this.c.copy(n),this}setFromPointsAndIndices(e,t,n,i){return this.a.copy(e[t]),this.b.copy(e[n]),this.c.copy(e[i]),this}setFromAttributeAndIndices(e,t,n,i){return this.a.fromBufferAttribute(e,t),this.b.fromBufferAttribute(e,n),this.c.fromBufferAttribute(e,i),this}clone(){return new this.constructor().copy(this)}copy(e){return this.a.copy(e.a),this.b.copy(e.b),this.c.copy(e.c),this}getArea(){return fi.subVectors(this.c,this.b),Vi.subVectors(this.a,this.b),fi.cross(Vi).length()*.5}getMidpoint(e){return e.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(e){return s.getNormal(this.a,this.b,this.c,e)}getPlane(e){return e.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(e,t){return s.getBarycoord(e,this.a,this.b,this.c,t)}getInterpolation(e,t,n,i,r){return s.getInterpolation(e,this.a,this.b,this.c,t,n,i,r)}containsPoint(e){return s.containsPoint(e,this.a,this.b,this.c)}isFrontFacing(e){return s.isFrontFacing(this.a,this.b,this.c,e)}intersectsBox(e){return e.intersectsTriangle(this)}closestPointToPoint(e,t){let n=this.a,i=this.b,r=this.c,a,o;yr.subVectors(i,n),Mr.subVectors(r,n),ku.subVectors(e,n);let c=yr.dot(ku),l=Mr.dot(ku);if(c<=0&&l<=0)return t.copy(n);Uu.subVectors(e,i);let u=yr.dot(Uu),h=Mr.dot(Uu);if(u>=0&&h<=u)return t.copy(i);let d=c*h-u*l;if(d<=0&&c>=0&&u<=0&&c-u>0)return a=c/(c-u),t.copy(n).addScaledVector(yr,a);Ou.subVectors(e,r);let f=yr.dot(Ou),p=Mr.dot(Ou);if(p>=0&&f<=p)return t.copy(r);let v=f*l-c*p;if(v<=0&&l>=0&&p<=0)return o=l/(l-p),t.copy(n).addScaledVector(Mr,o);let g=u*p-f*h;if(g<=0&&h-u>=0&&f-p>=0)return Xf.subVectors(r,i),o=(h-u)/(h-u+(f-p)),t.copy(i).addScaledVector(Xf,o);let m=1/(g+v+d);return a=v*m,o=d*m,t.copy(n).addScaledVector(yr,a).addScaledVector(Mr,o)}equals(e){return e.a.equals(this.a)&&e.b.equals(this.b)&&e.c.equals(this.c)}},Pn=class{constructor(e=new q(1/0,1/0,1/0),t=new q(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=e,this.max=t}set(e,t){return this.min.copy(e),this.max.copy(t),this}setFromArray(e){this.makeEmpty();for(let t=0,n=e.length;t<n;t+=3)this.expandByPoint(pi.fromArray(e,t));return this}setFromBufferAttribute(e){this.makeEmpty();for(let t=0,n=e.count;t<n;t++)this.expandByPoint(pi.fromBufferAttribute(e,t));return this}setFromPoints(e){this.makeEmpty();for(let t=0,n=e.length;t<n;t++)this.expandByPoint(e[t]);return this}setFromCenterAndSize(e,t){let n=pi.copy(t).multiplyScalar(.5);return this.min.copy(e).sub(n),this.max.copy(e).add(n),this}setFromObject(e,t=!1){return this.makeEmpty(),this.expandByObject(e,t)}clone(){return new this.constructor().copy(this)}copy(e){return this.min.copy(e.min),this.max.copy(e.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(e){return this.isEmpty()?e.set(0,0,0):e.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(e){return this.isEmpty()?e.set(0,0,0):e.subVectors(this.max,this.min)}expandByPoint(e){return this.min.min(e),this.max.max(e),this}expandByVector(e){return this.min.sub(e),this.max.add(e),this}expandByScalar(e){return this.min.addScalar(-e),this.max.addScalar(e),this}expandByObject(e,t=!1){e.updateWorldMatrix(!1,!1);let n=e.geometry;if(n!==void 0){let r=n.getAttribute("position");if(t===!0&&r!==void 0&&e.isInstancedMesh!==!0&&e.isBatchedMesh!==!0)for(let a=0,o=r.count;a<o;a++)e.isMesh===!0?e.getVertexPosition(a,pi):pi.fromBufferAttribute(r,a),pi.applyMatrix4(e.matrixWorld),this.expandByPoint(pi);else e.boundingBox!==void 0?(e.boundingBox===null&&e.computeBoundingBox(),Xo.copy(e.boundingBox)):(n.boundingBox===null&&n.computeBoundingBox(),Xo.copy(n.boundingBox)),Xo.applyMatrix4(e.matrixWorld),this.union(Xo)}let i=e.children;for(let r=0,a=i.length;r<a;r++)this.expandByObject(i[r],t);return this}containsPoint(e){return e.x>=this.min.x&&e.x<=this.max.x&&e.y>=this.min.y&&e.y<=this.max.y&&e.z>=this.min.z&&e.z<=this.max.z}containsBox(e){return this.min.x<=e.min.x&&e.max.x<=this.max.x&&this.min.y<=e.min.y&&e.max.y<=this.max.y&&this.min.z<=e.min.z&&e.max.z<=this.max.z}getParameter(e,t){return t.set((e.x-this.min.x)/(this.max.x-this.min.x),(e.y-this.min.y)/(this.max.y-this.min.y),(e.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(e){return e.max.x>=this.min.x&&e.min.x<=this.max.x&&e.max.y>=this.min.y&&e.min.y<=this.max.y&&e.max.z>=this.min.z&&e.min.z<=this.max.z}intersectsSphere(e){return this.clampPoint(e.center,pi),pi.distanceToSquared(e.center)<=e.radius*e.radius}intersectsPlane(e){let t,n;return e.normal.x>0?(t=e.normal.x*this.min.x,n=e.normal.x*this.max.x):(t=e.normal.x*this.max.x,n=e.normal.x*this.min.x),e.normal.y>0?(t+=e.normal.y*this.min.y,n+=e.normal.y*this.max.y):(t+=e.normal.y*this.max.y,n+=e.normal.y*this.min.y),e.normal.z>0?(t+=e.normal.z*this.min.z,n+=e.normal.z*this.max.z):(t+=e.normal.z*this.max.z,n+=e.normal.z*this.min.z),t<=-e.constant&&n>=-e.constant}intersectsTriangle(e){if(this.isEmpty())return!1;this.getCenter(Sa),Ko.subVectors(this.max,Sa),Sr.subVectors(e.a,Sa),wr.subVectors(e.b,Sa),Er.subVectors(e.c,Sa),vs.subVectors(wr,Sr),_s.subVectors(Er,wr),zs.subVectors(Sr,Er);let t=[0,-vs.z,vs.y,0,-_s.z,_s.y,0,-zs.z,zs.y,vs.z,0,-vs.x,_s.z,0,-_s.x,zs.z,0,-zs.x,-vs.y,vs.x,0,-_s.y,_s.x,0,-zs.y,zs.x,0];return!Hu(t,Sr,wr,Er,Ko)||(t=[1,0,0,0,1,0,0,0,1],!Hu(t,Sr,wr,Er,Ko))?!1:(jo.crossVectors(vs,_s),t=[jo.x,jo.y,jo.z],Hu(t,Sr,wr,Er,Ko))}clampPoint(e,t){return t.copy(e).clamp(this.min,this.max)}distanceToPoint(e){return this.clampPoint(e,pi).distanceTo(e)}getBoundingSphere(e){return this.isEmpty()?e.makeEmpty():(this.getCenter(e.center),e.radius=this.getSize(pi).length()*.5),e}intersect(e){return this.min.max(e.min),this.max.min(e.max),this.isEmpty()&&this.makeEmpty(),this}union(e){return this.min.min(e.min),this.max.max(e.max),this}applyMatrix4(e){return this.isEmpty()?this:(qi[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(e),qi[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(e),qi[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(e),qi[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(e),qi[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(e),qi[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(e),qi[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(e),qi[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(e),this.setFromPoints(qi),this)}translate(e){return this.min.add(e),this.max.add(e),this}equals(e){return e.min.equals(this.min)&&e.max.equals(this.max)}toJSON(){return{min:this.min.toArray(),max:this.max.toArray()}}fromJSON(e){return this.min.fromArray(e.min),this.max.fromArray(e.max),this}},qi=[new q,new q,new q,new q,new q,new q,new q,new q],pi=new q,Xo=new Pn,Sr=new q,wr=new q,Er=new q,vs=new q,_s=new q,zs=new q,Sa=new q,Ko=new q,jo=new q,Gs=new q;function Hu(s,e,t,n,i){for(let r=0,a=s.length-3;r<=a;r+=3){Gs.fromArray(s,r);let o=i.x*Math.abs(Gs.x)+i.y*Math.abs(Gs.y)+i.z*Math.abs(Gs.z),c=e.dot(Gs),l=t.dot(Gs),u=n.dot(Gs);if(Math.max(-Math.max(c,l,u),Math.min(c,l,u))>o)return!1}return!0}var $t=new q,Yo=new _e,B0=0,At=class extends mi{constructor(e,t,n=!1){if(super(),Array.isArray(e))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,Object.defineProperty(this,"id",{value:B0++}),this.name="",this.array=e,this.itemSize=t,this.count=e!==void 0?e.length/t:0,this.normalized=n,this.usage=Wh,this.updateRanges=[],this.gpuType=jn,this.version=0,this._normalizationScale=e!==void 0?Bl(e):void 0}onUploadCallback(){}set needsUpdate(e){e===!0&&this.version++}setUsage(e){return this.usage=e,this}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}copy(e){return this.name=e.name,this.array=new e.array.constructor(e.array),this.itemSize=e.itemSize,this.count=e.count,this.normalized=e.normalized,this.usage=e.usage,this.gpuType=e.gpuType,this._normalizationScale=e._normalizationScale,this}copyAt(e,t,n){e*=this.itemSize,n*=t.itemSize;for(let i=0,r=this.itemSize;i<r;i++)this.array[e+i]=t.array[n+i];return this}copyArray(e){return this.array.set(e),this}applyMatrix3(e){if(this.itemSize===2)for(let t=0,n=this.count;t<n;t++)Yo.fromBufferAttribute(this,t),Yo.applyMatrix3(e),this.setXY(t,Yo.x,Yo.y);else if(this.itemSize===3)for(let t=0,n=this.count;t<n;t++)$t.fromBufferAttribute(this,t),$t.applyMatrix3(e),this.setXYZ(t,$t.x,$t.y,$t.z);return this}applyMatrix4(e){for(let t=0,n=this.count;t<n;t++)$t.fromBufferAttribute(this,t),$t.applyMatrix4(e),this.setXYZ(t,$t.x,$t.y,$t.z);return this}applyNormalMatrix(e){for(let t=0,n=this.count;t<n;t++)$t.fromBufferAttribute(this,t),$t.applyNormalMatrix(e),this.setXYZ(t,$t.x,$t.y,$t.z);return this}transformDirection(e){for(let t=0,n=this.count;t<n;t++)$t.fromBufferAttribute(this,t),$t.transformDirection(e),this.setXYZ(t,$t.x,$t.y,$t.z);return this}set(e,t=0){return this.array.set(e,t),this}getComponent(e,t){let n=this.array[e*this.itemSize+t];return this.normalized&&(n=this._denormalize(n)),n}setComponent(e,t,n){return this.normalized&&(n=this._normalize(n)),this.array[e*this.itemSize+t]=n,this}getX(e){let t=this.array[e*this.itemSize];return this.normalized&&(t=this._denormalize(t)),t}setX(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize]=t,this}getY(e){let t=this.array[e*this.itemSize+1];return this.normalized&&(t=this._denormalize(t)),t}setY(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+1]=t,this}getZ(e){let t=this.array[e*this.itemSize+2];return this.normalized&&(t=this._denormalize(t)),t}setZ(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+2]=t,this}getW(e){let t=this.array[e*this.itemSize+3];return this.normalized&&(t=this._denormalize(t)),t}setW(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+3]=t,this}setXY(e,t,n){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n)),this.array[e+0]=t,this.array[e+1]=n,this}setXYZ(e,t,n,i){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n),i=this._normalize(i)),this.array[e+0]=t,this.array[e+1]=n,this.array[e+2]=i,this}setXYZW(e,t,n,i,r){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n),i=this._normalize(i),r=this._normalize(r)),this.array[e+0]=t,this.array[e+1]=n,this.array[e+2]=i,this.array[e+3]=r,this}onUpload(e){return this.onUploadCallback=e,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let e={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return e.name=this.name,e.usage=this.usage,e.gpuType=this.gpuType,e}dispose(){this.dispatchEvent({type:"dispose"})}_denormalize(e){let t=this._normalizationScale;return t!==void 0?Math.max(e/t,-1):jh(e,this.array)}_normalize(e){let t=this._normalizationScale;return t!==void 0?Math.round(e*t):Yh(e,this.array)}};var $s=class extends At{constructor(e,t,n){super(new Uint16Array(e),t,n)}};var Zs=class extends At{constructor(e,t,n){super(new Uint32Array(e),t,n)}};var gt=class extends At{constructor(e,t,n){super(new Float32Array(e),t,n)}},z0=new Pn,wa=new q,Vu=new q,Fn=class{constructor(e=new q,t=-1){this.isSphere=!0,this.center=e,this.radius=t}set(e,t){return this.center.copy(e),this.radius=t,this}setFromPoints(e,t){let n=this.center;t!==void 0?n.copy(t):z0.setFromPoints(e).getCenter(n);let i=0;for(let r=0,a=e.length;r<a;r++)i=Math.max(i,n.distanceToSquared(e[r]));return this.radius=Math.sqrt(i),this}copy(e){return this.center.copy(e.center),this.radius=e.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(e){return e.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(e){return e.distanceTo(this.center)-this.radius}intersectsSphere(e){let t=this.radius+e.radius;return e.center.distanceToSquared(this.center)<=t*t}intersectsBox(e){return e.intersectsSphere(this)}intersectsPlane(e){return Math.abs(e.distanceToPoint(this.center))<=this.radius}clampPoint(e,t){let n=this.center.distanceToSquared(e);return t.copy(e),n>this.radius*this.radius&&(t.sub(this.center).normalize(),t.multiplyScalar(this.radius).add(this.center)),t}getBoundingBox(e){return this.isEmpty()?(e.makeEmpty(),e):(e.set(this.center,this.center),e.expandByScalar(this.radius),e)}applyMatrix4(e){return this.center.applyMatrix4(e),this.radius=this.radius*e.getMaxScaleOnAxis(),this}translate(e){return this.center.add(e),this}expandByPoint(e){if(this.isEmpty())return this.center.copy(e),this.radius=0,this;wa.subVectors(e,this.center);let t=wa.lengthSq();if(t>this.radius*this.radius){let n=Math.sqrt(t),i=(n-this.radius)*.5;this.center.addScaledVector(wa,i/n),this.radius+=i}return this}union(e){return e.isEmpty()?this:this.isEmpty()?(this.copy(e),this):(this.center.equals(e.center)===!0?this.radius=Math.max(this.radius,e.radius):(Vu.subVectors(e.center,this.center).setLength(e.radius),this.expandByPoint(wa.copy(e.center).add(Vu)),this.expandByPoint(wa.copy(e.center).sub(Vu))),this)}equals(e){return e.center.equals(this.center)&&e.radius===this.radius}clone(){return new this.constructor().copy(this)}toJSON(){return{radius:this.radius,center:this.center.toArray()}}fromJSON(e){return this.radius=e.radius,this.center.fromArray(e.center),this}},G0=0,Jn=new $e,Wu=new Ot,Tr=new q,qn=new Pn,Ea=new Pn,ln=new q,Ft=class s extends mi{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:G0++}),this.uuid=Si(),this.name="",this.type="BufferGeometry",this.index=null,this.indirect=null,this.indirectOffset=0,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={},this._transformed=!1}getIndex(){return this.index}setIndex(e){return Array.isArray(e)?this.index=new(d0(e)?Zs:$s)(e,1):this.index=e,this}setIndirect(e,t=0){return this.indirect=e,this.indirectOffset=t,this}getIndirect(){return this.indirect}getAttribute(e){return this.attributes[e]}setAttribute(e,t){return this.attributes[e]=t,this}deleteAttribute(e){return delete this.attributes[e],this}hasAttribute(e){return this.attributes[e]!==void 0}addGroup(e,t,n=0){this.groups.push({start:e,count:t,materialIndex:n})}clearGroups(){this.groups=[]}setDrawRange(e,t){this.drawRange.start=e,this.drawRange.count=t}applyMatrix4(e){let t=this.attributes.position;t!==void 0&&(t.applyMatrix4(e),t.needsUpdate=!0);let n=this.attributes.normal;if(n!==void 0){let r=new rt().getNormalMatrix(e);n.applyNormalMatrix(r),n.needsUpdate=!0}let i=this.attributes.tangent;return i!==void 0&&(i.transformDirection(e),i.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this._transformed=!0,this}applyQuaternion(e){return Jn.makeRotationFromQuaternion(e),this.applyMatrix4(Jn),this}rotateX(e){return Jn.makeRotationX(e),this.applyMatrix4(Jn),this}rotateY(e){return Jn.makeRotationY(e),this.applyMatrix4(Jn),this}rotateZ(e){return Jn.makeRotationZ(e),this.applyMatrix4(Jn),this}translate(e,t,n){return Jn.makeTranslation(e,t,n),this.applyMatrix4(Jn),this}scale(e,t,n){return Jn.makeScale(e,t,n),this.applyMatrix4(Jn),this}lookAt(e){return Wu.lookAt(e),Wu.updateMatrix(),this.applyMatrix4(Wu.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(Tr).negate(),this.translate(Tr.x,Tr.y,Tr.z),this}setFromPoints(e){let t=this.getAttribute("position");if(t===void 0){let n=[];for(let i=0,r=e.length;i<r;i++){let a=e[i];n.push(a.x,a.y,a.z||0)}this.setAttribute("position",new gt(n,3))}else{let n=Math.min(e.length,t.count);for(let i=0;i<n;i++){let r=e[i];t.setXYZ(i,r.x,r.y,r.z||0)}e.length>t.count&&Je("BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry."),t.needsUpdate=!0}return this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new Pn);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){nt("BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.",this),this.boundingBox.set(new q(-1/0,-1/0,-1/0),new q(1/0,1/0,1/0));return}if(e!==void 0){if(this.boundingBox.setFromBufferAttribute(e),t)for(let n=0,i=t.length;n<i;n++){let r=t[n];qn.setFromBufferAttribute(r),this.morphTargetsRelative?(ln.addVectors(this.boundingBox.min,qn.min),this.boundingBox.expandByPoint(ln),ln.addVectors(this.boundingBox.max,qn.max),this.boundingBox.expandByPoint(ln)):(this.boundingBox.expandByPoint(qn.min),this.boundingBox.expandByPoint(qn.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&nt('BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new Fn);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){nt("BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.",this),this.boundingSphere.set(new q,1/0);return}if(e){let n=this.boundingSphere.center;if(qn.setFromBufferAttribute(e),t)for(let r=0,a=t.length;r<a;r++){let o=t[r];Ea.setFromBufferAttribute(o),this.morphTargetsRelative?(ln.addVectors(qn.min,Ea.min),qn.expandByPoint(ln),ln.addVectors(qn.max,Ea.max),qn.expandByPoint(ln)):(qn.expandByPoint(Ea.min),qn.expandByPoint(Ea.max))}qn.getCenter(n);let i=0;for(let r=0,a=e.count;r<a;r++)ln.fromBufferAttribute(e,r),i=Math.max(i,n.distanceToSquared(ln));if(t)for(let r=0,a=t.length;r<a;r++){let o=t[r],c=this.morphTargetsRelative;for(let l=0,u=o.count;l<u;l++)ln.fromBufferAttribute(o,l),c&&(Tr.fromBufferAttribute(e,l),ln.add(Tr)),i=Math.max(i,n.distanceToSquared(ln))}this.boundingSphere.radius=Math.sqrt(i),isNaN(this.boundingSphere.radius)&&nt('BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let e=this.index,t=this.attributes;if(e===null||t.position===void 0||t.normal===void 0||t.uv===void 0){nt("BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let n=t.position,i=t.normal,r=t.uv,a=this.getAttribute("tangent");(a===void 0||a.count!==n.count)&&(a=new At(new Float32Array(4*n.count),4),this.setAttribute("tangent",a));let o=[],c=[],l=new Uint8Array(n.count);for(let E=0;E<n.count;E++)o[E]=new q,c[E]=new q;let u=new q,h=new q,d=new q,f=new _e,p=new _e,v=new _e,g=new q,m=new q;function _(E,b,A){l[E]=l[b]=l[A]=1,u.fromBufferAttribute(n,E),h.fromBufferAttribute(n,b),d.fromBufferAttribute(n,A),f.fromBufferAttribute(r,E),p.fromBufferAttribute(r,b),v.fromBufferAttribute(r,A),h.sub(u),d.sub(u),p.sub(f),v.sub(f);let D=1/(p.x*v.y-v.x*p.y);isFinite(D)&&(g.copy(h).multiplyScalar(v.y).addScaledVector(d,-p.y).multiplyScalar(D),m.copy(d).multiplyScalar(p.x).addScaledVector(h,-v.x).multiplyScalar(D),o[E].add(g),o[b].add(g),o[A].add(g),c[E].add(m),c[b].add(m),c[A].add(m))}let w=this.groups;w.length===0&&(w=[{start:0,count:e.count}]);for(let E=0,b=w.length;E<b;++E){let A=w[E],D=A.start,B=A.count;for(let I=D,z=D+B;I<z;I+=3)_(e.getX(I+0),e.getX(I+1),e.getX(I+2))}let M=new q,C=new q,S=new q,x=new q;function y(E){S.fromBufferAttribute(i,E),x.copy(S);let b=o[E];M.copy(b),M.sub(S.multiplyScalar(S.dot(b))).normalize(),C.crossVectors(x,b);let D=C.dot(c[E])<0?-1:1;a.setXYZW(E,M.x,M.y,M.z,D)}for(let E=0,b=n.count;E<b;++E)l[E]&&y(E);this._transformed=!0}computeVertexNormals(){let e=this.index,t=this.getAttribute("position");if(t!==void 0){let n=this.getAttribute("normal");if(n===void 0||n.count!==t.count)n=new At(new Float32Array(t.count*3),3),this.setAttribute("normal",n);else for(let d=0,f=n.count;d<f;d++)n.setXYZ(d,0,0,0);let i=new q,r=new q,a=new q,o=new q,c=new q,l=new q,u=new q,h=new q;if(e)for(let d=0,f=e.count;d<f;d+=3){let p=e.getX(d+0),v=e.getX(d+1),g=e.getX(d+2);i.fromBufferAttribute(t,p),r.fromBufferAttribute(t,v),a.fromBufferAttribute(t,g),u.subVectors(a,r),h.subVectors(i,r),u.cross(h),o.fromBufferAttribute(n,p),c.fromBufferAttribute(n,v),l.fromBufferAttribute(n,g),o.add(u),c.add(u),l.add(u),n.setXYZ(p,o.x,o.y,o.z),n.setXYZ(v,c.x,c.y,c.z),n.setXYZ(g,l.x,l.y,l.z)}else for(let d=0,f=t.count;d<f;d+=3)i.fromBufferAttribute(t,d+0),r.fromBufferAttribute(t,d+1),a.fromBufferAttribute(t,d+2),u.subVectors(a,r),h.subVectors(i,r),u.cross(h),n.setXYZ(d+0,u.x,u.y,u.z),n.setXYZ(d+1,u.x,u.y,u.z),n.setXYZ(d+2,u.x,u.y,u.z);this.normalizeNormals(),n.needsUpdate=!0}}normalizeNormals(){let e=this.attributes.normal;for(let t=0,n=e.count;t<n;t++)ln.fromBufferAttribute(e,t),ln.normalize(),e.setXYZ(t,ln.x,ln.y,ln.z)}toNonIndexed(){function e(o,c){let l=o.array,u=o.itemSize,h=o.normalized,d=new l.constructor(c.length*u),f=0,p=0;for(let v=0,g=c.length;v<g;v++){o.isInterleavedBufferAttribute?f=c[v]*o.data.stride+o.offset:f=c[v]*u;for(let m=0;m<u;m++)d[p++]=l[f++]}return new At(d,u,h)}if(this.index===null)return Je("BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let t=new s,n=this.index.array,i=this.attributes;for(let o in i){let c=i[o],l=e(c,n);t.setAttribute(o,l)}let r=this.morphAttributes;for(let o in r){let c=[],l=r[o];for(let u=0,h=l.length;u<h;u++){let d=l[u],f=e(d,n);c.push(f)}t.morphAttributes[o]=c}t.morphTargetsRelative=this.morphTargetsRelative;let a=this.groups;for(let o=0,c=a.length;o<c;o++){let l=a[o];t.addGroup(l.start,l.count,l.materialIndex)}return t}toJSON(){let e={metadata:{version:4.7,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(e.uuid=this.uuid,e.type=this.parameters!==void 0&&this._transformed===!0?"BufferGeometry":this.type,e.name=this.name,Object.keys(this.userData).length>0&&(e.userData=this.userData),this.parameters!==void 0&&this._transformed!==!0){let c=this.parameters;for(let l in c)c[l]!==void 0&&(e[l]=c[l]);return e}e.data={attributes:{}};let t=this.index;t!==null&&(e.data.index={type:t.array.constructor.name,array:Array.prototype.slice.call(t.array)});let n=this.attributes;for(let c in n){let l=n[c];e.data.attributes[c]=l.toJSON(e.data)}let i={},r=!1;for(let c in this.morphAttributes){let l=this.morphAttributes[c],u=[];for(let h=0,d=l.length;h<d;h++){let f=l[h];u.push(f.toJSON(e.data))}u.length>0&&(i[c]=u,r=!0)}r&&(e.data.morphAttributes=i,e.data.morphTargetsRelative=this.morphTargetsRelative);let a=this.groups;a.length>0&&(e.data.groups=JSON.parse(JSON.stringify(a)));let o=this.boundingSphere;return o!==null&&(e.data.boundingSphere=o.toJSON()),e}clone(){return new this.constructor().copy(this)}copy(e){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let t={};this.name=e.name;let n=e.index;n!==null&&this.setIndex(n.clone());let i=e.attributes;for(let l in i){let u=i[l];this.setAttribute(l,u.clone(t))}let r=e.morphAttributes;for(let l in r){let u=[],h=r[l];for(let d=0,f=h.length;d<f;d++)u.push(h[d].clone(t));this.morphAttributes[l]=u}this.morphTargetsRelative=e.morphTargetsRelative;let a=e.groups;for(let l=0,u=a.length;l<u;l++){let h=a[l];this.addGroup(h.start,h.count,h.materialIndex)}let o=e.boundingBox;o!==null&&(this.boundingBox=o.clone());let c=e.boundingSphere;return c!==null&&(this.boundingSphere=c.clone()),this.drawRange.start=e.drawRange.start,this.drawRange.count=e.drawRange.count,this.userData=e.userData,this._transformed=e._transformed,this}dispose(){this.dispatchEvent({type:"dispose"})}},Br=class{constructor(e,t){this.isInterleavedBuffer=!0,this.array=e,this.stride=t,this.count=e!==void 0?e.length/t:0,this.usage=Wh,this.updateRanges=[],this.version=0,this.uuid=Si()}onUploadCallback(){}set needsUpdate(e){e===!0&&this.version++}setUsage(e){return this.usage=e,this}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}copy(e){return this.array=new e.array.constructor(e.array),this.count=e.count,this.stride=e.stride,this.usage=e.usage,this}copyAt(e,t,n){e*=this.stride,n*=t.stride;for(let i=0,r=this.stride;i<r;i++)this.array[e+i]=t.array[n+i];return this}set(e,t=0){return this.array.set(e,t),this}clone(e){e.arrayBuffers===void 0&&(e.arrayBuffers={});let t=Kf(this.array);e.arrayBuffers[t]===void 0&&(e.arrayBuffers[t]=this.array.slice(0).buffer);let n=new this.array.constructor(e.arrayBuffers[t]),i=new this.constructor(n,this.stride);return i.setUsage(this.usage),i}onUpload(e){return this.onUploadCallback=e,this}toJSON(e){e.arrayBuffers===void 0&&(e.arrayBuffers={});let t=Kf(this.array);e.arrayBuffers[t]===void 0&&(e.arrayBuffers[t]=Array.from(new Uint32Array(this.array.slice(0).buffer)));let n={uuid:this.uuid,buffer:t,type:this.array.constructor.name,stride:this.stride};return n.usage=this.usage,n}};function Kf(s){return s.buffer._uuid===void 0&&(s.buffer._uuid=Si()),s.byteOffset===0&&s.byteLength===s.buffer.byteLength?s.buffer._uuid:s.buffer._uuid+":"+s.byteOffset+":"+s.byteLength}var An=new q,zr=class s{constructor(e,t,n,i=!1){this.isInterleavedBufferAttribute=!0,this.name="",this.data=e,this.itemSize=t,this.offset=n,this.normalized=i,this._normalizationScale=e!==void 0?Bl(e.array):void 0}get count(){return this.data.count}get array(){return this.data.array}set needsUpdate(e){this.data.needsUpdate=e}applyMatrix4(e){for(let t=0,n=this.data.count;t<n;t++)An.fromBufferAttribute(this,t),An.applyMatrix4(e),this.setXYZ(t,An.x,An.y,An.z);return this}applyNormalMatrix(e){for(let t=0,n=this.count;t<n;t++)An.fromBufferAttribute(this,t),An.applyNormalMatrix(e),this.setXYZ(t,An.x,An.y,An.z);return this}transformDirection(e){for(let t=0,n=this.count;t<n;t++)An.fromBufferAttribute(this,t),An.transformDirection(e),this.setXYZ(t,An.x,An.y,An.z);return this}getComponent(e,t){let n=this.array[e*this.data.stride+this.offset+t];return this.normalized&&(n=this._denormalize(n)),n}setComponent(e,t,n){return this.normalized&&(n=this._normalize(n)),this.data.array[e*this.data.stride+this.offset+t]=n,this}setX(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset]=t,this}setY(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset+1]=t,this}setZ(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset+2]=t,this}setW(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset+3]=t,this}getX(e){let t=this.data.array[e*this.data.stride+this.offset];return this.normalized&&(t=this._denormalize(t)),t}getY(e){let t=this.data.array[e*this.data.stride+this.offset+1];return this.normalized&&(t=this._denormalize(t)),t}getZ(e){let t=this.data.array[e*this.data.stride+this.offset+2];return this.normalized&&(t=this._denormalize(t)),t}getW(e){let t=this.data.array[e*this.data.stride+this.offset+3];return this.normalized&&(t=this._denormalize(t)),t}setXY(e,t,n){return e=e*this.data.stride+this.offset,this.normalized&&(t=this._normalize(t),n=this._normalize(n)),this.data.array[e+0]=t,this.data.array[e+1]=n,this}setXYZ(e,t,n,i){return e=e*this.data.stride+this.offset,this.normalized&&(t=this._normalize(t),n=this._normalize(n),i=this._normalize(i)),this.data.array[e+0]=t,this.data.array[e+1]=n,this.data.array[e+2]=i,this}setXYZW(e,t,n,i,r){return e=e*this.data.stride+this.offset,this.normalized&&(t=this._normalize(t),n=this._normalize(n),i=this._normalize(i),r=this._normalize(r)),this.data.array[e+0]=t,this.data.array[e+1]=n,this.data.array[e+2]=i,this.data.array[e+3]=r,this}clone(e){if(e===void 0){Oa("InterleavedBufferAttribute.clone(): Cloning an interleaved buffer attribute will de-interleave buffer data.");let t=[];for(let n=0;n<this.count;n++){let i=n*this.data.stride+this.offset;for(let r=0;r<this.itemSize;r++)t.push(this.data.array[i+r])}return new At(new this.array.constructor(t),this.itemSize,this.normalized)}else return e.interleavedBuffers===void 0&&(e.interleavedBuffers={}),e.interleavedBuffers[this.data.uuid]===void 0&&(e.interleavedBuffers[this.data.uuid]=this.data.clone(e)),new s(e.interleavedBuffers[this.data.uuid],this.itemSize,this.offset,this.normalized)}toJSON(e){if(e===void 0){Oa("InterleavedBufferAttribute.toJSON(): Serializing an interleaved buffer attribute will de-interleave buffer data.");let t=[];for(let n=0;n<this.count;n++){let i=n*this.data.stride+this.offset;for(let r=0;r<this.itemSize;r++)t.push(this.data.array[i+r])}return{itemSize:this.itemSize,type:this.array.constructor.name,array:t,normalized:this.normalized}}else return e.interleavedBuffers===void 0&&(e.interleavedBuffers={}),e.interleavedBuffers[this.data.uuid]===void 0&&(e.interleavedBuffers[this.data.uuid]=this.data.toJSON(e)),{isInterleavedBufferAttribute:!0,itemSize:this.itemSize,data:this.data.uuid,offset:this.offset,normalized:this.normalized}}_denormalize(e){let t=this._normalizationScale;return t!==void 0?Math.max(e/t,-1):jh(e,this.data.array)}_normalize(e){let t=this._normalizationScale;return t!==void 0?Math.round(e*t):Yh(e,this.data.array)}},qu=new q,H0=new q,V0=new rt,Xn=class{constructor(e=new q(1,0,0),t=0){this.isPlane=!0,this.normal=e,this.constant=t}set(e,t){return this.normal.copy(e),this.constant=t,this}setComponents(e,t,n,i){return this.normal.set(e,t,n),this.constant=i,this}setFromNormalAndCoplanarPoint(e,t){return this.normal.copy(e),this.constant=-t.dot(this.normal),this}setFromCoplanarPoints(e,t,n){let i=qu.subVectors(n,t).cross(H0.subVectors(e,t)).normalize();return this.setFromNormalAndCoplanarPoint(i,e),this}copy(e){return this.normal.copy(e.normal),this.constant=e.constant,this}normalize(){let e=1/this.normal.length();return this.normal.multiplyScalar(e),this.constant*=e,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(e){return this.normal.dot(e)+this.constant}distanceToSphere(e){return this.distanceToPoint(e.center)-e.radius}projectPoint(e,t){return t.copy(e).addScaledVector(this.normal,-this.distanceToPoint(e))}intersectLine(e,t,n=!0){let i=e.delta(qu),r=this.normal.dot(i);if(r===0)return this.distanceToPoint(e.start)===0?t.copy(e.start):null;let a=-(e.start.dot(this.normal)+this.constant)/r;return n===!0&&(a<0||a>1)?null:t.copy(e.start).addScaledVector(i,a)}intersectsLine(e){let t=this.distanceToPoint(e.start),n=this.distanceToPoint(e.end);return t<0&&n>0||n<0&&t>0}intersectsBox(e){return e.intersectsPlane(this)}intersectsSphere(e){return e.intersectsPlane(this)}coplanarPoint(e){return e.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(e,t){let n=t||V0.getNormalMatrix(e),i=this.coplanarPoint(qu).applyMatrix4(e),r=this.normal.applyMatrix3(n).normalize();return this.constant=-i.dot(r),this}translate(e){return this.constant-=e.dot(this.normal),this}equals(e){return e.normal.equals(this.normal)&&e.constant===this.constant}clone(){return new this.constructor().copy(this)}toJSON(){return{normal:this.normal.toArray(),constant:this.constant}}fromJSON(e){return this.normal.fromArray(e.normal),this.constant=e.constant,this}},W0=0,Nn=class extends mi{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:W0++}),this.uuid=Si(),this.name="",this.type="Material",this.blending=Qr,this.side=On,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=_h,this.blendDst=yh,this.blendEquation=sr,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new Ve(0,0,0),this.blendAlpha=0,this.depthFunc=Ir,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=Ol,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=bc,this.stencilZFail=bc,this.stencilZPass=bc,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.allowOverride=!0,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(e){this._alphaTest>0!=e>0&&this.version++,this._alphaTest=e}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(e){if(e!==void 0)for(let t in e){let n=e[t];if(n===void 0){Je(`Material: parameter '${t}' has value of undefined.`);continue}let i=this[t];if(i===void 0){Je(`Material: '${t}' is not a property of THREE.${this.type}.`);continue}i&&i.isColor?i.set(n):i&&i.isVector2&&n&&n.isVector2||i&&i.isEuler&&n&&n.isEuler||i&&i.isVector3&&n&&n.isVector3?i.copy(n):this[t]=n}}toJSON(e){let t=e===void 0||typeof e=="string";t&&(e={textures:{},images:{}});let n={metadata:{version:4.7,type:"Material",generator:"Material.toJSON"}};n.uuid=this.uuid,n.type=this.type,n.blending=this.blending,n.side=this.side,n.shadowSide=this.shadowSide,n.vertexColors=this.vertexColors,n.opacity=this.opacity,n.transparent=this.transparent,n.blendSrc=this.blendSrc,n.blendDst=this.blendDst,n.blendEquation=this.blendEquation,n.blendSrcAlpha=this.blendSrcAlpha,n.blendDstAlpha=this.blendDstAlpha,n.blendEquationAlpha=this.blendEquationAlpha,n.blendColor=this.blendColor.getHex(),n.blendAlpha=this.blendAlpha,n.depthFunc=this.depthFunc,n.depthTest=this.depthTest,n.depthWrite=this.depthWrite,n.colorWrite=this.colorWrite,n.clipIntersection=this.clipIntersection,n.clipShadows=this.clipShadows,n.stencilWriteMask=this.stencilWriteMask,n.stencilFunc=this.stencilFunc,n.stencilRef=this.stencilRef,n.stencilFuncMask=this.stencilFuncMask,n.stencilFail=this.stencilFail,n.stencilZFail=this.stencilZFail,n.stencilZPass=this.stencilZPass,n.stencilWrite=this.stencilWrite,n.polygonOffset=this.polygonOffset,n.polygonOffsetFactor=this.polygonOffsetFactor,n.polygonOffsetUnits=this.polygonOffsetUnits,n.dithering=this.dithering,n.alphaTest=this.alphaTest,n.alphaHash=this.alphaHash,n.alphaToCoverage=this.alphaToCoverage,n.premultipliedAlpha=this.premultipliedAlpha,n.forceSinglePass=this.forceSinglePass,n.allowOverride=this.allowOverride,n.visible=this.visible,n.toneMapped=this.toneMapped,n.name=this.name,this.color&&this.color.isColor&&(n.color=this.color.getHex()),this.roughness!==void 0&&(n.roughness=this.roughness),this.metalness!==void 0&&(n.metalness=this.metalness),this.sheen!==void 0&&(n.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(n.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(n.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(n.emissive=this.emissive.getHex()),this.emissiveIntensity!==void 0&&(n.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(n.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(n.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(n.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(n.shininess=this.shininess),this.clearcoat!==void 0&&(n.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(n.clearcoatRoughness=this.clearcoatRoughness),this.diffuseRoughness!==void 0&&(n.diffuseRoughness=this.diffuseRoughness),this.diffuseRoughnessMap&&this.diffuseRoughnessMap.isTexture&&(n.diffuseRoughnessMap=this.diffuseRoughnessMap.toJSON(e).uuid),this.clearcoatMap&&this.clearcoatMap.isTexture&&(n.clearcoatMap=this.clearcoatMap.toJSON(e).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(n.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(e).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(n.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(e).uuid,n.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.sheenColorMap&&this.sheenColorMap.isTexture&&(n.sheenColorMap=this.sheenColorMap.toJSON(e).uuid),this.sheenRoughnessMap&&this.sheenRoughnessMap.isTexture&&(n.sheenRoughnessMap=this.sheenRoughnessMap.toJSON(e).uuid),this.dispersion!==void 0&&(n.dispersion=this.dispersion),this.retroreflectivity!==void 0&&(n.retroreflectivity=this.retroreflectivity),this.iridescence!==void 0&&(n.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(n.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessMinimum!==void 0&&(n.iridescenceThicknessMinimum=this.iridescenceThicknessMinimum),this.iridescenceThicknessMaximum!==void 0&&(n.iridescenceThicknessMaximum=this.iridescenceThicknessMaximum),this.iridescenceMap&&this.iridescenceMap.isTexture&&(n.iridescenceMap=this.iridescenceMap.toJSON(e).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(n.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(e).uuid),this.anisotropy!==void 0&&(n.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(n.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(n.anisotropyMap=this.anisotropyMap.toJSON(e).uuid),this.map&&this.map.isTexture&&(n.map=this.map.toJSON(e).uuid),this.matcap&&this.matcap.isTexture&&(n.matcap=this.matcap.toJSON(e).uuid),this.alphaMap&&this.alphaMap.isTexture&&(n.alphaMap=this.alphaMap.toJSON(e).uuid),this.lightMap&&this.lightMap.isTexture&&(n.lightMap=this.lightMap.toJSON(e).uuid,n.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(n.aoMap=this.aoMap.toJSON(e).uuid,n.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(n.bumpMap=this.bumpMap.toJSON(e).uuid,n.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(n.normalMap=this.normalMap.toJSON(e).uuid,n.normalMapType=this.normalMapType,n.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(n.displacementMap=this.displacementMap.toJSON(e).uuid,n.displacementScale=this.displacementScale,n.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(n.roughnessMap=this.roughnessMap.toJSON(e).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(n.metalnessMap=this.metalnessMap.toJSON(e).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(n.emissiveMap=this.emissiveMap.toJSON(e).uuid),this.specularMap&&this.specularMap.isTexture&&(n.specularMap=this.specularMap.toJSON(e).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(n.specularIntensityMap=this.specularIntensityMap.toJSON(e).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(n.specularColorMap=this.specularColorMap.toJSON(e).uuid),this.envMap&&this.envMap.isTexture&&(n.envMap=this.envMap.toJSON(e).uuid,this.combine!==void 0&&(n.combine=this.combine)),this.envMapRotation!==void 0&&(n.envMapRotation=this.envMapRotation.toArray()),this.envMapIntensity!==void 0&&(n.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(n.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(n.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(n.gradientMap=this.gradientMap.toJSON(e).uuid),this.transmission!==void 0&&(n.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(n.transmissionMap=this.transmissionMap.toJSON(e).uuid),this.thickness!==void 0&&(n.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(n.thicknessMap=this.thicknessMap.toJSON(e).uuid),this.attenuationDistance!==void 0&&(n.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(n.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(n.size=this.size),this.sizeAttenuation!==void 0&&(n.sizeAttenuation=this.sizeAttenuation),Array.isArray(this.clippingPlanes)&&this.clippingPlanes.length>0&&(n.clippingPlanes=this.clippingPlanes.map(r=>r.toJSON())),this.rotation!==void 0&&(n.rotation=this.rotation),this.depthPacking!==void 0&&(n.depthPacking=this.depthPacking),this.linewidth!==void 0&&(n.linewidth=this.linewidth),this.linecap!==void 0&&(n.linecap=this.linecap),this.linejoin!==void 0&&(n.linejoin=this.linejoin),this.dashSize!==void 0&&(n.dashSize=this.dashSize),this.gapSize!==void 0&&(n.gapSize=this.gapSize),this.scale!==void 0&&(n.scale=this.scale),this.wireframe!==void 0&&(n.wireframe=this.wireframe),this.wireframeLinewidth!==void 0&&(n.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!==void 0&&(n.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!==void 0&&(n.wireframeLinejoin=this.wireframeLinejoin),this.flatShading!==void 0&&(n.flatShading=this.flatShading),this.fog!==void 0&&(n.fog=this.fog),Object.keys(this.userData).length>0&&(n.userData=this.userData);function i(r){let a=[];for(let o in r){let c=r[o];delete c.metadata,a.push(c)}return a}if(t){let r=i(e.textures),a=i(e.images);r.length>0&&(n.textures=r),a.length>0&&(n.images=a)}return n}fromJSON(e,t){if(e.uuid!==void 0&&(this.uuid=e.uuid),e.name!==void 0&&(this.name=e.name),e.color!==void 0&&this.color!==void 0&&this.color.setHex(e.color),e.roughness!==void 0&&(this.roughness=e.roughness),e.metalness!==void 0&&(this.metalness=e.metalness),e.sheen!==void 0&&(this.sheen=e.sheen),e.sheenColor!==void 0&&(this.sheenColor=new Ve().setHex(e.sheenColor)),e.sheenRoughness!==void 0&&(this.sheenRoughness=e.sheenRoughness),e.emissive!==void 0&&this.emissive!==void 0&&this.emissive.setHex(e.emissive),e.specular!==void 0&&this.specular!==void 0&&this.specular.setHex(e.specular),e.specularIntensity!==void 0&&(this.specularIntensity=e.specularIntensity),e.specularColor!==void 0&&this.specularColor!==void 0&&this.specularColor.setHex(e.specularColor),e.shininess!==void 0&&(this.shininess=e.shininess),e.clearcoat!==void 0&&(this.clearcoat=e.clearcoat),e.clearcoatRoughness!==void 0&&(this.clearcoatRoughness=e.clearcoatRoughness),e.diffuseRoughness!==void 0&&(this.diffuseRoughness=e.diffuseRoughness),e.dispersion!==void 0&&(this.dispersion=e.dispersion),e.retroreflectivity!==void 0&&(this.retroreflectivity=e.retroreflectivity),e.iridescence!==void 0&&(this.iridescence=e.iridescence),e.iridescenceIOR!==void 0&&(this.iridescenceIOR=e.iridescenceIOR),e.iridescenceThicknessMinimum!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessMinimum),e.iridescenceThicknessMaximum!==void 0&&(this.iridescenceThicknessMaximum=e.iridescenceThicknessMaximum),e.iridescenceThicknessRange!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessRange[0],this.iridescenceThicknessMaximum=e.iridescenceThicknessRange[1]),e.transmission!==void 0&&(this.transmission=e.transmission),e.thickness!==void 0&&(this.thickness=e.thickness),e.attenuationDistance!==void 0&&(this.attenuationDistance=e.attenuationDistance),e.attenuationColor!==void 0&&this.attenuationColor!==void 0&&this.attenuationColor.setHex(e.attenuationColor),e.anisotropy!==void 0&&(this.anisotropy=e.anisotropy),e.anisotropyRotation!==void 0&&(this.anisotropyRotation=e.anisotropyRotation),e.fog!==void 0&&(this.fog=e.fog),e.flatShading!==void 0&&(this.flatShading=e.flatShading),e.blending!==void 0&&(this.blending=e.blending),e.combine!==void 0&&(this.combine=e.combine),e.side!==void 0&&(this.side=e.side),e.shadowSide!==void 0&&(this.shadowSide=e.shadowSide),e.opacity!==void 0&&(this.opacity=e.opacity),e.transparent!==void 0&&(this.transparent=e.transparent),e.alphaTest!==void 0&&(this.alphaTest=e.alphaTest),e.alphaHash!==void 0&&(this.alphaHash=e.alphaHash),e.depthFunc!==void 0&&(this.depthFunc=e.depthFunc),e.depthTest!==void 0&&(this.depthTest=e.depthTest),e.depthWrite!==void 0&&(this.depthWrite=e.depthWrite),e.colorWrite!==void 0&&(this.colorWrite=e.colorWrite),e.clippingPlanes!==void 0&&(this.clippingPlanes=e.clippingPlanes.map(n=>new Xn().fromJSON(n))),e.clipIntersection!==void 0&&(this.clipIntersection=e.clipIntersection),e.clipShadows!==void 0&&(this.clipShadows=e.clipShadows),e.depthPacking!==void 0&&(this.depthPacking=e.depthPacking),e.blendSrc!==void 0&&(this.blendSrc=e.blendSrc),e.blendDst!==void 0&&(this.blendDst=e.blendDst),e.blendEquation!==void 0&&(this.blendEquation=e.blendEquation),e.blendSrcAlpha!==void 0&&(this.blendSrcAlpha=e.blendSrcAlpha),e.blendDstAlpha!==void 0&&(this.blendDstAlpha=e.blendDstAlpha),e.blendEquationAlpha!==void 0&&(this.blendEquationAlpha=e.blendEquationAlpha),e.blendColor!==void 0&&this.blendColor!==void 0&&this.blendColor.setHex(e.blendColor),e.blendAlpha!==void 0&&(this.blendAlpha=e.blendAlpha),e.stencilWriteMask!==void 0&&(this.stencilWriteMask=e.stencilWriteMask),e.stencilFunc!==void 0&&(this.stencilFunc=e.stencilFunc),e.stencilRef!==void 0&&(this.stencilRef=e.stencilRef),e.stencilFuncMask!==void 0&&(this.stencilFuncMask=e.stencilFuncMask),e.stencilFail!==void 0&&(this.stencilFail=e.stencilFail),e.stencilZFail!==void 0&&(this.stencilZFail=e.stencilZFail),e.stencilZPass!==void 0&&(this.stencilZPass=e.stencilZPass),e.stencilWrite!==void 0&&(this.stencilWrite=e.stencilWrite),e.wireframe!==void 0&&(this.wireframe=e.wireframe),e.wireframeLinewidth!==void 0&&(this.wireframeLinewidth=e.wireframeLinewidth),e.wireframeLinecap!==void 0&&(this.wireframeLinecap=e.wireframeLinecap),e.wireframeLinejoin!==void 0&&(this.wireframeLinejoin=e.wireframeLinejoin),e.rotation!==void 0&&(this.rotation=e.rotation),e.linewidth!==void 0&&(this.linewidth=e.linewidth),e.linecap!==void 0&&(this.linecap=e.linecap),e.linejoin!==void 0&&(this.linejoin=e.linejoin),e.dashSize!==void 0&&(this.dashSize=e.dashSize),e.gapSize!==void 0&&(this.gapSize=e.gapSize),e.scale!==void 0&&(this.scale=e.scale),e.polygonOffset!==void 0&&(this.polygonOffset=e.polygonOffset),e.polygonOffsetFactor!==void 0&&(this.polygonOffsetFactor=e.polygonOffsetFactor),e.polygonOffsetUnits!==void 0&&(this.polygonOffsetUnits=e.polygonOffsetUnits),e.dithering!==void 0&&(this.dithering=e.dithering),e.alphaToCoverage!==void 0&&(this.alphaToCoverage=e.alphaToCoverage),e.premultipliedAlpha!==void 0&&(this.premultipliedAlpha=e.premultipliedAlpha),e.forceSinglePass!==void 0&&(this.forceSinglePass=e.forceSinglePass),e.allowOverride!==void 0&&(this.allowOverride=e.allowOverride),e.visible!==void 0&&(this.visible=e.visible),e.toneMapped!==void 0&&(this.toneMapped=e.toneMapped),e.userData!==void 0&&(this.userData=e.userData),e.vertexColors!==void 0&&(typeof e.vertexColors=="number"?this.vertexColors=e.vertexColors>0:this.vertexColors=e.vertexColors),e.size!==void 0&&(this.size=e.size),e.sizeAttenuation!==void 0&&(this.sizeAttenuation=e.sizeAttenuation),e.map!==void 0&&(this.map=t[e.map]||null),e.matcap!==void 0&&(this.matcap=t[e.matcap]||null),e.alphaMap!==void 0&&(this.alphaMap=t[e.alphaMap]||null),e.bumpMap!==void 0&&(this.bumpMap=t[e.bumpMap]||null),e.bumpScale!==void 0&&(this.bumpScale=e.bumpScale),e.normalMap!==void 0&&(this.normalMap=t[e.normalMap]||null),e.normalMapType!==void 0&&(this.normalMapType=e.normalMapType),e.normalScale!==void 0){let n=e.normalScale;Array.isArray(n)===!1&&(n=[n,n]),this.normalScale=new _e().fromArray(n)}return e.displacementMap!==void 0&&(this.displacementMap=t[e.displacementMap]||null),e.displacementScale!==void 0&&(this.displacementScale=e.displacementScale),e.displacementBias!==void 0&&(this.displacementBias=e.displacementBias),e.roughnessMap!==void 0&&(this.roughnessMap=t[e.roughnessMap]||null),e.metalnessMap!==void 0&&(this.metalnessMap=t[e.metalnessMap]||null),e.emissiveMap!==void 0&&(this.emissiveMap=t[e.emissiveMap]||null),e.emissiveIntensity!==void 0&&(this.emissiveIntensity=e.emissiveIntensity),e.specularMap!==void 0&&(this.specularMap=t[e.specularMap]||null),e.specularIntensityMap!==void 0&&(this.specularIntensityMap=t[e.specularIntensityMap]||null),e.specularColorMap!==void 0&&(this.specularColorMap=t[e.specularColorMap]||null),e.envMap!==void 0&&(this.envMap=t[e.envMap]||null),e.envMapRotation!==void 0&&this.envMapRotation.fromArray(e.envMapRotation),e.envMapIntensity!==void 0&&(this.envMapIntensity=e.envMapIntensity),e.reflectivity!==void 0&&(this.reflectivity=e.reflectivity),e.refractionRatio!==void 0&&(this.refractionRatio=e.refractionRatio),e.lightMap!==void 0&&(this.lightMap=t[e.lightMap]||null),e.lightMapIntensity!==void 0&&(this.lightMapIntensity=e.lightMapIntensity),e.aoMap!==void 0&&(this.aoMap=t[e.aoMap]||null),e.aoMapIntensity!==void 0&&(this.aoMapIntensity=e.aoMapIntensity),e.gradientMap!==void 0&&(this.gradientMap=t[e.gradientMap]||null),e.clearcoatMap!==void 0&&(this.clearcoatMap=t[e.clearcoatMap]||null),e.clearcoatRoughnessMap!==void 0&&(this.clearcoatRoughnessMap=t[e.clearcoatRoughnessMap]||null),e.clearcoatNormalMap!==void 0&&(this.clearcoatNormalMap=t[e.clearcoatNormalMap]||null),e.clearcoatNormalScale!==void 0&&(this.clearcoatNormalScale=new _e().fromArray(e.clearcoatNormalScale)),e.diffuseRoughnessMap!==void 0&&(this.diffuseRoughnessMap=t[e.diffuseRoughnessMap]||null),e.iridescenceMap!==void 0&&(this.iridescenceMap=t[e.iridescenceMap]||null),e.iridescenceThicknessMap!==void 0&&(this.iridescenceThicknessMap=t[e.iridescenceThicknessMap]||null),e.transmissionMap!==void 0&&(this.transmissionMap=t[e.transmissionMap]||null),e.thicknessMap!==void 0&&(this.thicknessMap=t[e.thicknessMap]||null),e.anisotropyMap!==void 0&&(this.anisotropyMap=t[e.anisotropyMap]||null),e.sheenColorMap!==void 0&&(this.sheenColorMap=t[e.sheenColorMap]||null),e.sheenRoughnessMap!==void 0&&(this.sheenRoughnessMap=t[e.sheenRoughnessMap]||null),this}clone(){return new this.constructor().copy(this)}copy(e){this.name=e.name,this.blending=e.blending,this.side=e.side,this.vertexColors=e.vertexColors,this.opacity=e.opacity,this.transparent=e.transparent,this.blendSrc=e.blendSrc,this.blendDst=e.blendDst,this.blendEquation=e.blendEquation,this.blendSrcAlpha=e.blendSrcAlpha,this.blendDstAlpha=e.blendDstAlpha,this.blendEquationAlpha=e.blendEquationAlpha,this.blendColor.copy(e.blendColor),this.blendAlpha=e.blendAlpha,this.depthFunc=e.depthFunc,this.depthTest=e.depthTest,this.depthWrite=e.depthWrite,this.stencilWriteMask=e.stencilWriteMask,this.stencilFunc=e.stencilFunc,this.stencilRef=e.stencilRef,this.stencilFuncMask=e.stencilFuncMask,this.stencilFail=e.stencilFail,this.stencilZFail=e.stencilZFail,this.stencilZPass=e.stencilZPass,this.stencilWrite=e.stencilWrite;let t=e.clippingPlanes,n=null;if(t!==null){let i=t.length;n=new Array(i);for(let r=0;r!==i;++r)n[r]=t[r].clone()}return this.clippingPlanes=n,this.clipIntersection=e.clipIntersection,this.clipShadows=e.clipShadows,this.shadowSide=e.shadowSide,this.colorWrite=e.colorWrite,this.precision=e.precision,this.polygonOffset=e.polygonOffset,this.polygonOffsetFactor=e.polygonOffsetFactor,this.polygonOffsetUnits=e.polygonOffsetUnits,this.dithering=e.dithering,this.alphaTest=e.alphaTest,this.alphaHash=e.alphaHash,this.alphaToCoverage=e.alphaToCoverage,this.premultipliedAlpha=e.premultipliedAlpha,this.forceSinglePass=e.forceSinglePass,this.allowOverride=e.allowOverride,this.visible=e.visible,this.toneMapped=e.toneMapped,this.userData=JSON.parse(JSON.stringify(e.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(e){e===!0&&this.version++}};var Xi=new q,Xu=new q,Jo=new q,$o=new q,Es=class{constructor(e=new q,t=new q(0,0,-1)){this.origin=e,this.direction=t}set(e,t){return this.origin.copy(e),this.direction.copy(t),this}copy(e){return this.origin.copy(e.origin),this.direction.copy(e.direction),this}at(e,t){return t.copy(this.origin).addScaledVector(this.direction,e)}lookAt(e){return this.direction.copy(e).sub(this.origin).normalize(),this}recast(e){return this.origin.copy(this.at(e,Xi)),this}closestPointToPoint(e,t){t.subVectors(e,this.origin);let n=t.dot(this.direction);return n<0?t.copy(this.origin):t.copy(this.origin).addScaledVector(this.direction,n)}distanceToPoint(e){return Math.sqrt(this.distanceSqToPoint(e))}distanceSqToPoint(e){let t=Xi.subVectors(e,this.origin).dot(this.direction);return t<0?this.origin.distanceToSquared(e):(Xi.copy(this.origin).addScaledVector(this.direction,t),Xi.distanceToSquared(e))}distanceSqToSegment(e,t,n,i){Xu.copy(e).add(t).multiplyScalar(.5),Jo.copy(t).sub(e).normalize(),$o.copy(this.origin).sub(Xu);let r=e.distanceTo(t)*.5,a=-this.direction.dot(Jo),o=$o.dot(this.direction),c=-$o.dot(Jo),l=$o.lengthSq(),u=Math.abs(1-a*a),h,d,f,p;if(u>0)if(h=a*c-o,d=a*o-c,p=r*u,h>=0)if(d>=-p)if(d<=p){let v=1/u;h*=v,d*=v,f=h*(h+a*d+2*o)+d*(a*h+d+2*c)+l}else d=r,h=Math.max(0,-(a*d+o)),f=-h*h+d*(d+2*c)+l;else d=-r,h=Math.max(0,-(a*d+o)),f=-h*h+d*(d+2*c)+l;else d<=-p?(h=Math.max(0,-(-a*r+o)),d=h>0?-r:Math.min(Math.max(-r,-c),r),f=-h*h+d*(d+2*c)+l):d<=p?(h=0,d=Math.min(Math.max(-r,-c),r),f=d*(d+2*c)+l):(h=Math.max(0,-(a*r+o)),d=h>0?r:Math.min(Math.max(-r,-c),r),f=-h*h+d*(d+2*c)+l);else d=a>0?-r:r,h=Math.max(0,-(a*d+o)),f=-h*h+d*(d+2*c)+l;return n&&n.copy(this.origin).addScaledVector(this.direction,h),i&&i.copy(Xu).addScaledVector(Jo,d),f}intersectSphere(e,t){if(e.radius<0)return null;Xi.subVectors(e.center,this.origin);let n=Xi.dot(this.direction),i=Xi.dot(Xi)-n*n,r=e.radius*e.radius;if(i>r)return null;let a=Math.sqrt(r-i),o=n-a,c=n+a;return c<0?null:o<0?this.at(c,t):this.at(o,t)}intersectsSphere(e){return e.radius<0?!1:this.distanceSqToPoint(e.center)<=e.radius*e.radius}distanceToPlane(e){let t=e.normal.dot(this.direction);if(t===0)return e.distanceToPoint(this.origin)===0?0:null;let n=-(this.origin.dot(e.normal)+e.constant)/t;return n>=0?n:null}intersectPlane(e,t){let n=this.distanceToPlane(e);return n===null?null:this.at(n,t)}intersectsPlane(e){let t=e.distanceToPoint(this.origin);return t===0||e.normal.dot(this.direction)*t<0}intersectBox(e,t){let n,i,r,a,o,c,l=1/this.direction.x,u=1/this.direction.y,h=1/this.direction.z,d=this.origin;return l>=0?(n=(e.min.x-d.x)*l,i=(e.max.x-d.x)*l):(n=(e.max.x-d.x)*l,i=(e.min.x-d.x)*l),u>=0?(r=(e.min.y-d.y)*u,a=(e.max.y-d.y)*u):(r=(e.max.y-d.y)*u,a=(e.min.y-d.y)*u),n>a||r>i||((r>n||isNaN(n))&&(n=r),(a<i||isNaN(i))&&(i=a),h>=0?(o=(e.min.z-d.z)*h,c=(e.max.z-d.z)*h):(o=(e.max.z-d.z)*h,c=(e.min.z-d.z)*h),n>c||o>i)||((o>n||n!==n)&&(n=o),(c<i||i!==i)&&(i=c),i<0)?null:this.at(n>=0?n:i,t)}intersectsBox(e){return this.intersectBox(e,Xi)!==null}intersectTriangle(e,t,n,i,r){let a=this.origin,o=this.direction,c=o.x,l=o.y,u=o.z,h=e.x-a.x,d=e.y-a.y,f=e.z-a.z,p=t.x-a.x,v=t.y-a.y,g=t.z-a.z,m=n.x-a.x,_=n.y-a.y,w=n.z-a.z,M=Math.abs(c),C=Math.abs(l),S=Math.abs(u),x,y,E,b,A,D,B,I,z,V,O,Y;if(M>=C&&M>=S?(E=c,D=h,z=p,Y=m,c>=0?(x=l,y=u,b=d,A=f,B=v,I=g,V=_,O=w):(x=u,y=l,b=f,A=d,B=g,I=v,V=w,O=_)):C>=S?(E=l,D=d,z=v,Y=_,l>=0?(x=u,y=c,b=f,A=h,B=g,I=p,V=w,O=m):(x=c,y=u,b=h,A=f,B=p,I=g,V=m,O=w)):(E=u,D=f,z=g,Y=w,u>=0?(x=c,y=l,b=h,A=d,B=p,I=v,V=m,O=_):(x=l,y=c,b=d,A=h,B=v,I=p,V=_,O=m)),E===0)return null;let K=x/E,Z=y/E,Q=1/E,fe=b-K*D,Te=A-Z*D,ne=B-K*z,me=I-Z*z,Ee=V-K*Y,ze=O-Z*Y,ye=Ee*me-ze*ne,Ie=fe*ze-Te*Ee,yt=ne*Te-me*fe;if(i){if(ye<0||Ie<0||yt<0)return null}else if((ye<0||Ie<0||yt<0)&&(ye>0||Ie>0||yt>0))return null;let Ge=ye+Ie+yt;if(Ge===0)return null;let it=Q*(ye*D+Ie*z+yt*Y);return(Ge>0?it<0:it>0)?null:this.at(it/Ge,r)}applyMatrix4(e){return this.origin.applyMatrix4(e),this.direction.transformDirection(e),this}equals(e){return e.origin.equals(this.origin)&&e.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},kn=class extends Nn{constructor(e){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new Ve(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new Ji,this.combine=Mh,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.specularMap=e.specularMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.combine=e.combine,this.reflectivity=e.reflectivity,this.refractionRatio=e.refractionRatio,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.fog=e.fog,this}},jf=new $e,Hs=new Es,Zo=new Fn,Yf=new q,Qo=new q,ec=new q,tc=new q,Ku=new q,nc=new q,Jf=new q,ic=new q,bt=class extends Ot{constructor(e=new Ft,t=new kn){super(),this.isMesh=!0,this.type="Mesh",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.count=1,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let i=t[n[0]];if(i!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,a=i.length;r<a;r++){let o=i[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}getVertexPosition(e,t){let n=this.geometry,i=n.attributes.position,r=n.morphAttributes.position,a=n.morphTargetsRelative;t.fromBufferAttribute(i,e);let o=this.morphTargetInfluences;if(r&&o){nc.set(0,0,0);for(let c=0,l=r.length;c<l;c++){let u=o[c],h=r[c];u!==0&&(Ku.fromBufferAttribute(h,e),a?nc.addScaledVector(Ku,u):nc.addScaledVector(Ku.sub(t),u))}t.add(nc)}return t}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let n=this.geometry,i=this.material,r=this.matrixWorld;i!==void 0&&(n.boundingSphere===null&&n.computeBoundingSphere(),Zo.copy(n.boundingSphere),Zo.applyMatrix4(r),Hs.copy(e.ray).recast(e.near),!(Zo.containsPoint(Hs.origin)===!1&&(Hs.intersectSphere(Zo,Yf)===null||Hs.origin.distanceToSquared(Yf)>(e.far-e.near)**2))&&(jf.copy(r).invert(),Hs.copy(e.ray).applyMatrix4(jf),!(n.boundingBox!==null&&Hs.intersectsBox(n.boundingBox)===!1)&&this._computeIntersections(e,t,Hs)))}_computeIntersections(e,t,n){let i,r=this.geometry,a=this.material,o=r.index,c=r.attributes.position,l=r.attributes.uv,u=r.attributes.uv1,h=r.attributes.normal,d=r.groups,f=r.drawRange;if(o!==null)if(Array.isArray(a))for(let p=0,v=d.length;p<v;p++){let g=d[p],m=a[g.materialIndex],_=Math.max(g.start,f.start),w=Math.min(o.count,Math.min(g.start+g.count,f.start+f.count));for(let M=_,C=w;M<C;M+=3){let S=o.getX(M),x=o.getX(M+1),y=o.getX(M+2);i=sc(this,m,e,n,l,u,h,S,x,y),i&&(i.faceIndex=Math.floor(M/3),i.face.materialIndex=g.materialIndex,t.push(i))}}else{let p=Math.max(0,f.start),v=Math.min(o.count,f.start+f.count);for(let g=p,m=v;g<m;g+=3){let _=o.getX(g),w=o.getX(g+1),M=o.getX(g+2);i=sc(this,a,e,n,l,u,h,_,w,M),i&&(i.faceIndex=Math.floor(g/3),t.push(i))}}else if(c!==void 0)if(Array.isArray(a))for(let p=0,v=d.length;p<v;p++){let g=d[p],m=a[g.materialIndex],_=Math.max(g.start,f.start),w=Math.min(c.count,Math.min(g.start+g.count,f.start+f.count));for(let M=_,C=w;M<C;M+=3){let S=M,x=M+1,y=M+2;i=sc(this,m,e,n,l,u,h,S,x,y),i&&(i.faceIndex=Math.floor(M/3),i.face.materialIndex=g.materialIndex,t.push(i))}}else{let p=Math.max(0,f.start),v=Math.min(c.count,f.start+f.count);for(let g=p,m=v;g<m;g+=3){let _=g,w=g+1,M=g+2;i=sc(this,a,e,n,l,u,h,_,w,M),i&&(i.faceIndex=Math.floor(g/3),t.push(i))}}}};function q0(s,e,t,n,i,r,a,o){let c;if(e.side===Qt?c=n.intersectTriangle(a,r,i,!0,o):c=n.intersectTriangle(i,r,a,e.side===On,o),c===null)return null;ic.copy(o),ic.applyMatrix4(s.matrixWorld);let l=t.ray.origin.distanceTo(ic);return l<t.near||l>t.far?null:{distance:l,point:ic.clone(),object:s}}function sc(s,e,t,n,i,r,a,o,c,l){s.getVertexPosition(o,Qo),s.getVertexPosition(c,ec),s.getVertexPosition(l,tc);let u=q0(s,e,t,n,Qo,ec,tc,Jf);if(u){let h=new q;Ss.getBarycoord(Jf,Qo,ec,tc,h),i&&(u.uv=Ss.getInterpolatedAttribute(i,o,c,l,h,new _e)),r&&(u.uv1=Ss.getInterpolatedAttribute(r,o,c,l,h,new _e)),a&&(u.normal=Ss.getInterpolatedAttribute(a,o,c,l,h,new q),u.normal.dot(n.direction)>0&&u.normal.multiplyScalar(-1));let d={a:o,b:c,c:l,normal:new q,materialIndex:0};Ss.getNormal(Qo,ec,tc,d.normal),u.face=d,u.barycoord=h}return u}var Ta=new tt,$f=new tt,Zf=new tt,X0=new tt,Qf=new $e,rc=new q,ju=new Fn,ep=new $e,Yu=new Es,za=class extends bt{constructor(e,t){super(e,t),this.isSkinnedMesh=!0,this.type="SkinnedMesh",this.bindMode=nh,this.bindMatrix=new $e,this.bindMatrixInverse=new $e,this.boundingBox=null,this.boundingSphere=null}computeBoundingBox(){let e=this.geometry;this.boundingBox===null&&(this.boundingBox=new Pn),this.boundingBox.makeEmpty();let t=e.getAttribute("position");for(let n=0;n<t.count;n++)this.getVertexPosition(n,rc),this.boundingBox.expandByPoint(rc)}computeBoundingSphere(){let e=this.geometry;this.boundingSphere===null&&(this.boundingSphere=new Fn),this.boundingSphere.makeEmpty();let t=e.getAttribute("position");for(let n=0;n<t.count;n++)this.getVertexPosition(n,rc),this.boundingSphere.expandByPoint(rc)}copy(e,t){return super.copy(e,t),this.bindMode=e.bindMode,this.bindMatrix.copy(e.bindMatrix),this.bindMatrixInverse.copy(e.bindMatrixInverse),this.skeleton=e.skeleton,this.boundingBox=e.boundingBox!==null?e.boundingBox.clone():null,this.boundingSphere=e.boundingSphere!==null?e.boundingSphere.clone():null,this}raycast(e,t){let n=this.material,i=this.matrixWorld;n!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),ju.copy(this.boundingSphere),ju.applyMatrix4(i),e.ray.intersectsSphere(ju)!==!1&&(ep.copy(i).invert(),Yu.copy(e.ray).applyMatrix4(ep),!(this.boundingBox!==null&&Yu.intersectsBox(this.boundingBox)===!1)&&this._computeIntersections(e,t,Yu)))}getVertexPosition(e,t){return super.getVertexPosition(e,t),this.applyBoneTransform(e,t),t}bind(e,t){this.skeleton=e,t===void 0&&(this.updateMatrixWorld(!0),this.skeleton.calculateInverses(),t=this.matrixWorld),this.bindMatrix.copy(t),this.bindMatrixInverse.copy(t).invert()}pose(){this.skeleton.pose()}normalizeSkinWeights(){let e=new tt,t=this.geometry.attributes.skinWeight;for(let n=0,i=t.count;n<i;n++){e.fromBufferAttribute(t,n);let r=1/e.manhattanLength();r!==1/0?e.multiplyScalar(r):e.set(1,0,0,0),t.setXYZW(n,e.x,e.y,e.z,e.w)}}updateMatrixWorld(e){super.updateMatrixWorld(e),this.bindMode===nh?this.bindMatrixInverse.copy(this.matrixWorld).invert():this.bindMode===$p?this.bindMatrixInverse.copy(this.bindMatrix).invert():Je("SkinnedMesh: Unrecognized bindMode: "+this.bindMode)}applyBoneTransform(e,t){let n=this.skeleton,i=this.geometry;$f.fromBufferAttribute(i.attributes.skinIndex,e),Zf.fromBufferAttribute(i.attributes.skinWeight,e),t.isVector4?(Ta.copy(t),t.set(0,0,0,0)):(Ta.set(t.x,t.y,t.z,1),t.set(0,0,0)),Ta.applyMatrix4(this.bindMatrix);for(let r=0;r<4;r++){let a=Zf.getComponent(r);if(a!==0){let o=$f.getComponent(r);Qf.multiplyMatrices(n.bones[o].matrixWorld,n.boneInverses[o]),t.addScaledVector(X0.copy(Ta).applyMatrix4(Qf),a)}}return t.isVector4&&(t.w=Ta.w),t.applyMatrix4(this.bindMatrixInverse)}},Gr=class extends Ot{constructor(){super(),this.isBone=!0,this.type="Bone"}},gi=class extends hn{constructor(e=null,t=1,n=1,i,r,a,o,c,l=It,u=It,h,d){super(null,a,o,c,l,u,i,r,h,d),this.isDataTexture=!0,this.image={data:e,width:t,height:n},this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}},tp=new $e,K0=new $e,Ga=class s{constructor(e=[],t=[]){this.uuid=Si(),this.bones=e.slice(0),this.boneInverses=t,this.boneMatrices=null,this.previousBoneMatrices=null,this.boneTexture=null,this.previousBoneTexture=null,this.init()}init(){let e=this.bones,t=this.boneInverses;if(this.boneMatrices=new Float32Array(e.length*16),t.length===0)this.calculateInverses();else if(e.length!==t.length){Je("Skeleton: Number of inverse bone matrices does not match amount of bones."),this.boneInverses=[];for(let n=0,i=this.bones.length;n<i;n++)this.boneInverses.push(new $e)}}calculateInverses(){this.boneInverses.length=0;for(let e=0,t=this.bones.length;e<t;e++){let n=new $e;this.bones[e]&&n.copy(this.bones[e].matrixWorld).invert(),this.boneInverses.push(n)}}pose(){for(let e=0,t=this.bones.length;e<t;e++){let n=this.bones[e];n&&n.matrixWorld.copy(this.boneInverses[e]).invert()}for(let e=0,t=this.bones.length;e<t;e++){let n=this.bones[e];n&&(n.parent&&n.parent.isBone?(n.matrix.copy(n.parent.matrixWorld).invert(),n.matrix.multiply(n.matrixWorld)):n.matrix.copy(n.matrixWorld),n.matrix.decompose(n.position,n.quaternion,n.scale))}}update(){let e=this.bones,t=this.boneInverses,n=this.boneMatrices,i=this.boneTexture;for(let r=0,a=e.length;r<a;r++){let o=e[r]?e[r].matrixWorld:K0;tp.multiplyMatrices(o,t[r]),tp.toArray(n,r*16)}i!==null&&(i.needsUpdate=!0)}clone(){return new s(this.bones,this.boneInverses)}computeBoneTexture(){let e=Math.sqrt(this.bones.length*4);e=Math.ceil(e/4)*4,e=Math.max(e,4);let t=new Float32Array(e*e*4);t.set(this.boneMatrices);let n=new gi(t,e,e,bn,jn);return n.needsUpdate=!0,this.boneMatrices=t,this.boneTexture=n,this}getBoneByName(e){for(let t=0,n=this.bones.length;t<n;t++){let i=this.bones[t];if(i.name===e)return i}}dispose(){this.boneTexture!==null&&(this.boneTexture.dispose(),this.boneTexture=null),this.previousBoneTexture!==null&&(this.previousBoneTexture.dispose(),this.previousBoneTexture=null)}fromJSON(e,t){this.uuid=e.uuid;for(let n=0,i=e.bones.length;n<i;n++){let r=e.bones[n],a=t[r];a===void 0&&(Je("Skeleton: No bone found with UUID:",r),a=new Gr),this.bones.push(a),this.boneInverses.push(new $e().fromArray(e.boneInverses[n]))}return this.init(),this}toJSON(){let e={metadata:{version:4.7,type:"Skeleton",generator:"Skeleton.toJSON"},bones:[],boneInverses:[]};e.uuid=this.uuid;let t=this.bones,n=this.boneInverses;for(let i=0,r=t.length;i<r;i++){let a=t[i];e.bones.push(a.uuid);let o=n[i];e.boneInverses.push(o.toArray())}return e}},bi=class extends At{constructor(e,t,n,i=1){super(e,t,n),this.isInstancedBufferAttribute=!0,this.meshPerAttribute=i}copy(e){return super.copy(e),this.meshPerAttribute=e.meshPerAttribute,this}toJSON(){let e=super.toJSON();return e.meshPerAttribute=this.meshPerAttribute,e.isInstancedBufferAttribute=!0,e}},Ar=new $e,np=new $e,ac=[],ip=new Pn,j0=new $e,Aa=new bt,Ra=new Fn,Zi=class extends bt{constructor(e,t,n){super(e,t),this.isInstancedMesh=!0,this.instanceMatrix=new bi(new Float32Array(n*16),16),this.instanceColor=null,this.morphTexture=null,this.count=n,this.boundingBox=null,this.boundingSphere=null;for(let i=0;i<n;i++)this.setMatrixAt(i,j0)}computeBoundingBox(){let e=this.geometry,t=this.count;this.boundingBox===null&&(this.boundingBox=new Pn),e.boundingBox===null&&e.computeBoundingBox(),this.boundingBox.makeEmpty();for(let n=0;n<t;n++)this.getMatrixAt(n,Ar),ip.copy(e.boundingBox).applyMatrix4(Ar),this.boundingBox.union(ip)}computeBoundingSphere(){let e=this.geometry,t=this.count;this.boundingSphere===null&&(this.boundingSphere=new Fn),e.boundingSphere===null&&e.computeBoundingSphere(),this.boundingSphere.makeEmpty();for(let n=0;n<t;n++)this.getMatrixAt(n,Ar),Ra.copy(e.boundingSphere).applyMatrix4(Ar),this.boundingSphere.union(Ra)}copy(e,t){return super.copy(e,t),this.instanceMatrix.copy(e.instanceMatrix),this.morphTexture=e.morphTexture!==null?e.morphTexture.clone():null,this.instanceColor=e.instanceColor!==null?e.instanceColor.clone():null,this.count=e.count,this.boundingBox=e.boundingBox!==null?e.boundingBox.clone():null,this.boundingSphere=e.boundingSphere!==null?e.boundingSphere.clone():null,this}getColorAt(e,t){return this.instanceColor===null?t.setRGB(1,1,1):t.fromArray(this.instanceColor.array,e*3)}getMatrixAt(e,t){return t.fromArray(this.instanceMatrix.array,e*16)}getMorphAt(e,t){let n=t.morphTargetInfluences,i=this.morphTexture.source.data.data,r=n.length+1,a=e*r+1;for(let o=0;o<n.length;o++)n[o]=i[a+o]}raycast(e,t){let n=this.matrixWorld,i=this.count;if(Aa.geometry=this.geometry,Aa.material=this.material,Aa.material!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),Ra.copy(this.boundingSphere),Ra.applyMatrix4(n),e.ray.intersectsSphere(Ra)!==!1))for(let r=0;r<i;r++){this.getMatrixAt(r,Ar),np.multiplyMatrices(n,Ar),Aa.matrixWorld=np,Aa.raycast(e,ac);for(let a=0,o=ac.length;a<o;a++){let c=ac[a];c.instanceId=r,c.object=this,t.push(c)}ac.length=0}}setColorAt(e,t){return this.instanceColor===null&&(this.instanceColor=new bi(new Float32Array(this.instanceMatrix.count*3).fill(1),3)),t.toArray(this.instanceColor.array,e*3),this}setMatrixAt(e,t){return t.toArray(this.instanceMatrix.array,e*16),this}setMorphAt(e,t){let n=t.morphTargetInfluences,i=n.length+1;this.morphTexture===null&&(this.morphTexture=new gi(new Float32Array(i*this.count),i,this.count,Qc,jn));let r=this.morphTexture.source.data.data,a=0;for(let l=0;l<n.length;l++)a+=n[l];let o=this.geometry.morphTargetsRelative?1:1-a,c=i*e;return r[c]=o,r.set(n,c+1),this}updateMorphTargets(){}dispose(){super.dispose(),this.instanceMatrix.dispose(),this.instanceColor!==null&&this.instanceColor.dispose(),this.morphTexture!==null&&(this.morphTexture.dispose(),this.morphTexture=null)}},Vs=new Fn,Y0=new _e(.5,.5),oc=new q,Pi=class{constructor(e=new Xn,t=new Xn,n=new Xn,i=new Xn,r=new Xn,a=new Xn){this.planes=[e,t,n,i,r,a]}set(e,t,n,i,r,a){let o=this.planes;return o[0].copy(e),o[1].copy(t),o[2].copy(n),o[3].copy(i),o[4].copy(r),o[5].copy(a),this}copy(e){let t=this.planes;for(let n=0;n<6;n++)t[n].copy(e.planes[n]);return this}setFromProjectionMatrix(e,t=Zn,n=!1){let i=this.planes,r=e.elements,a=r[0],o=r[1],c=r[2],l=r[3],u=r[4],h=r[5],d=r[6],f=r[7],p=r[8],v=r[9],g=r[10],m=r[11],_=r[12],w=r[13],M=r[14],C=r[15];if(i[0].setComponents(l-a,f-u,m-p,C-_).normalize(),i[1].setComponents(l+a,f+u,m+p,C+_).normalize(),i[2].setComponents(l+o,f+h,m+v,C+w).normalize(),i[3].setComponents(l-o,f-h,m-v,C-w).normalize(),n)i[4].setComponents(c,d,g,M).normalize(),i[5].setComponents(l-c,f-d,m-g,C-M).normalize();else if(i[4].setComponents(l-c,f-d,m-g,C-M).normalize(),t===Zn)i[5].setComponents(l+c,f+d,m+g,C+M).normalize();else if(t===ws)i[5].setComponents(c,d,g,M).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+t);return this}intersectsObject(e){if(e.boundingSphere!==void 0)e.boundingSphere===null&&e.computeBoundingSphere(),Vs.copy(e.boundingSphere).applyMatrix4(e.matrixWorld);else{let t=e.geometry;t.boundingSphere===null&&t.computeBoundingSphere(),Vs.copy(t.boundingSphere).applyMatrix4(e.matrixWorld)}return this.intersectsSphere(Vs)}intersectsSprite(e){Vs.center.set(0,0,0);let t=Y0.distanceTo(e.center);return Vs.radius=.7071067811865476+t,Vs.applyMatrix4(e.matrixWorld),this.intersectsSphere(Vs)}intersectsSphere(e){let t=this.planes,n=e.center,i=-e.radius;for(let r=0;r<6;r++)if(t[r].distanceToPoint(n)<i)return!1;return!0}intersectsBox(e){let t=this.planes;for(let n=0;n<6;n++){let i=t[n];if(oc.x=i.normal.x>0?e.max.x:e.min.x,oc.y=i.normal.y>0?e.max.y:e.min.y,oc.z=i.normal.z>0?e.max.z:e.min.z,i.distanceToPoint(oc)<0)return!1}return!0}containsPoint(e){let t=this.planes;for(let n=0;n<6;n++)if(t[n].distanceToPoint(e)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}},sp=new $e,Ac=class s{constructor(){this.coordinateSystem=Zn,this._frustums=[],this._count=0}setFromArrayCamera(e){let t=e.cameras,n=this._frustums;for(let i=0;i<t.length;i++){let r=t[i];sp.multiplyMatrices(r.projectionMatrix,r.matrixWorldInverse),n[i]===void 0&&(n[i]=new Pi),n[i].setFromProjectionMatrix(sp,r.coordinateSystem,r.reversedDepth)}return this._count=t.length,this}getFrustum(e){return this._frustums[e]}intersectsObject(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsObject(e))return!0;return!1}intersectsSprite(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsSprite(e))return!0;return!1}intersectsSphere(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsSphere(e))return!0;return!1}intersectsBox(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsBox(e))return!0;return!1}containsPoint(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].containsPoint(e))return!0;return!1}copy(e){this.coordinateSystem=e.coordinateSystem;let t=this._frustums,n=e._frustums;for(let i=0;i<e._count;i++)t[i]===void 0&&(t[i]=new Pi),t[i].copy(n[i]);return this._count=e._count,this}clone(){return new s().copy(this)}};var Hr=class extends Nn{constructor(e){super(),this.isLineBasicMaterial=!0,this.type="LineBasicMaterial",this.color=new Ve(16777215),this.map=null,this.linewidth=1,this.linecap="round",this.linejoin="round",this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.linewidth=e.linewidth,this.linecap=e.linecap,this.linejoin=e.linejoin,this.fog=e.fog,this}},Rc=new q,Cc=new q,rp=new $e,Ca=new Es,cc=new Fn,Ju=new q,ap=new q,Qs=class extends Ot{constructor(e=new Ft,t=new Hr){super(),this.isLine=!0,this.type="Line",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this}computeLineDistances(){let e=this.geometry;if(e.index===null){let t=e.attributes.position,n=[0];for(let i=1,r=t.count;i<r;i++)Rc.fromBufferAttribute(t,i-1),Cc.fromBufferAttribute(t,i),n[i]=n[i-1],n[i]+=Rc.distanceTo(Cc);e.setAttribute("lineDistance",new gt(n,1))}else Je("Line.computeLineDistances(): Computation only possible with non-indexed BufferGeometry.");return this}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let n=this.geometry,i=this.matrixWorld,r=e.params.Line.threshold,a=n.drawRange;if(n.boundingSphere===null&&n.computeBoundingSphere(),cc.copy(n.boundingSphere),cc.applyMatrix4(i),cc.radius+=r,e.ray.intersectsSphere(cc)===!1)return;rp.copy(i).invert(),Ca.copy(e.ray).applyMatrix4(rp);let o=r/((this.scale.x+this.scale.y+this.scale.z)/3),c=o*o,l=this.isLineSegments?2:1,u=n.index,d=n.attributes.position;if(u!==null){let f=Math.max(0,a.start),p=Math.min(u.count,a.start+a.count);for(let v=f,g=p-1;v<g;v+=l){let m=u.getX(v),_=u.getX(v+1),w=lc(this,e,Ca,c,m,_,v);w&&t.push(w)}if(this.isLineLoop){let v=u.getX(p-1),g=u.getX(f),m=lc(this,e,Ca,c,v,g,p-1);m&&t.push(m)}}else{let f=Math.max(0,a.start),p=Math.min(d.count,a.start+a.count);for(let v=f,g=p-1;v<g;v+=l){let m=lc(this,e,Ca,c,v,v+1,v);m&&t.push(m)}if(this.isLineLoop){let v=lc(this,e,Ca,c,p-1,f,p-1);v&&t.push(v)}}}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let i=t[n[0]];if(i!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,a=i.length;r<a;r++){let o=i[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}};function lc(s,e,t,n,i,r,a){let o=s.geometry.attributes.position;if(Rc.fromBufferAttribute(o,i),Cc.fromBufferAttribute(o,r),t.distanceSqToSegment(Rc,Cc,Ju,ap)>n)return;Ju.applyMatrix4(s.matrixWorld);let l=e.ray.origin.distanceTo(Ju);if(!(l<e.near||l>e.far))return{distance:l,point:ap.clone().applyMatrix4(s.matrixWorld),index:a,face:null,faceIndex:null,barycoord:null,object:s}}var op=new q,cp=new q,Ha=class extends Qs{constructor(e,t){super(e,t),this.isLineSegments=!0,this.type="LineSegments"}computeLineDistances(){let e=this.geometry;if(e.index===null){let t=e.attributes.position,n=[];for(let i=0,r=t.count;i<r;i+=2)op.fromBufferAttribute(t,i),cp.fromBufferAttribute(t,i+1),n[i]=i===0?0:n[i-1],n[i+1]=n[i]+op.distanceTo(cp);e.setAttribute("lineDistance",new gt(n,1))}else Je("LineSegments.computeLineDistances(): Computation only possible with non-indexed BufferGeometry.");return this}},Va=class extends Qs{constructor(e,t){super(e,t),this.isLineLoop=!0,this.type="LineLoop"}},Vr=class extends Nn{constructor(e){super(),this.isPointsMaterial=!0,this.type="PointsMaterial",this.color=new Ve(16777215),this.map=null,this.alphaMap=null,this.size=1,this.sizeAttenuation=!0,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.alphaMap=e.alphaMap,this.size=e.size,this.sizeAttenuation=e.sizeAttenuation,this.fog=e.fog,this}},lp=new $e,sh=new Es,uc=new Fn,hc=new q,Wa=class extends Ot{constructor(e=new Ft,t=new Vr){super(),this.isPoints=!0,this.type="Points",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let n=this.geometry,i=this.matrixWorld,r=e.params.Points.threshold,a=n.drawRange;if(n.boundingSphere===null&&n.computeBoundingSphere(),uc.copy(n.boundingSphere),uc.applyMatrix4(i),uc.radius+=r,e.ray.intersectsSphere(uc)===!1)return;lp.copy(i).invert(),sh.copy(e.ray).applyMatrix4(lp);let o=r/((this.scale.x+this.scale.y+this.scale.z)/3),c=o*o,l=n.index,h=n.attributes.position;if(l!==null){let d=Math.max(0,a.start),f=Math.min(l.count,a.start+a.count);for(let p=d,v=f;p<v;p++){let g=l.getX(p);hc.fromBufferAttribute(h,g),up(hc,g,c,i,e,t,this)}}else{let d=Math.max(0,a.start),f=Math.min(h.count,a.start+a.count);for(let p=d,v=f;p<v;p++)hc.fromBufferAttribute(h,p),up(hc,p,c,i,e,t,this)}}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let i=t[n[0]];if(i!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,a=i.length;r<a;r++){let o=i[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}};function up(s,e,t,n,i,r,a){let o=sh.distanceSqToPoint(s);if(o<t){let c=new q;sh.closestPointToPoint(s,c),c.applyMatrix4(n);let l=i.ray.origin.distanceTo(c);if(l<i.near||l>i.far)return;r.push({distance:l,distanceToRay:Math.sqrt(o),point:c,index:e,face:null,faceIndex:null,barycoord:null,object:a})}}var qa=class extends hn{constructor(e=[],t=rr,n,i,r,a,o,c,l,u){super(e,t,n,i,r,a,o,c,l,u),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(e){this.image=e}};var xi=class extends hn{constructor(e,t,n=_i,i,r,a,o=It,c=It,l,u=Yi,h=1){if(u!==Yi&&u!==yi)throw new Error("THREE.DepthTexture: format must be either THREE.DepthFormat or THREE.DepthStencilFormat");let d={width:e,height:t,depth:h};super(d,i,r,a,o,c,u,n,l),this.isDepthTexture=!0,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(e){return super.copy(e),this.source=new kr(Object.assign({},e.image)),this.compareFunction=e.compareFunction,this}toJSON(e){let t=super.toJSON(e);return t.compareFunction=this.compareFunction,t}},Xa=class extends xi{constructor(e,t=_i,n=rr,i,r,a=It,o=It,c,l=Yi){let u={width:e,height:e,depth:1},h=[u,u,u,u,u,u];super(e,e,t,n,i,r,a,o,c,l),this.image=h,this.isCubeDepthTexture=!0,this.isCubeTexture=!0}get images(){return this.image}set images(e){this.image=e}},Ka=class extends hn{constructor(e=null){super(),this.sourceTexture=e,this.isExternalTexture=!0}copy(e){return super.copy(e),this.sourceTexture=e.sourceTexture,this}},Wr=class s extends Ft{constructor(e=1,t=1,n=1,i=1,r=1,a=1){super(),this.type="BoxGeometry",this.parameters={width:e,height:t,depth:n,widthSegments:i,heightSegments:r,depthSegments:a};let o=this;i=Math.floor(i),r=Math.floor(r),a=Math.floor(a);let c=[],l=[],u=[],h=[],d=0,f=0;p("z","y","x",-1,-1,n,t,e,a,r,0),p("z","y","x",1,-1,n,t,-e,a,r,1),p("x","z","y",1,1,e,n,t,i,a,2),p("x","z","y",1,-1,e,n,-t,i,a,3),p("x","y","z",1,-1,e,t,n,i,r,4),p("x","y","z",-1,-1,e,t,-n,i,r,5),this.setIndex(c),this.setAttribute("position",new gt(l,3)),this.setAttribute("normal",new gt(u,3)),this.setAttribute("uv",new gt(h,2));function p(v,g,m,_,w,M,C,S,x,y,E){let b=M/x,A=C/y,D=M/2,B=C/2,I=S/2,z=x+1,V=y+1,O=0,Y=0,K=new q;for(let Z=0;Z<V;Z++){let Q=Z*A-B;for(let fe=0;fe<z;fe++){let Te=fe*b-D;K[v]=Te*_,K[g]=Q*w,K[m]=I,l.push(K.x,K.y,K.z),K[v]=0,K[g]=0,K[m]=S>0?1:-1,u.push(K.x,K.y,K.z),h.push(fe/x),h.push(1-Z/y),O+=1}}for(let Z=0;Z<y;Z++)for(let Q=0;Q<x;Q++){let fe=d+Q+z*Z,Te=d+Q+z*(Z+1),ne=d+(Q+1)+z*(Z+1),me=d+(Q+1)+z*Z;c.push(fe,Te,me),c.push(Te,ne,me),Y+=6}o.addGroup(f,Y,E),f+=Y,d+=O}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new s(e.width,e.height,e.depth,e.widthSegments,e.heightSegments,e.depthSegments)}};var Kn=class{constructor(){this.type="Curve",this.arcLengthDivisions=200,this.needsUpdate=!1,this.cacheArcLengths=null}getPoint(){Je("Curve: .getPoint() not implemented.")}getPointAt(e,t){let n=this.getUtoTmapping(e);return this.getPoint(n,t)}getPoints(e=5){let t=[];for(let n=0;n<=e;n++)t.push(this.getPoint(n/e));return t}getSpacedPoints(e=5){let t=[];for(let n=0;n<=e;n++)t.push(this.getPointAt(n/e));return t}getLength(){let e=this.getLengths();return e[e.length-1]}getLengths(e=this.arcLengthDivisions){if(this.cacheArcLengths&&this.cacheArcLengths.length===e+1&&!this.needsUpdate)return this.cacheArcLengths;this.needsUpdate=!1;let t=[],n,i=this.getPoint(0),r=0;t.push(0);for(let a=1;a<=e;a++)n=this.getPoint(a/e),r+=n.distanceTo(i),t.push(r),i=n;return this.cacheArcLengths=t,t}updateArcLengths(){this.needsUpdate=!0,this.getLengths()}getUtoTmapping(e,t=null){let n=this.getLengths(),i=0,r=n.length,a;t?a=t:a=e*n[r-1];let o=0,c=r-1,l;for(;o<=c;)if(i=Math.floor(o+(c-o)/2),l=n[i]-a,l<0)o=i+1;else if(l>0)c=i-1;else{c=i;break}if(i=c,n[i]===a)return i/(r-1);let u=n[i],d=n[i+1]-u,f=(a-u)/d;return(i+f)/(r-1)}getTangent(e,t){let i=e-1e-4,r=e+1e-4;i<0&&(i=0),r>1&&(r=1);let a=this.getPoint(i),o=this.getPoint(r),c=t||(a.isVector2?new _e:new q);return c.copy(o).sub(a).normalize(),c}getTangentAt(e,t){let n=this.getUtoTmapping(e);return this.getTangent(n,t)}computeFrenetFrames(e,t=!1){let n=new q,i=[],r=[],a=[],o=new q,c=new $e;for(let f=0;f<=e;f++){let p=f/e;i[f]=this.getTangentAt(p,new q)}r[0]=new q,a[0]=new q;let l=Number.MAX_VALUE,u=Math.abs(i[0].x),h=Math.abs(i[0].y),d=Math.abs(i[0].z);u<=l&&(l=u,n.set(1,0,0)),h<=l&&(l=h,n.set(0,1,0)),d<=l&&n.set(0,0,1),o.crossVectors(i[0],n).normalize(),r[0].crossVectors(i[0],o),a[0].crossVectors(i[0],r[0]);for(let f=1;f<=e;f++){if(r[f]=r[f-1].clone(),a[f]=a[f-1].clone(),o.crossVectors(i[f-1],i[f]),o.length()>Number.EPSILON){o.normalize();let p=Math.acos(dt(i[f-1].dot(i[f]),-1,1));r[f].applyMatrix4(c.makeRotationAxis(o,p))}a[f].crossVectors(i[f],r[f])}if(t===!0){let f=Math.acos(dt(r[0].dot(r[e]),-1,1));f/=e,i[0].dot(o.crossVectors(r[0],r[e]))>0&&(f=-f);for(let p=1;p<=e;p++)r[p].applyMatrix4(c.makeRotationAxis(i[p],f*p)),a[p].crossVectors(i[p],r[p])}return{tangents:i,normals:r,binormals:a}}clone(){return new this.constructor().copy(this)}copy(e){return this.arcLengthDivisions=e.arcLengthDivisions,this.cacheArcLengths=null,this}toJSON(){let e={metadata:{version:4.7,type:"Curve",generator:"Curve.toJSON"}};return e.arcLengthDivisions=this.arcLengthDivisions,e.type=this.type,e}fromJSON(e){return this.arcLengthDivisions=e.arcLengthDivisions,this.cacheArcLengths=null,this}},qr=class extends Kn{constructor(e=0,t=0,n=1,i=1,r=0,a=Math.PI*2,o=!1,c=0){super(),this.isEllipseCurve=!0,this.type="EllipseCurve",this.aX=e,this.aY=t,this.xRadius=n,this.yRadius=i,this.aStartAngle=r,this.aEndAngle=a,this.aClockwise=o,this.aRotation=c}getPoint(e,t=new _e){let n=t,i=Math.PI*2,r=this.aEndAngle-this.aStartAngle,a=Math.abs(r)<Number.EPSILON;for(;r<0;)r+=i;for(;r>i;)r-=i;r<Number.EPSILON&&(a?r=0:r=i),this.aClockwise===!0&&!a&&(r===i?r=-i:r=r-i);let o=this.aStartAngle+e*r,c=this.aX+this.xRadius*Math.cos(o),l=this.aY+this.yRadius*Math.sin(o);if(this.aRotation!==0){let u=Math.cos(this.aRotation),h=Math.sin(this.aRotation),d=c-this.aX,f=l-this.aY;c=d*u-f*h+this.aX,l=d*h+f*u+this.aY}return n.set(c,l)}copy(e){return super.copy(e),this.aX=e.aX,this.aY=e.aY,this.xRadius=e.xRadius,this.yRadius=e.yRadius,this.aStartAngle=e.aStartAngle,this.aEndAngle=e.aEndAngle,this.aClockwise=e.aClockwise,this.aRotation=e.aRotation,this}toJSON(){let e=super.toJSON();return e.aX=this.aX,e.aY=this.aY,e.xRadius=this.xRadius,e.yRadius=this.yRadius,e.aStartAngle=this.aStartAngle,e.aEndAngle=this.aEndAngle,e.aClockwise=this.aClockwise,e.aRotation=this.aRotation,e}fromJSON(e){return super.fromJSON(e),this.aX=e.aX,this.aY=e.aY,this.xRadius=e.xRadius,this.yRadius=e.yRadius,this.aStartAngle=e.aStartAngle,this.aEndAngle=e.aEndAngle,this.aClockwise=e.aClockwise,this.aRotation=e.aRotation,this}},Pc=class extends qr{constructor(e,t,n,i,r,a){super(e,t,n,n,i,r,a),this.isArcCurve=!0,this.type="ArcCurve"}};function Jh(){let s=0,e=0,t=0,n=0;function i(r,a,o,c){s=r,e=o,t=-3*r+3*a-2*o-c,n=2*r-2*a+o+c}return{initCatmullRom:function(r,a,o,c,l){i(a,o,l*(o-r),l*(c-a))},initNonuniformCatmullRom:function(r,a,o,c,l,u,h){let d=(a-r)/l-(o-r)/(l+u)+(o-a)/u,f=(o-a)/u-(c-a)/(u+h)+(c-o)/h;d*=u,f*=u,i(a,o,d,f)},calc:function(r){let a=r*r,o=a*r;return s+e*r+t*a+n*o}}}var hp=new q,dp=new q,$u=new Jh,Zu=new Jh,Qu=new Jh,Lc=class extends Kn{constructor(e=[],t=!1,n="centripetal",i=.5){super(),this.isCatmullRomCurve3=!0,this.type="CatmullRomCurve3",this.points=e,this.closed=t,this.curveType=n,this.tension=i}getPoint(e,t=new q){let n=t,i=this.points,r=i.length,a=(r-(this.closed?0:1))*e,o=Math.floor(a),c=a-o;this.closed?o+=o>0?0:(Math.floor(Math.abs(o)/r)+1)*r:c===0&&o===r-1&&(o=r-2,c=1);let l,u;this.closed||o>0?l=i[(o-1)%r]:(dp.subVectors(i[0],i[1]).add(i[0]),l=dp);let h=i[o%r],d=i[(o+1)%r];if(this.closed||o+2<r?u=i[(o+2)%r]:(hp.subVectors(i[r-1],i[r-2]).add(i[r-1]),u=hp),this.curveType==="centripetal"||this.curveType==="chordal"){let f=this.curveType==="chordal"?.5:.25,p=Math.pow(l.distanceToSquared(h),f),v=Math.pow(h.distanceToSquared(d),f),g=Math.pow(d.distanceToSquared(u),f);v<1e-4&&(v=1),p<1e-4&&(p=v),g<1e-4&&(g=v),$u.initNonuniformCatmullRom(l.x,h.x,d.x,u.x,p,v,g),Zu.initNonuniformCatmullRom(l.y,h.y,d.y,u.y,p,v,g),Qu.initNonuniformCatmullRom(l.z,h.z,d.z,u.z,p,v,g)}else this.curveType==="catmullrom"&&($u.initCatmullRom(l.x,h.x,d.x,u.x,this.tension),Zu.initCatmullRom(l.y,h.y,d.y,u.y,this.tension),Qu.initCatmullRom(l.z,h.z,d.z,u.z,this.tension));return n.set($u.calc(c),Zu.calc(c),Qu.calc(c)),n}copy(e){super.copy(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let i=e.points[t];this.points.push(i.clone())}return this.closed=e.closed,this.curveType=e.curveType,this.tension=e.tension,this}toJSON(){let e=super.toJSON();e.points=[];for(let t=0,n=this.points.length;t<n;t++){let i=this.points[t];e.points.push(i.toArray())}return e.closed=this.closed,e.curveType=this.curveType,e.tension=this.tension,e}fromJSON(e){super.fromJSON(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let i=e.points[t];this.points.push(new q().fromArray(i))}return this.closed=e.closed,this.curveType=e.curveType,this.tension=e.tension,this}};function fp(s,e,t,n,i){let r=(n-e)*.5,a=(i-t)*.5,o=s*s,c=s*o;return(2*t-2*n+r+a)*c+(-3*t+3*n-2*r-a)*o+r*s+t}function J0(s,e){let t=1-s;return t*t*e}function $0(s,e){return 2*(1-s)*s*e}function Z0(s,e){return s*s*e}function Fa(s,e,t,n){return J0(s,e)+$0(s,t)+Z0(s,n)}function Q0(s,e){let t=1-s;return t*t*t*e}function eb(s,e){let t=1-s;return 3*t*t*s*e}function tb(s,e){return 3*(1-s)*s*s*e}function nb(s,e){return s*s*s*e}function Na(s,e,t,n,i){return Q0(s,e)+eb(s,t)+tb(s,n)+nb(s,i)}var ja=class extends Kn{constructor(e=new _e,t=new _e,n=new _e,i=new _e){super(),this.isCubicBezierCurve=!0,this.type="CubicBezierCurve",this.v0=e,this.v1=t,this.v2=n,this.v3=i}getPoint(e,t=new _e){let n=t,i=this.v0,r=this.v1,a=this.v2,o=this.v3;return n.set(Na(e,i.x,r.x,a.x,o.x),Na(e,i.y,r.y,a.y,o.y)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this.v3.copy(e.v3),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e.v3=this.v3.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this.v3.fromArray(e.v3),this}},Ic=class extends Kn{constructor(e=new q,t=new q,n=new q,i=new q){super(),this.isCubicBezierCurve3=!0,this.type="CubicBezierCurve3",this.v0=e,this.v1=t,this.v2=n,this.v3=i}getPoint(e,t=new q){let n=t,i=this.v0,r=this.v1,a=this.v2,o=this.v3;return n.set(Na(e,i.x,r.x,a.x,o.x),Na(e,i.y,r.y,a.y,o.y),Na(e,i.z,r.z,a.z,o.z)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this.v3.copy(e.v3),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e.v3=this.v3.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this.v3.fromArray(e.v3),this}},Ya=class extends Kn{constructor(e=new _e,t=new _e){super(),this.isLineCurve=!0,this.type="LineCurve",this.v1=e,this.v2=t}getPoint(e,t=new _e){let n=t;return e===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(e).add(this.v1)),n}getPointAt(e,t){return this.getPoint(e,t)}getTangent(e,t=new _e){return t.subVectors(this.v2,this.v1).normalize()}getTangentAt(e,t){return this.getTangent(e,t)}copy(e){return super.copy(e),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},Dc=class extends Kn{constructor(e=new q,t=new q){super(),this.isLineCurve3=!0,this.type="LineCurve3",this.v1=e,this.v2=t}getPoint(e,t=new q){let n=t;return e===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(e).add(this.v1)),n}getPointAt(e,t){return this.getPoint(e,t)}getTangent(e,t=new q){return t.subVectors(this.v2,this.v1).normalize()}getTangentAt(e,t){return this.getTangent(e,t)}copy(e){return super.copy(e),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},Ja=class extends Kn{constructor(e=new _e,t=new _e,n=new _e){super(),this.isQuadraticBezierCurve=!0,this.type="QuadraticBezierCurve",this.v0=e,this.v1=t,this.v2=n}getPoint(e,t=new _e){let n=t,i=this.v0,r=this.v1,a=this.v2;return n.set(Fa(e,i.x,r.x,a.x),Fa(e,i.y,r.y,a.y)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},Fc=class extends Kn{constructor(e=new q,t=new q,n=new q){super(),this.isQuadraticBezierCurve3=!0,this.type="QuadraticBezierCurve3",this.v0=e,this.v1=t,this.v2=n}getPoint(e,t=new q){let n=t,i=this.v0,r=this.v1,a=this.v2;return n.set(Fa(e,i.x,r.x,a.x),Fa(e,i.y,r.y,a.y),Fa(e,i.z,r.z,a.z)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},$a=class extends Kn{constructor(e=[]){super(),this.isSplineCurve=!0,this.type="SplineCurve",this.points=e}getPoint(e,t=new _e){let n=t,i=this.points,r=(i.length-1)*e,a=Math.floor(r),o=r-a,c=i[a===0?a:a-1],l=i[a],u=i[a>i.length-2?i.length-1:a+1],h=i[a>i.length-3?i.length-1:a+2];return n.set(fp(o,c.x,l.x,u.x,h.x),fp(o,c.y,l.y,u.y,h.y)),n}copy(e){super.copy(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let i=e.points[t];this.points.push(i.clone())}return this}toJSON(){let e=super.toJSON();e.points=[];for(let t=0,n=this.points.length;t<n;t++){let i=this.points[t];e.points.push(i.toArray())}return e}fromJSON(e){super.fromJSON(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let i=e.points[t];this.points.push(new _e().fromArray(i))}return this}},rh=Object.freeze({__proto__:null,ArcCurve:Pc,CatmullRomCurve3:Lc,CubicBezierCurve:ja,CubicBezierCurve3:Ic,EllipseCurve:qr,LineCurve:Ya,LineCurve3:Dc,QuadraticBezierCurve:Ja,QuadraticBezierCurve3:Fc,SplineCurve:$a}),Nc=class extends Kn{constructor(){super(),this.type="CurvePath",this.curves=[],this.autoClose=!1,this.cacheLengths=null}add(e){this.curves.push(e)}closePath(){let e=this.curves[0].getPoint(0),t=this.curves[this.curves.length-1].getPoint(1);if(!e.equals(t)){let n=e.isVector2===!0?"LineCurve":"LineCurve3";this.curves.push(new rh[n](t,e))}return this}getPoint(e,t){let n=e*this.getLength(),i=this.getCurveLengths(),r=0;for(;r<i.length;){if(i[r]>=n){let a=i[r]-n,o=this.curves[r],c=o.getLength(),l=c===0?0:1-a/c;return o.getPointAt(l,t)}r++}return null}getLength(){let e=this.getCurveLengths();return e[e.length-1]}updateArcLengths(){this.needsUpdate=!0,this.cacheLengths=null,this.getCurveLengths()}getCurveLengths(){if(this.cacheLengths&&this.cacheLengths.length===this.curves.length)return this.cacheLengths;let e=[],t=0;for(let n=0,i=this.curves.length;n<i;n++)t+=this.curves[n].getLength(),e.push(t);return this.cacheLengths=e,e}getSpacedPoints(e=40){let t=[];for(let n=0;n<=e;n++)t.push(this.getPoint(n/e));return this.autoClose&&t.push(t[0]),t}getPoints(e=12){let t=[],n;for(let i=0,r=this.curves;i<r.length;i++){let a=r[i],o=a.isEllipseCurve?e*2:a.isLineCurve||a.isLineCurve3?1:a.isSplineCurve?e*a.points.length:e,c=a.getPoints(o);for(let l=0;l<c.length;l++){let u=c[l];n&&n.equals(u)||(t.push(u),n=u)}}return this.autoClose&&t.length>1&&!t[t.length-1].equals(t[0])&&t.push(t[0]),t}copy(e){super.copy(e),this.curves=[];for(let t=0,n=e.curves.length;t<n;t++){let i=e.curves[t];this.curves.push(i.clone())}return this.autoClose=e.autoClose,this.cacheLengths=null,this}toJSON(){let e=super.toJSON();e.autoClose=this.autoClose,e.curves=[];for(let t=0,n=this.curves.length;t<n;t++){let i=this.curves[t];e.curves.push(i.toJSON())}return e}fromJSON(e){super.fromJSON(e),this.autoClose=e.autoClose,this.curves=[];for(let t=0,n=e.curves.length;t<n;t++){let i=e.curves[t];this.curves.push(new rh[i.type]().fromJSON(i))}return this.cacheLengths=null,this}},Za=class extends Nc{constructor(e){super(),this.type="Path",this.currentPoint=new _e,e&&this.setFromPoints(e)}setFromPoints(e){this.moveTo(e[0].x,e[0].y);for(let t=1,n=e.length;t<n;t++)this.lineTo(e[t].x,e[t].y);return this}moveTo(e,t){return this.currentPoint.set(e,t),this}lineTo(e,t){let n=new Ya(this.currentPoint.clone(),new _e(e,t));return this.curves.push(n),this.currentPoint.set(e,t),this}quadraticCurveTo(e,t,n,i){let r=new Ja(this.currentPoint.clone(),new _e(e,t),new _e(n,i));return this.curves.push(r),this.currentPoint.set(n,i),this}bezierCurveTo(e,t,n,i,r,a){let o=new ja(this.currentPoint.clone(),new _e(e,t),new _e(n,i),new _e(r,a));return this.curves.push(o),this.currentPoint.set(r,a),this}splineThru(e){let t=[this.currentPoint.clone()].concat(e),n=new $a(t);return this.curves.push(n),this.currentPoint.copy(e[e.length-1]),this}arc(e,t,n,i,r,a){let o=this.currentPoint.x,c=this.currentPoint.y;return this.absarc(e+o,t+c,n,i,r,a),this}absarc(e,t,n,i,r,a){return this.absellipse(e,t,n,n,i,r,a),this}ellipse(e,t,n,i,r,a,o,c){let l=this.currentPoint.x,u=this.currentPoint.y;return this.absellipse(e+l,t+u,n,i,r,a,o,c),this}absellipse(e,t,n,i,r,a,o,c){let l=new qr(e,t,n,i,r,a,o,c);if(this.curves.length>0){let h=l.getPoint(0);h.equals(this.currentPoint)||this.lineTo(h.x,h.y)}this.curves.push(l);let u=l.getPoint(1);return this.currentPoint.copy(u),this}copy(e){return super.copy(e),this.currentPoint.copy(e.currentPoint),this}toJSON(){let e=super.toJSON();return e.currentPoint=this.currentPoint.toArray(),e}fromJSON(e){return super.fromJSON(e),this.currentPoint.fromArray(e.currentPoint),this}},ei=class extends Za{constructor(e){super(e),this.uuid=Si(),this.type="Shape",this.holes=[]}getPointsHoles(e){let t=[];for(let n=0,i=this.holes.length;n<i;n++)t[n]=this.holes[n].getPoints(e);return t}extractPoints(e){return{shape:this.getPoints(e),holes:this.getPointsHoles(e)}}copy(e){super.copy(e),this.holes=[];for(let t=0,n=e.holes.length;t<n;t++){let i=e.holes[t];this.holes.push(i.clone())}return this}toJSON(){let e=super.toJSON();e.uuid=this.uuid,e.holes=[];for(let t=0,n=this.holes.length;t<n;t++){let i=this.holes[t];e.holes.push(i.toJSON())}return e}fromJSON(e){super.fromJSON(e),this.uuid=e.uuid,this.holes=[];for(let t=0,n=e.holes.length;t<n;t++){let i=e.holes[t];this.holes.push(new Za().fromJSON(i))}return this}};function ib(s,e,t=2){let n=e&&e.length,i=n?e[0]*t:s.length,r=dm(s,0,i,t,!0),a=[];if(!r||r.next===r.prev)return a;let o,c,l;if(n&&(r=cb(s,e,r,t)),s.length>80*t){o=s[0],c=s[1];let u=o,h=c;for(let d=t;d<i;d+=t){let f=s[d],p=s[d+1];f<o&&(o=f),p<c&&(c=p),f>u&&(u=f),p>h&&(h=p)}l=Math.max(u-o,h-c),l=l!==0?32767/l:0}return Qa(r,a,t,o,c,l,0),a}function dm(s,e,t,n,i){let r;if(i===vb(s,e,t,n)>0)for(let a=e;a<t;a+=n)r=pp(a/n|0,s[a],s[a+1],r);else for(let a=t-n;a>=e;a-=n)r=pp(a/n|0,s[a],s[a+1],r);return r&&Xr(r,r.next)&&(to(r),r=r.next),r}function er(s,e){if(!s)return s;e||(e=s);let t=s,n;do if(n=!1,!t.steiner&&(Xr(t,t.next)||Ht(t.prev,t,t.next)===0)){if(to(t),t=e=t.prev,t===t.next)break;n=!0}else t=t.next;while(n||t!==e);return e}function Qa(s,e,t,n,i,r,a){if(!s)return;!a&&r&&fb(s,n,i,r);let o=s;for(;s.prev!==s.next;){let c=s.prev,l=s.next;if(r?rb(s,n,i,r):sb(s)){e.push(c.i,s.i,l.i),to(s),s=l.next,o=l.next;continue}if(s=l,s===o){a?a===1?(s=ab(er(s),e),Qa(s,e,t,n,i,r,2)):a===2&&ob(s,e,t,n,i,r):Qa(er(s),e,t,n,i,r,1);break}}}function sb(s){let e=s.prev,t=s,n=s.next;if(Ht(e,t,n)>=0)return!1;let i=e.x,r=t.x,a=n.x,o=e.y,c=t.y,l=n.y,u=Math.min(i,r,a),h=Math.min(o,c,l),d=Math.max(i,r,a),f=Math.max(o,c,l),p=n.next;for(;p!==e;){if(p.x>=u&&p.x<=d&&p.y>=h&&p.y<=f&&Pa(i,o,r,c,a,l,p.x,p.y)&&Ht(p.prev,p,p.next)>=0)return!1;p=p.next}return!0}function rb(s,e,t,n){let i=s.prev,r=s,a=s.next;if(Ht(i,r,a)>=0)return!1;let o=i.x,c=r.x,l=a.x,u=i.y,h=r.y,d=a.y,f=Math.min(o,c,l),p=Math.min(u,h,d),v=Math.max(o,c,l),g=Math.max(u,h,d),m=ah(f,p,e,t,n),_=ah(v,g,e,t,n),w=s.prevZ,M=s.nextZ;for(;w&&w.z>=m&&M&&M.z<=_;){if(w.x>=f&&w.x<=v&&w.y>=p&&w.y<=g&&w!==i&&w!==a&&Pa(o,u,c,h,l,d,w.x,w.y)&&Ht(w.prev,w,w.next)>=0||(w=w.prevZ,M.x>=f&&M.x<=v&&M.y>=p&&M.y<=g&&M!==i&&M!==a&&Pa(o,u,c,h,l,d,M.x,M.y)&&Ht(M.prev,M,M.next)>=0))return!1;M=M.nextZ}for(;w&&w.z>=m;){if(w.x>=f&&w.x<=v&&w.y>=p&&w.y<=g&&w!==i&&w!==a&&Pa(o,u,c,h,l,d,w.x,w.y)&&Ht(w.prev,w,w.next)>=0)return!1;w=w.prevZ}for(;M&&M.z<=_;){if(M.x>=f&&M.x<=v&&M.y>=p&&M.y<=g&&M!==i&&M!==a&&Pa(o,u,c,h,l,d,M.x,M.y)&&Ht(M.prev,M,M.next)>=0)return!1;M=M.nextZ}return!0}function ab(s,e){let t=s;do{let n=t.prev,i=t.next.next;!Xr(n,i)&&pm(n,t,t.next,i)&&eo(n,i)&&eo(i,n)&&(e.push(n.i,t.i,i.i),to(t),to(t.next),t=s=i),t=t.next}while(t!==s);return er(t)}function ob(s,e,t,n,i,r){let a=s;do{let o=a.next.next;for(;o!==a.prev;){if(a.i!==o.i&&gb(a,o)){let c=mm(a,o);a=er(a,a.next),c=er(c,c.next),Qa(a,e,t,n,i,r,0),Qa(c,e,t,n,i,r,0);return}o=o.next}a=a.next}while(a!==s)}function cb(s,e,t,n){let i=[];for(let r=0,a=e.length;r<a;r++){let o=e[r]*n,c=r<a-1?e[r+1]*n:s.length,l=dm(s,o,c,n,!1);l===l.next&&(l.steiner=!0),i.push(mb(l))}i.sort(lb);for(let r=0;r<i.length;r++)t=ub(i[r],t);return t}function lb(s,e){let t=s.x-e.x;if(t===0&&(t=s.y-e.y,t===0)){let n=(s.next.y-s.y)/(s.next.x-s.x),i=(e.next.y-e.y)/(e.next.x-e.x);t=n-i}return t}function ub(s,e){let t=hb(s,e);if(!t)return e;let n=mm(t,s);return er(n,n.next),er(t,t.next)}function hb(s,e){let t=e,n=s.x,i=s.y,r=-1/0,a;if(Xr(s,t))return t;do{if(Xr(s,t.next))return t.next;if(i<=t.y&&i>=t.next.y&&t.next.y!==t.y){let h=t.x+(i-t.y)*(t.next.x-t.x)/(t.next.y-t.y);if(h<=n&&h>r&&(r=h,a=t.x<t.next.x?t:t.next,h===n))return a}t=t.next}while(t!==e);if(!a)return null;let o=a,c=a.x,l=a.y,u=1/0;t=a;do{if(n>=t.x&&t.x>=c&&n!==t.x&&fm(i<l?n:r,i,c,l,i<l?r:n,i,t.x,t.y)){let h=Math.abs(i-t.y)/(n-t.x);eo(t,s)&&(h<u||h===u&&(t.x>a.x||t.x===a.x&&db(a,t)))&&(a=t,u=h)}t=t.next}while(t!==o);return a}function db(s,e){return Ht(s.prev,s,e.prev)<0&&Ht(e.next,s,s.next)<0}function fb(s,e,t,n){let i=s;do i.z===0&&(i.z=ah(i.x,i.y,e,t,n)),i.prevZ=i.prev,i.nextZ=i.next,i=i.next;while(i!==s);i.prevZ.nextZ=null,i.prevZ=null,pb(i)}function pb(s){let e,t=1;do{let n=s,i;s=null;let r=null;for(e=0;n;){e++;let a=n,o=0;for(let l=0;l<t&&(o++,a=a.nextZ,!!a);l++);let c=t;for(;o>0||c>0&&a;)o!==0&&(c===0||!a||n.z<=a.z)?(i=n,n=n.nextZ,o--):(i=a,a=a.nextZ,c--),r?r.nextZ=i:s=i,i.prevZ=r,r=i;n=a}r.nextZ=null,t*=2}while(e>1);return s}function ah(s,e,t,n,i){return s=(s-t)*i|0,e=(e-n)*i|0,s=(s|s<<8)&16711935,s=(s|s<<4)&252645135,s=(s|s<<2)&858993459,s=(s|s<<1)&1431655765,e=(e|e<<8)&16711935,e=(e|e<<4)&252645135,e=(e|e<<2)&858993459,e=(e|e<<1)&1431655765,s|e<<1}function mb(s){let e=s,t=s;do(e.x<t.x||e.x===t.x&&e.y<t.y)&&(t=e),e=e.next;while(e!==s);return t}function fm(s,e,t,n,i,r,a,o){return(i-a)*(e-o)>=(s-a)*(r-o)&&(s-a)*(n-o)>=(t-a)*(e-o)&&(t-a)*(r-o)>=(i-a)*(n-o)}function Pa(s,e,t,n,i,r,a,o){return!(s===a&&e===o)&&fm(s,e,t,n,i,r,a,o)}function gb(s,e){return s.next.i!==e.i&&s.prev.i!==e.i&&!bb(s,e)&&(eo(s,e)&&eo(e,s)&&xb(s,e)&&(Ht(s.prev,s,e.prev)||Ht(s,e.prev,e))||Xr(s,e)&&Ht(s.prev,s,s.next)>0&&Ht(e.prev,e,e.next)>0)}function Ht(s,e,t){return(e.y-s.y)*(t.x-e.x)-(e.x-s.x)*(t.y-e.y)}function Xr(s,e){return s.x===e.x&&s.y===e.y}function pm(s,e,t,n){let i=fc(Ht(s,e,t)),r=fc(Ht(s,e,n)),a=fc(Ht(t,n,s)),o=fc(Ht(t,n,e));return!!(i!==r&&a!==o||i===0&&dc(s,t,e)||r===0&&dc(s,n,e)||a===0&&dc(t,s,n)||o===0&&dc(t,e,n))}function dc(s,e,t){return e.x<=Math.max(s.x,t.x)&&e.x>=Math.min(s.x,t.x)&&e.y<=Math.max(s.y,t.y)&&e.y>=Math.min(s.y,t.y)}function fc(s){return s>0?1:s<0?-1:0}function bb(s,e){let t=s;do{if(t.i!==s.i&&t.next.i!==s.i&&t.i!==e.i&&t.next.i!==e.i&&pm(t,t.next,s,e))return!0;t=t.next}while(t!==s);return!1}function eo(s,e){return Ht(s.prev,s,s.next)<0?Ht(s,e,s.next)>=0&&Ht(s,s.prev,e)>=0:Ht(s,e,s.prev)<0||Ht(s,s.next,e)<0}function xb(s,e){let t=s,n=!1,i=(s.x+e.x)/2,r=(s.y+e.y)/2;do t.y>r!=t.next.y>r&&t.next.y!==t.y&&i<(t.next.x-t.x)*(r-t.y)/(t.next.y-t.y)+t.x&&(n=!n),t=t.next;while(t!==s);return n}function mm(s,e){let t=oh(s.i,s.x,s.y),n=oh(e.i,e.x,e.y),i=s.next,r=e.prev;return s.next=e,e.prev=s,t.next=i,i.prev=t,n.next=t,t.prev=n,r.next=n,n.prev=r,n}function pp(s,e,t,n){let i=oh(s,e,t);return n?(i.next=n.next,i.prev=n,n.next.prev=i,n.next=i):(i.prev=i,i.next=i),i}function to(s){s.next.prev=s.prev,s.prev.next=s.next,s.prevZ&&(s.prevZ.nextZ=s.nextZ),s.nextZ&&(s.nextZ.prevZ=s.prevZ)}function oh(s,e,t){return{i:s,x:e,y:t,prev:null,next:null,z:0,prevZ:null,nextZ:null,steiner:!1}}function vb(s,e,t,n){let i=0;for(let r=e,a=t-n;r<t;r+=n)i+=(s[a]-s[r])*(s[r+1]+s[a+1]),a=r;return i}var ch=class{static triangulate(e,t,n=2){return ib(e,t,n)}},Qn=class s{static area(e){let t=e.length,n=0;for(let i=t-1,r=0;r<t;i=r++)n+=e[i].x*e[r].y-e[r].x*e[i].y;return n*.5}static isClockWise(e){return s.area(e)<0}static triangulateShape(e,t){let n=[],i=[],r=[];mp(e),gp(n,e);let a=e.length;t.forEach(mp);for(let c=0;c<t.length;c++)i.push(a),a+=t[c].length,gp(n,t[c]);let o=ch.triangulate(n,i);for(let c=0;c<o.length;c+=3)r.push(o.slice(c,c+3));return r}};function mp(s){let e=s.length;e>2&&s[e-1].equals(s[0])&&s.pop()}function gp(s,e){for(let t=0;t<e.length;t++)s.push(e[t].x),s.push(e[t].y)}var no=class s extends Ft{constructor(e=new ei([new _e(.5,.5),new _e(-.5,.5),new _e(-.5,-.5),new _e(.5,-.5)]),t={}){super(),this.type="ExtrudeGeometry",this.parameters={shapes:e,options:t},e=Array.isArray(e)?e:[e];let n=this,i=[],r=[];for(let o=0,c=e.length;o<c;o++){let l=e[o];a(l)}this.setAttribute("position",new gt(i,3)),this.setAttribute("uv",new gt(r,2)),this.computeVertexNormals();function a(o){let c=[],l=t.curveSegments!==void 0?t.curveSegments:12,u=t.steps!==void 0?t.steps:1,h=t.depth!==void 0?t.depth:1,d=t.bevelEnabled!==void 0?t.bevelEnabled:!0,f=t.bevelThickness!==void 0?t.bevelThickness:.2,p=t.bevelSize!==void 0?t.bevelSize:f-.1,v=t.bevelOffset!==void 0?t.bevelOffset:0,g=t.bevelSegments!==void 0?t.bevelSegments:3,m=t.extrudePath,_=t.UVGenerator!==void 0?t.UVGenerator:_b,w,M=!1,C,S,x,y;if(m){w=m.getSpacedPoints(u),M=!0,d=!1;let ie=m.isCatmullRomCurve3?m.closed:!1;C=m.computeFrenetFrames(u,ie),S=new q,x=new q,y=new q}d||(g=0,f=0,p=0,v=0);let E=o.extractPoints(l),b=E.shape,A=E.holes;if(!Qn.isClockWise(b)){b=b.reverse();for(let ie=0,he=A.length;ie<he;ie++){let ge=A[ie];Qn.isClockWise(ge)&&(A[ie]=ge.reverse())}}function B(ie){let ge=10000000000000001e-36,Ce=ie[0];for(let we=1;we<=ie.length;we++){let Ze=we%ie.length,Ue=ie[Ze],st=Ue.x-Ce.x,P=Ue.y-Ce.y,W=st*st+P*P,L=Math.max(Math.abs(Ue.x),Math.abs(Ue.y),Math.abs(Ce.x),Math.abs(Ce.y)),ue=ge*L*L;if(W<=ue){ie.splice(Ze,1),we--;continue}Ce=Ue}}B(b),A.forEach(B);let I=A.length,z=b;for(let ie=0;ie<I;ie++){let he=A[ie];b=b.concat(he)}function V(ie,he,ge){return he||nt("ExtrudeGeometry: vec does not exist"),ie.clone().addScaledVector(he,ge)}let O=b.length;function Y(ie,he,ge){let Ce,we,Ze,Ue=ie.x-he.x,st=ie.y-he.y,P=ge.x-ie.x,W=ge.y-ie.y,L=Ue*Ue+st*st,ue=Ue*W-st*P;if(Math.abs(ue)>Number.EPSILON){let pe=Math.sqrt(L),Me=Math.sqrt(P*P+W*W),oe=he.x-st/pe,He=he.y+Ue/pe,xe=ge.x-W/Me,De=ge.y+P/Me,U=((xe-oe)*W-(De-He)*P)/(Ue*W-st*P);Ce=oe+Ue*U-ie.x,we=He+st*U-ie.y;let R=Ce*Ce+we*we;if(R<=2)return new _e(Ce,we);Ze=Math.sqrt(R/2)}else{let pe=!1;Ue>Number.EPSILON?P>Number.EPSILON&&(pe=!0):Ue<-Number.EPSILON?P<-Number.EPSILON&&(pe=!0):Math.sign(st)===Math.sign(W)&&(pe=!0),pe?(Ce=-st,we=Ue,Ze=Math.sqrt(L)):(Ce=Ue,we=st,Ze=Math.sqrt(L/2))}return new _e(Ce/Ze,we/Ze)}let K=[];for(let ie=0,he=z.length,ge=he-1,Ce=ie+1;ie<he;ie++,ge++,Ce++)ge===he&&(ge=0),Ce===he&&(Ce=0),K[ie]=Y(z[ie],z[ge],z[Ce]);let Z=[],Q,fe=K.concat();for(let ie=0,he=I;ie<he;ie++){let ge=A[ie];Q=[];for(let Ce=0,we=ge.length,Ze=we-1,Ue=Ce+1;Ce<we;Ce++,Ze++,Ue++)Ze===we&&(Ze=0),Ue===we&&(Ue=0),Q[Ce]=Y(ge[Ce],ge[Ze],ge[Ue]);Z.push(Q),fe=fe.concat(Q)}let Te;if(g===0)Te=Qn.triangulateShape(z,A);else{let ie=[],he=[];for(let ge=0;ge<g;ge++){let Ce=ge/g,we=f*Math.cos(Ce*Math.PI/2),Ze=p*Math.sin(Ce*Math.PI/2)+v;for(let Ue=0,st=z.length;Ue<st;Ue++){let P=V(z[Ue],K[Ue],Ze);Ie(P.x,P.y,-we),Ce===0&&ie.push(P)}for(let Ue=0,st=I;Ue<st;Ue++){let P=A[Ue];Q=Z[Ue];let W=[];for(let L=0,ue=P.length;L<ue;L++){let pe=V(P[L],Q[L],Ze);Ie(pe.x,pe.y,-we),Ce===0&&W.push(pe)}Ce===0&&he.push(W)}}Te=Qn.triangulateShape(ie,he)}let ne=Te.length,me=p+v;for(let ie=0;ie<O;ie++){let he=d?V(b[ie],fe[ie],me):b[ie];M?(x.copy(C.normals[0]).multiplyScalar(he.x),S.copy(C.binormals[0]).multiplyScalar(he.y),y.copy(w[0]).add(x).add(S),Ie(y.x,y.y,y.z)):Ie(he.x,he.y,0)}for(let ie=1;ie<=u;ie++)for(let he=0;he<O;he++){let ge=d?V(b[he],fe[he],me):b[he];M?(x.copy(C.normals[ie]).multiplyScalar(ge.x),S.copy(C.binormals[ie]).multiplyScalar(ge.y),y.copy(w[ie]).add(x).add(S),Ie(y.x,y.y,y.z)):Ie(ge.x,ge.y,h/u*ie)}for(let ie=g-1;ie>=0;ie--){let he=ie/g,ge=f*Math.cos(he*Math.PI/2),Ce=p*Math.sin(he*Math.PI/2)+v;for(let we=0,Ze=z.length;we<Ze;we++){let Ue=V(z[we],K[we],Ce);Ie(Ue.x,Ue.y,h+ge)}for(let we=0,Ze=A.length;we<Ze;we++){let Ue=A[we];Q=Z[we];for(let st=0,P=Ue.length;st<P;st++){let W=V(Ue[st],Q[st],Ce);M?Ie(W.x,W.y+w[u-1].y,w[u-1].x+ge):Ie(W.x,W.y,h+ge)}}}Ee(),ze();function Ee(){let ie=i.length/3;if(d){let he=0,ge=O*he;for(let Ce=0;Ce<ne;Ce++){let we=Te[Ce];yt(we[2]+ge,we[1]+ge,we[0]+ge)}he=u+g*2,ge=O*he;for(let Ce=0;Ce<ne;Ce++){let we=Te[Ce];yt(we[0]+ge,we[1]+ge,we[2]+ge)}}else{for(let he=0;he<ne;he++){let ge=Te[he];yt(ge[2],ge[1],ge[0])}for(let he=0;he<ne;he++){let ge=Te[he];yt(ge[0]+O*u,ge[1]+O*u,ge[2]+O*u)}}n.addGroup(ie,i.length/3-ie,0)}function ze(){let ie=i.length/3,he=0;ye(z,he),he+=z.length;for(let ge=0,Ce=A.length;ge<Ce;ge++){let we=A[ge];ye(we,he),he+=we.length}n.addGroup(ie,i.length/3-ie,1)}function ye(ie,he){let ge=ie.length;for(;--ge>=0;){let Ce=ge,we=ge-1;we<0&&(we=ie.length-1);for(let Ze=0,Ue=u+g*2;Ze<Ue;Ze++){let st=O*Ze,P=O*(Ze+1),W=he+Ce+st,L=he+we+st,ue=he+we+P,pe=he+Ce+P;Ge(W,L,ue,pe)}}}function Ie(ie,he,ge){c.push(ie),c.push(he),c.push(ge)}function yt(ie,he,ge){it(ie),it(he),it(ge);let Ce=i.length/3,we=_.generateTopUV(n,i,Ce-3,Ce-2,Ce-1);Re(we[0]),Re(we[1]),Re(we[2])}function Ge(ie,he,ge,Ce){it(ie),it(he),it(Ce),it(he),it(ge),it(Ce);let we=i.length/3,Ze=_.generateSideWallUV(n,i,we-6,we-3,we-2,we-1);Re(Ze[0]),Re(Ze[1]),Re(Ze[3]),Re(Ze[1]),Re(Ze[2]),Re(Ze[3])}function it(ie){i.push(c[ie*3+0]),i.push(c[ie*3+1]),i.push(c[ie*3+2])}function Re(ie){r.push(ie.x),r.push(ie.y)}}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}toJSON(){let e=super.toJSON(),t=this.parameters.shapes,n=this.parameters.options;return yb(t,n,e)}static fromJSON(e,t){let n=[];for(let r=0,a=e.shapes.length;r<a;r++){let o=t[e.shapes[r]];n.push(o)}let i=e.options.extrudePath;return i!==void 0&&(e.options.extrudePath=new rh[i.type]().fromJSON(i)),new s(n,e.options)}},_b={generateTopUV:function(s,e,t,n,i){let r=e[t*3],a=e[t*3+1],o=e[n*3],c=e[n*3+1],l=e[i*3],u=e[i*3+1];return[new _e(r,a),new _e(o,c),new _e(l,u)]},generateSideWallUV:function(s,e,t,n,i,r){let a=e[t*3],o=e[t*3+1],c=e[t*3+2],l=e[n*3],u=e[n*3+1],h=e[n*3+2],d=e[i*3],f=e[i*3+1],p=e[i*3+2],v=e[r*3],g=e[r*3+1],m=e[r*3+2];return Math.abs(o-u)<Math.abs(a-l)?[new _e(a,1-c),new _e(l,1-h),new _e(d,1-p),new _e(v,1-m)]:[new _e(o,1-c),new _e(u,1-h),new _e(f,1-p),new _e(g,1-m)]}};function yb(s,e,t){if(t.shapes=[],Array.isArray(s))for(let n=0,i=s.length;n<i;n++){let r=s[n];t.shapes.push(r.uuid)}else t.shapes.push(s.uuid);return t.options=Object.assign({},e),e.extrudePath!==void 0&&(t.options.extrudePath=e.extrudePath.toJSON()),t}var vi=class s extends Ft{constructor(e=1,t=1,n=1,i=1){super(),this.type="PlaneGeometry",this.parameters={width:e,height:t,widthSegments:n,heightSegments:i};let r=e/2,a=t/2,o=Math.floor(n),c=Math.floor(i),l=o+1,u=c+1,h=e/o,d=t/c,f=[],p=[],v=[],g=[];for(let m=0;m<u;m++){let _=m*d-a;for(let w=0;w<l;w++){let M=w*h-r;p.push(M,-_,0),v.push(0,0,1),g.push(w/o),g.push(1-m/c)}}for(let m=0;m<c;m++)for(let _=0;_<o;_++){let w=_+l*m,M=_+l*(m+1),C=_+1+l*(m+1),S=_+1+l*m;f.push(w,M,S),f.push(M,C,S)}this.setIndex(f),this.setAttribute("position",new gt(p,3)),this.setAttribute("normal",new gt(v,3)),this.setAttribute("uv",new gt(g,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new s(e.width,e.height,e.widthSegments,e.heightSegments)}};var Kr=class s extends Ft{constructor(e=new ei([new _e(0,.5),new _e(-.5,-.5),new _e(.5,-.5)]),t=12){super(),this.type="ShapeGeometry",this.parameters={shapes:e,curveSegments:t};let n=[],i=[],r=[],a=[],o=0,c=0;if(Array.isArray(e)===!1)l(e);else for(let u=0;u<e.length;u++)l(e[u]),this.addGroup(o,c,u),o+=c,c=0;this.setIndex(n),this.setAttribute("position",new gt(i,3)),this.setAttribute("normal",new gt(r,3)),this.setAttribute("uv",new gt(a,2));function l(u){let h=i.length/3,d=u.extractPoints(t),f=d.shape,p=d.holes;Qn.isClockWise(f)===!1&&(f=f.reverse());for(let g=0,m=p.length;g<m;g++){let _=p[g];Qn.isClockWise(_)===!0&&(p[g]=_.reverse())}let v=Qn.triangulateShape(f,p);for(let g=0,m=p.length;g<m;g++){let _=p[g];f=f.concat(_)}for(let g=0,m=f.length;g<m;g++){let _=f[g];i.push(_.x,_.y,0),r.push(0,0,1),a.push(_.x,_.y)}for(let g=0,m=v.length;g<m;g++){let _=v[g],w=_[0]+h,M=_[1]+h,C=_[2]+h;n.push(w,M,C),c+=3}}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}toJSON(){let e=super.toJSON(),t=this.parameters.shapes;return Mb(t,e)}static fromJSON(e,t){let n=[];for(let i=0,r=e.shapes.length;i<r;i++){let a=t[e.shapes[i]];n.push(a)}return new s(n,e.curveSegments)}};function Mb(s,e){if(e.shapes=[],Array.isArray(s))for(let t=0,n=s.length;t<n;t++){let i=s[t];e.shapes.push(i.uuid)}else e.shapes.push(s.uuid);return e}var jr=class s extends Ft{constructor(e=1,t=32,n=16,i=0,r=Math.PI*2,a=0,o=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:e,widthSegments:t,heightSegments:n,phiStart:i,phiLength:r,thetaStart:a,thetaLength:o},t=Math.max(3,Math.floor(t)),n=Math.max(2,Math.floor(n));let c=Math.min(a+o,Math.PI),l=0,u=[],h=new q,d=new q,f=[],p=[],v=[],g=[];for(let m=0;m<=n;m++){let _=[],w=m/n,M=a+w*o,C=e*Math.cos(M),S=Math.sqrt(e*e-C*C),x=0;m===0&&a===0?x=.5/t:m===n&&c===Math.PI&&(x=-.5/t);for(let y=0;y<=t;y++){let E=y/t,b=i+E*r;h.x=-S*Math.cos(b),h.y=C,h.z=S*Math.sin(b),p.push(h.x,h.y,h.z),d.copy(h).normalize(),v.push(d.x,d.y,d.z),g.push(E+x,1-w),_.push(l++)}u.push(_)}for(let m=0;m<n;m++)for(let _=0;_<t;_++){let w=u[m][_+1],M=u[m][_],C=u[m+1][_],S=u[m+1][_+1];(m!==0||a>0)&&f.push(w,M,S),(m!==n-1||c<Math.PI)&&f.push(M,C,S)}this.setIndex(f),this.setAttribute("position",new gt(p,3)),this.setAttribute("normal",new gt(v,3)),this.setAttribute("uv",new gt(g,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new s(e.radius,e.widthSegments,e.heightSegments,e.phiStart,e.phiLength,e.thetaStart,e.thetaLength)}};function or(s){let e={};for(let t in s){e[t]={};for(let n in s[t]){let i=s[t][n];if(bp(i))i.isRenderTargetTexture?(Je("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),e[t][n]=null):e[t][n]=i.clone();else if(Array.isArray(i))if(bp(i[0])){let r=[];for(let a=0,o=i.length;a<o;a++)r[a]=i[a].clone();e[t][n]=r}else e[t][n]=i.slice();else e[t][n]=i}}return e}function Sn(s){let e={};for(let t=0;t<s.length;t++){let n=or(s[t]);for(let i in n)e[i]=n[i]}return e}function bp(s){return s&&(s.isColor||s.isMatrix3||s.isMatrix4||s.isVector2||s.isVector3||s.isVector4||s.isTexture||s.isQuaternion)}function Sb(s){let e=[];for(let t=0;t<s.length;t++)e.push(s[t].clone());return e}function $h(s){let e=s.getRenderTarget();return e===null?s.outputColorSpace:e.isXRRenderTarget===!0?e.texture.colorSpace:ht.workingColorSpace}var gm={clone:or,merge:Sn},wb=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,Eb=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,fn=class extends Nn{constructor(e){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=wb,this.fragmentShader=Eb,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={clipCullDistance:!1,multiDraw:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,e!==void 0&&this.setValues(e)}copy(e){return super.copy(e),this.fragmentShader=e.fragmentShader,this.vertexShader=e.vertexShader,this.uniforms=or(e.uniforms),this.uniformsGroups=Sb(e.uniformsGroups),this.defines=Object.assign({},e.defines),this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.fog=e.fog,this.lights=e.lights,this.clipping=e.clipping,this.extensions=Object.assign({},e.extensions),this.glslVersion=e.glslVersion,this.defaultAttributeValues=Object.assign({},e.defaultAttributeValues),this.index0AttributeName=e.index0AttributeName,this.uniformsNeedUpdate=e.uniformsNeedUpdate,this}toJSON(e){let t=super.toJSON(e);t.glslVersion=this.glslVersion,t.uniforms={};for(let i in this.uniforms){let a=this.uniforms[i].value;a&&a.isTexture?t.uniforms[i]={type:"t",value:a.toJSON(e).uuid}:a&&a.isColor?t.uniforms[i]={type:"c",value:a.getHex()}:a&&a.isVector2?t.uniforms[i]={type:"v2",value:a.toArray()}:a&&a.isVector3?t.uniforms[i]={type:"v3",value:a.toArray()}:a&&a.isVector4?t.uniforms[i]={type:"v4",value:a.toArray()}:a&&a.isMatrix3?t.uniforms[i]={type:"m3",value:a.toArray()}:a&&a.isMatrix4?t.uniforms[i]={type:"m4",value:a.toArray()}:t.uniforms[i]={value:a}}Object.keys(this.defines).length>0&&(t.defines=this.defines),t.vertexShader=this.vertexShader,t.fragmentShader=this.fragmentShader,t.lights=this.lights,t.clipping=this.clipping;let n={};for(let i in this.extensions)this.extensions[i]===!0&&(n[i]=!0);return Object.keys(n).length>0&&(t.extensions=n),t}fromJSON(e,t){if(super.fromJSON(e,t),e.uniforms!==void 0)for(let n in e.uniforms){let i=e.uniforms[n];switch(this.uniforms[n]={},i.type){case"t":this.uniforms[n].value=t[i.value]||null;break;case"c":this.uniforms[n].value=new Ve().setHex(i.value);break;case"v2":this.uniforms[n].value=new _e().fromArray(i.value);break;case"v3":this.uniforms[n].value=new q().fromArray(i.value);break;case"v4":this.uniforms[n].value=new tt().fromArray(i.value);break;case"m3":this.uniforms[n].value=new rt().fromArray(i.value);break;case"m4":this.uniforms[n].value=new $e().fromArray(i.value);break;default:this.uniforms[n].value=i.value}}if(e.defines!==void 0&&(this.defines=e.defines),e.vertexShader!==void 0&&(this.vertexShader=e.vertexShader),e.fragmentShader!==void 0&&(this.fragmentShader=e.fragmentShader),e.glslVersion!==void 0&&(this.glslVersion=e.glslVersion),e.extensions!==void 0)for(let n in e.extensions)this.extensions[n]=e.extensions[n];return e.lights!==void 0&&(this.lights=e.lights),e.clipping!==void 0&&(this.clipping=e.clipping),this}},kc=class extends fn{constructor(e){super(e),this.isRawShaderMaterial=!0,this.type="RawShaderMaterial"}},pn=class extends Nn{constructor(e){super(),this.isMeshStandardMaterial=!0,this.type="MeshStandardMaterial",this.defines={STANDARD:""},this.color=new Ve(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new Ve(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=kl,this.normalScale=new _e(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new Ji,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.defines={STANDARD:""},this.color.copy(e.color),this.roughness=e.roughness,this.metalness=e.metalness,this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.emissive.copy(e.emissive),this.emissiveMap=e.emissiveMap,this.emissiveIntensity=e.emissiveIntensity,this.bumpMap=e.bumpMap,this.bumpScale=e.bumpScale,this.normalMap=e.normalMap,this.normalMapType=e.normalMapType,this.normalScale.copy(e.normalScale),this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.roughnessMap=e.roughnessMap,this.metalnessMap=e.metalnessMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.envMapIntensity=e.envMapIntensity,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.flatShading=e.flatShading,this.fog=e.fog,this}},mn=class extends pn{constructor(e){super(),this.isMeshPhysicalMaterial=!0,this.defines={STANDARD:"",PHYSICAL:""},this.type="MeshPhysicalMaterial",this.anisotropyRotation=0,this.anisotropyMap=null,this.clearcoatMap=null,this.clearcoatRoughness=0,this.clearcoatRoughnessMap=null,this.clearcoatNormalScale=new _e(1,1),this.clearcoatNormalMap=null,this.diffuseRoughnessMap=null,this.ior=1.5,Object.defineProperty(this,"reflectivity",{get:function(){return dt(2.5*(this.ior-1)/(this.ior+1),0,1)},set:function(t){this.ior=(1+.4*t)/(1-.4*t)}}),this.iridescenceMap=null,this.iridescenceIOR=1.3,this.iridescenceThicknessMinimum=100,this.iridescenceThicknessMaximum=400,this.iridescenceThicknessMap=null,this.sheenColor=new Ve(0),this.sheenColorMap=null,this.sheenRoughness=1,this.sheenRoughnessMap=null,this.transmissionMap=null,this.thickness=0,this.thicknessMap=null,this.attenuationDistance=1/0,this.attenuationColor=new Ve(1,1,1),this.specularIntensity=1,this.specularIntensityMap=null,this.specularColor=new Ve(1,1,1),this.specularColorMap=null,this._anisotropy=0,this._clearcoat=0,this._diffuseRoughness=0,this._dispersion=0,this._iridescence=0,this._retroreflectivity=0,this._sheen=0,this._transmission=0,this.setValues(e)}get anisotropy(){return this._anisotropy}set anisotropy(e){this._anisotropy>0!=e>0&&this.version++,this._anisotropy=e}get clearcoat(){return this._clearcoat}set clearcoat(e){this._clearcoat>0!=e>0&&this.version++,this._clearcoat=e}get diffuseRoughness(){return this._diffuseRoughness}set diffuseRoughness(e){this._diffuseRoughness>0!=e>0&&this.version++,this._diffuseRoughness=e}get iridescence(){return this._iridescence}set iridescence(e){this._iridescence>0!=e>0&&this.version++,this._iridescence=e}get dispersion(){return this._dispersion}set dispersion(e){this._dispersion>0!=e>0&&this.version++,this._dispersion=e}get retroreflectivity(){return this._retroreflectivity}set retroreflectivity(e){this._retroreflectivity>0!=e>0&&this.version++,this._retroreflectivity=e}get sheen(){return this._sheen}set sheen(e){this._sheen>0!=e>0&&this.version++,this._sheen=e}get transmission(){return this._transmission}set transmission(e){this._transmission>0!=e>0&&this.version++,this._transmission=e}get iridescenceThicknessRange(){return Xs('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),[this.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum]}set iridescenceThicknessRange(e){Xs('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),this.iridescenceThicknessMinimum=e[0],this.iridescenceThicknessMaximum=e[1]}copy(e){return super.copy(e),this.defines={STANDARD:"",PHYSICAL:""},this.anisotropy=e.anisotropy,this.anisotropyRotation=e.anisotropyRotation,this.anisotropyMap=e.anisotropyMap,this.clearcoat=e.clearcoat,this.clearcoatMap=e.clearcoatMap,this.clearcoatRoughness=e.clearcoatRoughness,this.clearcoatRoughnessMap=e.clearcoatRoughnessMap,this.clearcoatNormalMap=e.clearcoatNormalMap,this.clearcoatNormalScale.copy(e.clearcoatNormalScale),this.diffuseRoughness=e.diffuseRoughness,this.diffuseRoughnessMap=e.diffuseRoughnessMap,this.dispersion=e.dispersion,this.ior=e.ior,this.iridescence=e.iridescence,this.iridescenceMap=e.iridescenceMap,this.iridescenceIOR=e.iridescenceIOR,this.iridescenceThicknessMinimum=e.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum=e.iridescenceThicknessMaximum,this.iridescenceThicknessMap=e.iridescenceThicknessMap,this.retroreflectivity=e.retroreflectivity,this.sheen=e.sheen,this.sheenColor.copy(e.sheenColor),this.sheenColorMap=e.sheenColorMap,this.sheenRoughness=e.sheenRoughness,this.sheenRoughnessMap=e.sheenRoughnessMap,this.transmission=e.transmission,this.transmissionMap=e.transmissionMap,this.thickness=e.thickness,this.thicknessMap=e.thicknessMap,this.attenuationDistance=e.attenuationDistance,this.attenuationColor.copy(e.attenuationColor),this.specularIntensity=e.specularIntensity,this.specularIntensityMap=e.specularIntensityMap,this.specularColor.copy(e.specularColor),this.specularColorMap=e.specularColorMap,this}};var Yr=class extends Nn{constructor(e){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=Nl,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(e)}copy(e){return super.copy(e),this.depthPacking=e.depthPacking,this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this}},Uc=class extends Nn{constructor(e){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(e)}copy(e){return super.copy(e),this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this}};function Ms(s,e){return!s||s.constructor===e?s:typeof e.BYTES_PER_ELEMENT=="number"?new e(s):Array.prototype.slice.call(s)}function La(s){return s!==void 0&&s.inTangents!==void 0&&s.outTangents!==void 0}function Tb(s){function e(i,r){return s[i]-s[r]}let t=s.length,n=new Array(t);for(let i=0;i!==t;++i)n[i]=i;return n.sort(e),n}function xp(s,e,t){let n=s.length,i=new s.constructor(n);for(let r=0,a=0;a!==n;++r){let o=t[r]*e;for(let c=0;c!==e;++c)i[a++]=s[o+c]}return i}function Ab(s,e,t,n){let i=1,r=s[0];for(;r!==void 0&&r[n]===void 0;)r=s[i++];if(r===void 0)return;let a=r[n];if(a!==void 0)if(Array.isArray(a))do a=r[n],a!==void 0&&(e.push(r.time),t.push(...a)),r=s[i++];while(r!==void 0);else if(a.toArray!==void 0)do a=r[n],a!==void 0&&(e.push(r.time),a.toArray(t,t.length)),r=s[i++];while(r!==void 0);else do a=r[n],a!==void 0&&(e.push(r.time),t.push(a)),r=s[i++];while(r!==void 0)}var Li=class{constructor(e,t,n,i){this.parameterPositions=e,this._cachedIndex=0,this.resultBuffer=i!==void 0?i:new t.constructor(n),this.sampleValues=t,this.valueSize=n,this.settings=null,this.DefaultSettings_={}}evaluate(e){let t=this.parameterPositions,n=this._cachedIndex,i=t[n],r=t[n-1];e:{t:{let a;n:{i:if(!(e<i)){for(let o=n+2;;){if(i===void 0){if(e<r)break i;return n=t.length,this._cachedIndex=n,this.copySampleValue_(n-1)}if(n===o)break;if(r=i,i=t[++n],e<i)break t}a=t.length;break n}if(!(e>=r)){let o=t[1];e<o&&(n=2,r=o);for(let c=n-2;;){if(r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===c)break;if(i=r,r=t[--n-1],e>=r)break t}a=n,n=0;break n}break e}for(;n<a;){let o=n+a>>>1;e<t[o]?a=o:n=o+1}if(i=t[n],r=t[n-1],r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(i===void 0)return n=t.length,this._cachedIndex=n,this.copySampleValue_(n-1)}this._cachedIndex=n,this.intervalChanged_(n,r,i)}return this.interpolate_(n,r,e,i)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(e){let t=this.resultBuffer,n=this.sampleValues,i=this.valueSize,r=e*i;for(let a=0;a!==i;++a)t[a]=n[r+a];return t}interpolate_(){throw new Error("THREE.Interpolant: Call to abstract method.")}intervalChanged_(){}},Oc=class extends Li{constructor(e,t,n,i){super(e,t,n,i),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:Ws,endingEnd:Ws}}intervalChanged_(e,t,n){let i=this.parameterPositions,r=e-2,a=e+1,o=i[r],c=i[a];if(o===void 0)switch(this.getSettings_().endingStart){case qs:r=e,o=2*t-n;break;case ka:r=i.length-2,o=t+i[r]-i[r+1];break;default:r=e,o=n}if(c===void 0)switch(this.getSettings_().endingEnd){case qs:a=e,c=2*n-t;break;case ka:a=1,c=n+i[1]-i[0];break;default:a=e-1,c=t}let l=(n-t)*.5,u=this.valueSize;this._weightPrev=l/(t-o),this._weightNext=l/(c-n),this._offsetPrev=r*u,this._offsetNext=a*u}interpolate_(e,t,n,i){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=e*o,l=c-o,u=this._offsetPrev,h=this._offsetNext,d=this._weightPrev,f=this._weightNext,p=(n-t)/(i-t),v=p*p,g=v*p,m=-d*g+2*d*v-d*p,_=(1+d)*g+(-1.5-2*d)*v+(-.5+d)*p+1,w=(-1-f)*g+(1.5+f)*v+.5*p,M=f*g-f*v;for(let C=0;C!==o;++C)r[C]=m*a[u+C]+_*a[l+C]+w*a[c+C]+M*a[h+C];return r}},io=class extends Li{constructor(e,t,n,i){super(e,t,n,i)}interpolate_(e,t,n,i){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=e*o,l=c-o,u=(n-t)/(i-t),h=1-u;for(let d=0;d!==o;++d)r[d]=a[l+d]*h+a[c+d]*u;return r}},Bc=class extends Li{constructor(e,t,n,i){super(e,t,n,i)}interpolate_(e){return this.copySampleValue_(e-1)}},zc=class extends Li{interpolate_(e,t,n,i){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=e*o,l=c-o,u=this.inTangents,h=this.outTangents;if(!u||!h){let p=(n-t)/(i-t),v=1-p;for(let g=0;g!==o;++g)r[g]=a[l+g]*v+a[c+g]*p;return r}let d=o*2,f=e-1;for(let p=0;p!==o;++p){let v=a[l+p],g=a[c+p],m=f*d+p*2,_=h[m],w=h[m+1],M=e*d+p*2,C=u[M],S=u[M+1],x=Cb(n,t,_,C,i);r[p]=bm(x,v,w,S,g)}return r}};function bm(s,e,t,n,i){let r=1-s;return r*r*r*e+3*r*r*s*t+3*r*s*s*n+s*s*s*i}function Rb(s,e,t,n,i){let r=1-s;return 3*r*r*(t-e)+6*r*s*(n-t)+3*s*s*(i-n)}function Cb(s,e,t,n,i){let r=(s-e)/(i-e);for(let a=0;a<8;a++){let o=bm(r,e,t,n,i)-s;if(Math.abs(o)<1e-10)break;let c=Rb(r,e,t,n,i);if(Math.abs(c)<1e-10)break;r=Math.max(0,Math.min(1,r-o/c))}return r}var Un=class{constructor(e,t,n,i){if(e===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(t===void 0||t.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+e);this.name=e,this.times=Ms(t,this.TimeBufferType),this.values=Ms(n,this.ValueBufferType),this.setInterpolation(i||this.DefaultInterpolation)}static toJSON(e){let t=e.constructor,n;if(t.toJSON!==this.toJSON)n=t.toJSON(e);else{n={name:e.name,times:Ms(e.times,Array),values:Ms(e.values,Array)};let i=e.getInterpolation();i!==e.DefaultInterpolation&&(n.interpolation=i),La(e.settings)&&(n.settings={inTangents:Ms(e.settings.inTangents,Array),outTangents:Ms(e.settings.outTangents,Array)})}return n.type=e.ValueTypeName,n}InterpolantFactoryMethodDiscrete(e){return new Bc(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodLinear(e){return new io(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodSmooth(e){return new Oc(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodBezier(e){let t=new zc(this.times,this.values,this.getValueSize(),e);return this.settings&&(t.inTangents=this.settings.inTangents,t.outTangents=this.settings.outTangents),t}setInterpolation(e){let t;switch(e){case Ks:t=this.InterpolantFactoryMethodDiscrete;break;case js:t=this.InterpolantFactoryMethodLinear;break;case gc:t=this.InterpolantFactoryMethodSmooth;break;case ih:t=this.InterpolantFactoryMethodBezier;break}if(t===void 0){let n="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(e!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(n);return Je("KeyframeTrack:",n),this}return this.createInterpolant=t,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return Ks;case this.InterpolantFactoryMethodLinear:return js;case this.InterpolantFactoryMethodSmooth:return gc;case this.InterpolantFactoryMethodBezier:return ih}}getValueSize(){return this.values.length/this.times.length}shift(e){if(e!==0){let t=this.times;for(let n=0,i=t.length;n!==i;++n)t[n]+=e;La(this.settings)&&(vp(this.settings.inTangents,e),vp(this.settings.outTangents,e))}return this}scale(e){if(e!==1){let t=this.times;for(let n=0,i=t.length;n!==i;++n)t[n]*=e;La(this.settings)&&(_p(this.settings.inTangents,e),_p(this.settings.outTangents,e))}return this}trim(e,t){let n=this.times,i=n.length,r=0,a=i-1;for(;r!==i&&n[r]<e;)++r;for(;a!==-1&&n[a]>t;)--a;if(++a,r!==0||a!==i){r>=a&&(a=Math.max(a,1),r=a-1);let o=this.getValueSize();this.times=n.slice(r,a),this.values=this.values.slice(r*o,a*o)}return this}validate(){let e=!0,t=this.getValueSize();t-Math.floor(t)!==0&&(nt("KeyframeTrack: Invalid value size in track.",this),e=!1);let n=this.times,i=this.values,r=n.length;r===0&&(nt("KeyframeTrack: Track is empty.",this),e=!1);let a=null;for(let o=0;o!==r;o++){let c=n[o];if(typeof c=="number"&&isNaN(c)){nt("KeyframeTrack: Time is not a valid number.",this,o,c),e=!1;break}if(a!==null&&a>c){nt("KeyframeTrack: Out of order keys.",this,o,c,a),e=!1;break}a=c}if(i!==void 0&&f0(i))for(let o=0,c=i.length;o!==c;++o){let l=i[o];if(isNaN(l)){nt("KeyframeTrack: Value is not a valid number.",this,o,l),e=!1;break}}return e}optimize(){let e=this.times.slice(),t=this.values.slice(),n=this.getValueSize(),i=this.getInterpolation()===gc,r=e.length-1,a=1;for(let o=1;o<r;++o){let c=!1,l=e[o],u=e[o+1];if(l!==u&&(o!==1||l!==e[0]))if(i)c=!0;else{let h=o*n,d=h-n,f=h+n;for(let p=0;p!==n;++p){let v=t[h+p];if(v!==t[d+p]||v!==t[f+p]){c=!0;break}}}if(c){if(o!==a){e[a]=e[o];let h=o*n,d=a*n;for(let f=0;f!==n;++f)t[d+f]=t[h+f]}++a}}if(r>0){e[a]=e[r];for(let o=r*n,c=a*n,l=0;l!==n;++l)t[c+l]=t[o+l];++a}return a!==e.length?(this.times=e.slice(0,a),this.values=t.slice(0,a*n)):(this.times=e,this.values=t),this}clone(){let e=this.times.slice(),t=this.values.slice(),n=this.constructor,i=new n(this.name,e,t);return i.createInterpolant=this.createInterpolant,La(this.settings)&&(i.settings={inTangents:this.settings.inTangents.slice(),outTangents:this.settings.outTangents.slice()}),i}};function vp(s,e){for(let t=0,n=s.length;t!==n;t+=2)s[t]+=e}function _p(s,e){for(let t=0,n=s.length;t!==n;t+=2)s[t]*=e}Un.prototype.ValueTypeName="";Un.prototype.TimeBufferType=Float32Array;Un.prototype.ValueBufferType=Float32Array;Un.prototype.DefaultInterpolation=js;var Qi=class extends Un{constructor(e,t,n){super(e,t,n)}};Qi.prototype.ValueTypeName="bool";Qi.prototype.ValueBufferType=Array;Qi.prototype.DefaultInterpolation=Ks;Qi.prototype.InterpolantFactoryMethodLinear=void 0;Qi.prototype.InterpolantFactoryMethodSmooth=void 0;var so=class extends Un{constructor(e,t,n,i){super(e,t,n,i)}};so.prototype.ValueTypeName="color";var es=class extends Un{constructor(e,t,n,i){super(e,t,n,i)}};es.prototype.ValueTypeName="number";var Gc=class extends Li{constructor(e,t,n,i){super(e,t,n,i)}interpolate_(e,t,n,i){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=(n-t)/(i-t),l=e*o;for(let u=l+o;l!==u;l+=4)un.slerpFlat(r,0,a,l-o,a,l,c);return r}},ts=class extends Un{constructor(e,t,n,i){super(e,t,n,i)}InterpolantFactoryMethodLinear(e){return new Gc(this.times,this.values,this.getValueSize(),e)}};ts.prototype.ValueTypeName="quaternion";ts.prototype.InterpolantFactoryMethodSmooth=void 0;var ns=class extends Un{constructor(e,t,n){super(e,t,n)}};ns.prototype.ValueTypeName="string";ns.prototype.ValueBufferType=Array;ns.prototype.DefaultInterpolation=Ks;ns.prototype.InterpolantFactoryMethodLinear=void 0;ns.prototype.InterpolantFactoryMethodSmooth=void 0;var Ts=class extends Un{constructor(e,t,n,i){super(e,t,n,i)}};Ts.prototype.ValueTypeName="vector";var tr=class{constructor(e="",t=-1,n=[],i=Fl){this.name=e,this.tracks=n,this.duration=t,this.blendMode=i,this.uuid=Si(),this.userData={},this.duration<0&&this.resetDuration()}static parse(e){let t=[],n=e.tracks,i=1/(e.fps||1);for(let a=0,o=n.length;a!==o;++a)t.push(Lb(n[a]).scale(i));let r=new this(e.name,e.duration,t,e.blendMode);return r.uuid=e.uuid,r.userData=JSON.parse(e.userData||"{}"),r}static toJSON(e){let t=[],n=e.tracks,i={name:e.name,duration:e.duration,tracks:t,uuid:e.uuid,blendMode:e.blendMode,userData:JSON.stringify(e.userData)};for(let r=0,a=n.length;r!==a;++r)t.push(Un.toJSON(n[r]));return i}static CreateFromMorphTargetSequence(e,t,n,i){let r=t.length,a=[];for(let o=0;o<r;o++){let c=[],l=[];c.push((o+r-1)%r,o,(o+1)%r),l.push(0,1,0);let u=Tb(c);c=xp(c,1,u),l=xp(l,1,u),!i&&c[0]===0&&(c.push(r),l.push(l[0])),a.push(new es(".morphTargetInfluences["+t[o].name+"]",c,l).scale(1/n))}return new this(e,-1,a)}static findByName(e,t){let n=e;if(!Array.isArray(e)){let i=e;n=i.geometry&&i.geometry.animations||i.animations}for(let i=0;i<n.length;i++)if(n[i].name===t)return n[i];return null}static CreateClipsFromMorphTargetSequences(e,t,n){let i={},r=/^([\w-]*?)([\d]+)$/;for(let o=0,c=e.length;o<c;o++){let l=e[o],u=l.name.match(r);if(u&&u.length>1){let h=u[1],d=i[h];d||(i[h]=d=[]),d.push(l)}}let a=[];for(let o in i)a.push(this.CreateFromMorphTargetSequence(o,i[o],t,n));return a}resetDuration(){let e=this.tracks,t=0;for(let n=0,i=e.length;n!==i;++n){let r=this.tracks[n];t=Math.max(t,r.times[r.times.length-1])}return this.duration=t,this}trim(){for(let e=0;e<this.tracks.length;e++)this.tracks[e].trim(0,this.duration);return this}validate(){let e=!0;for(let t=0;t<this.tracks.length;t++)e=e&&this.tracks[t].validate();return e}optimize(){for(let e=0;e<this.tracks.length;e++)this.tracks[e].optimize();return this}clone(){let e=[];for(let n=0;n<this.tracks.length;n++)e.push(this.tracks[n].clone());let t=new this.constructor(this.name,this.duration,e,this.blendMode);return t.userData=JSON.parse(JSON.stringify(this.userData)),t}toJSON(){return this.constructor.toJSON(this)}};function Pb(s){switch(s.toLowerCase()){case"scalar":case"double":case"float":case"number":case"integer":return es;case"vector":case"vector2":case"vector3":case"vector4":return Ts;case"color":return so;case"quaternion":return ts;case"bool":case"boolean":return Qi;case"string":return ns}throw new Error("THREE.KeyframeTrack: Unsupported typeName: "+s)}function Lb(s){if(s.type===void 0)throw new Error("THREE.KeyframeTrack: track type undefined, can not parse");let e=Pb(s.type);if(s.times===void 0){let n=[],i=[];Ab(s.keys,n,i,"value"),s.times=n,s.values=i}let t;return e.parse!==void 0?t=e.parse(s):t=new e(s.name,s.times,s.values,s.interpolation),La(s.settings)&&(t.settings={inTangents:Ms(s.settings.inTangents,Float32Array),outTangents:Ms(s.settings.outTangents,Float32Array)}),t}var Ci={enabled:!1,files:{},add:function(s,e){this.enabled!==!1&&(yp(s)||(this.files[s]=e))},get:function(s){if(this.enabled!==!1&&!yp(s))return this.files[s]},remove:function(s){delete this.files[s]},clear:function(){this.files={}}};function yp(s){try{let e=s.slice(s.indexOf(":")+1);return new URL(e).protocol==="blob:"}catch{return!1}}var Hc=class{constructor(e,t,n){let i=this,r=!1,a=0,o=0,c,l=[];this.onStart=void 0,this.onLoad=e,this.onProgress=t,this.onError=n,this._abortController=null,this.itemStart=function(u){o++,r===!1&&i.onStart!==void 0&&i.onStart(u,a,o),r=!0},this.itemEnd=function(u){a++,i.onProgress!==void 0&&i.onProgress(u,a,o),a===o&&(r=!1,i.onLoad!==void 0&&i.onLoad())},this.itemError=function(u){i.onError!==void 0&&i.onError(u)},this.resolveURL=function(u){return u=u.normalize("NFC"),c?c(u):u},this.setURLModifier=function(u){return c=u,this},this.addHandler=function(u,h){return l.push(u,h),this},this.removeHandler=function(u){let h=l.indexOf(u);return h!==-1&&l.splice(h,2),this},this.getHandler=function(u){for(let h=0,d=l.length;h<d;h+=2){let f=l[h],p=l[h+1];if(f.global&&(f.lastIndex=0),f.test(u))return p}return null},this.abort=function(){return this.abortController.abort(),this._abortController=null,this}}get abortController(){return this._abortController||(this._abortController=new AbortController),this._abortController}},xm=new Hc,Ii=class{constructor(e){this.manager=e!==void 0?e:xm,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={},this.priority="auto",this.cache="default",typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}load(){}loadAsync(e,t){let n=this;return new Promise(function(i,r){n.load(e,i,t,r)})}parse(){}setCrossOrigin(e){return this.crossOrigin=e,this}setWithCredentials(e){return this.withCredentials=e,this}setPath(e){return this.path=e,this}setResourcePath(e){return this.resourcePath=e,this}setRequestHeader(e){return this.requestHeader=e,this}setPriority(e){return this.priority=e,this}setCache(e){return this.cache=e,this}abort(){return this}};Ii.DEFAULT_MATERIAL_NAME="__DEFAULT";var Ki={},lh=class extends Error{constructor(e,t){super(e),this.response=t}},Jr=class extends Ii{constructor(e){super(e),this.mimeType="",this.responseType="",this._abortController=new AbortController}load(e,t,n,i){e===void 0&&(e=""),this.path!==void 0&&(e=this.path+e),e=this.manager.resolveURL(e);let r=Ci.get(`file:${e}`);if(r!==void 0){this.manager.itemStart(e),setTimeout(()=>{t&&t(r),this.manager.itemEnd(e)},0);return}if(Ki[e]!==void 0){Ki[e].push({onLoad:t,onProgress:n,onError:i});return}Ki[e]=[],Ki[e].push({onLoad:t,onProgress:n,onError:i});let a=new Request(e,{headers:new Headers(this.requestHeader),credentials:this.withCredentials?"include":"same-origin",priority:this.priority,cache:this.cache,signal:typeof AbortSignal.any=="function"?AbortSignal.any([this._abortController.signal,this.manager.abortController.signal]):this._abortController.signal}),o=this.mimeType,c=this.responseType;fetch(a).then(l=>{if(l.status===200||l.status===0){if(l.status===0&&Je("FileLoader: HTTP Status 0 received."),typeof ReadableStream>"u"||l.body===void 0||l.body.getReader===void 0)return l;let u=Ki[e],h=l.body.getReader(),d=l.headers.get("X-File-Size")||l.headers.get("Content-Length"),f=d?parseInt(d):0,p=f!==0,v=0,g=new ReadableStream({start(m){_();function _(){h.read().then(({done:w,value:M})=>{if(w)m.close();else{v+=M.byteLength;let C=new ProgressEvent("progress",{lengthComputable:p,loaded:v,total:f});for(let S=0,x=u.length;S<x;S++){let y=u[S];y.onProgress&&y.onProgress(C)}m.enqueue(M),_()}},w=>{m.error(w)})}}});return new Response(g)}else throw new lh(`fetch for "${l.url}" responded with ${l.status}: ${l.statusText}`,l)}).then(l=>{switch(c){case"arraybuffer":return l.arrayBuffer();case"blob":return l.blob();case"document":return l.text().then(u=>new DOMParser().parseFromString(u,o));case"json":return l.json();default:if(o==="")return l.text();{let h=/charset="?([^;"\s]*)"?/i.exec(o),d=h&&h[1]?h[1].toLowerCase():void 0,f=new TextDecoder(d);return l.arrayBuffer().then(p=>f.decode(p))}}}).then(l=>{Ci.add(`file:${e}`,l);let u=Ki[e];delete Ki[e];for(let h=0,d=u.length;h<d;h++){let f=u[h];f.onLoad&&f.onLoad(l)}}).catch(l=>{let u=Ki[e];if(u===void 0)throw this.manager.itemError(e),l;delete Ki[e];for(let h=0,d=u.length;h<d;h++){let f=u[h];f.onError&&f.onError(l)}this.manager.itemError(e)}).finally(()=>{this.manager.itemEnd(e)}),this.manager.itemStart(e)}setResponseType(e){return this.responseType=e,this}setMimeType(e){return this.mimeType=e,this}abort(){return this._abortController.abort(),this._abortController=new AbortController,this}};var Rr=new WeakMap,Vc=class extends Ii{constructor(e){super(e)}load(e,t,n,i){this.path!==void 0&&(e=this.path+e),e=this.manager.resolveURL(e);let r=this,a=Ci.get(`image:${e}`);if(a!==void 0){if(a.complete===!0)r.manager.itemStart(e),setTimeout(function(){t&&t(a),r.manager.itemEnd(e)},0);else{let h=Rr.get(a);h===void 0&&(h=[],Rr.set(a,h)),h.push({onLoad:t,onError:i})}return a}let o=Fr("img");function c(){u(),t&&t(this);let h=Rr.get(this)||[];for(let d=0;d<h.length;d++){let f=h[d];f.onLoad&&f.onLoad(this)}Rr.delete(this),r.manager.itemEnd(e)}function l(h){u(),i&&i(h),Ci.remove(`image:${e}`);let d=Rr.get(this)||[];for(let f=0;f<d.length;f++){let p=d[f];p.onError&&p.onError(h)}Rr.delete(this),r.manager.itemError(e),r.manager.itemEnd(e)}function u(){o.removeEventListener("load",c,!1),o.removeEventListener("error",l,!1)}return o.addEventListener("load",c,!1),o.addEventListener("error",l,!1),e.slice(0,5)!=="data:"&&this.crossOrigin!==void 0&&(o.crossOrigin=this.crossOrigin),Ci.add(`image:${e}`,o),r.manager.itemStart(e),o.fetchPriority=this.priority,o.src=e,o}};var ti=class extends Ii{constructor(e){super(e)}load(e,t,n,i){let r=new hn,a=new Vc(this.manager);return a.setPriority(this.priority),a.setCache(this.cache),a.setCrossOrigin(this.crossOrigin),a.setPath(this.path),a.load(e,function(o){r.image=o,r.needsUpdate=!0,t!==void 0&&t(r)},n,i),r}},As=class extends Ot{static registerNode(e){this.prototype._lightNode=e}constructor(e,t=1){super(),this.isLight=!0,this.type="Light",this.color=new Ve(e),this.intensity=t}copy(e,t){return super.copy(e,t),this.color.copy(e.color),this.intensity=e.intensity,this}toJSON(e){let t=super.toJSON(e);return t.object.color=this.color.getHex(),t.object.intensity=this.intensity,t}};var eh=new $e,Mp=new q,Sp=new q,Rs=class{constructor(e){this.camera=e,this.intensity=1,this.bias=0,this.biasNode=null,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new _e(512,512),this.mapType=gn,this.map=null,this.mapPass=null,this.matrix=new $e,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new Pi,this._frameExtents=new _e(1,1),this._viewportCount=1,this._viewports=[new tt(0,0,1,1)]}getViewportCount(){return this._viewportCount}getCamera(){return this.camera}getFrustum(){return this._frustum}updateMatrices(e){let t=this.camera;Mp.setFromMatrixPosition(e.matrixWorld),t.position.copy(Mp),Sp.setFromMatrixPosition(e.target.matrixWorld),t.lookAt(Sp),t.updateMatrixWorld(),this._updateMatrix(t,this.matrix,this._frustum)}_updateMatrix(e,t,n,i){eh.multiplyMatrices(e.projectionMatrix,e.matrixWorldInverse),n.setFromProjectionMatrix(eh,e.coordinateSystem,e.reversedDepth);let r=this._frameExtents,a=i?i.z/r.x:1,o=i?i.w/r.y:1,c=i?i.x/r.x:0,l=i?i.y/r.y:0;e.coordinateSystem===ws||e.reversedDepth?t.set(.5*a,0,0,.5*a+c,0,.5*o,0,.5*o+l,0,0,1,0,0,0,0,1):t.set(.5*a,0,0,.5*a+c,0,.5*o,0,.5*o+l,0,0,.5,.5,0,0,0,1),t.multiply(eh)}getViewport(e){return this._viewports[e]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(e){return this.camera=e.camera.clone(),this.intensity=e.intensity,this.bias=e.bias,this.radius=e.radius,this.autoUpdate=e.autoUpdate,this.needsUpdate=e.needsUpdate,this.normalBias=e.normalBias,this.blurSamples=e.blurSamples,this.mapSize.copy(e.mapSize),this.mapType=e.mapType,this.biasNode=e.biasNode,this}clone(){return new this.constructor().copy(this)}toJSON(){let e={};return e.intensity=this.intensity,e.bias=this.bias,e.normalBias=this.normalBias,e.radius=this.radius,e.blurSamples=this.blurSamples,e.mapSize=this.mapSize.toArray(),e.mapType=this.mapType,e.camera=this.camera.toJSON(!1).object,delete e.camera.matrix,e}},pc=new q,mc=new un,Ri=new q,ro=class extends Ot{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new $e,this.projectionMatrix=new $e,this.projectionMatrixInverse=new $e,this.coordinateSystem=Zn,this._reversedDepth=!1}get reversedDepth(){return this._reversedDepth}copy(e,t){return super.copy(e,t),this.matrixWorldInverse.copy(e.matrixWorldInverse),this.projectionMatrix.copy(e.projectionMatrix),this.projectionMatrixInverse.copy(e.projectionMatrixInverse),this.coordinateSystem=e.coordinateSystem,this}getWorldDirection(e){return super.getWorldDirection(e).negate()}updateMatrixWorld(e){super.updateMatrixWorld(e),this.matrixWorld.decompose(pc,mc,Ri),Ri.x===1&&Ri.y===1&&Ri.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(pc,mc,Ri.set(1,1,1)).invert()}updateWorldMatrix(e,t,n=!1){super.updateWorldMatrix(e,t,n),this.matrixWorld.decompose(pc,mc,Ri),Ri.x===1&&Ri.y===1&&Ri.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(pc,mc,Ri.set(1,1,1)).invert()}clone(){return new this.constructor().copy(this)}},ys=new q,wp=new _e,Ep=new _e,Zt=class extends ro{constructor(e=50,t=1,n=.1,i=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=e,this.zoom=1,this.near=n,this.far=i,this.focus=10,this.aspect=t,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.fov=e.fov,this.zoom=e.zoom,this.near=e.near,this.far=e.far,this.focus=e.focus,this.aspect=e.aspect,this.view=e.view===null?null:Object.assign({},e.view),this.filmGauge=e.filmGauge,this.filmOffset=e.filmOffset,this}setFocalLength(e){let t=.5*this.getFilmHeight()/e;this.fov=Ys*2*Math.atan(t),this.updateProjectionMatrix()}getFocalLength(){let e=Math.tan(Ia*.5*this.fov);return .5*this.getFilmHeight()/e}getEffectiveFOV(){return Ys*2*Math.atan(Math.tan(Ia*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}getViewBounds(e,t,n){ys.set(-1,-1,.5).applyMatrix4(this.projectionMatrixInverse),t.set(ys.x,ys.y).multiplyScalar(-e/ys.z),ys.set(1,1,.5).applyMatrix4(this.projectionMatrixInverse),n.set(ys.x,ys.y).multiplyScalar(-e/ys.z)}getViewSize(e,t){return this.getViewBounds(e,wp,Ep),t.subVectors(Ep,wp)}setViewOffset(e,t,n,i,r,a){this.aspect=e/t,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=n,this.view.offsetY=i,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=this.near,t=e*Math.tan(Ia*.5*this.fov)/this.zoom,n=2*t,i=this.aspect*n,r=-.5*i,a=this.view;if(this.view!==null&&this.view.enabled){let c=a.fullWidth,l=a.fullHeight;r+=a.offsetX*i/c,t-=a.offsetY*n/l,i*=a.width/c,n*=a.height/l}let o=this.filmOffset;o!==0&&(r+=e*o/this.getFilmWidth()),this.projectionMatrix.makePerspective(r,r+i,t,t-n,e,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.fov=this.fov,t.object.zoom=this.zoom,t.object.near=this.near,t.object.far=this.far,t.object.focus=this.focus,t.object.aspect=this.aspect,this.view!==null&&(t.object.view=Object.assign({},this.view)),t.object.filmGauge=this.filmGauge,t.object.filmOffset=this.filmOffset,t}},uh=class extends Rs{constructor(){super(new Zt(50,1,.5,500)),this.isSpotLightShadow=!0,this.focus=1,this.aspect=1}updateMatrices(e){let t=this.camera,n=Ys*2*e.angle*this.focus,i=this.mapSize.width/this.mapSize.height*this.aspect,r=e.distance||t.far;(n!==t.fov||i!==t.aspect||r!==t.far)&&(t.fov=n,t.aspect=i,t.far=r,t.updateProjectionMatrix()),super.updateMatrices(e)}copy(e){return super.copy(e),this.focus=e.focus,this.aspect=e.aspect,this}toJSON(){let e=super.toJSON();return e.focus=this.focus,e.aspect=this.aspect,e}},ao=class extends As{constructor(e,t,n=0,i=Math.PI/3,r=0,a=2){super(e,t),this.isSpotLight=!0,this.type="SpotLight",this.position.copy(Ot.DEFAULT_UP),this.updateMatrix(),this.target=new Ot,this.distance=n,this.angle=i,this.penumbra=r,this.decay=a,this.map=null,this.shadow=new uh}get power(){return this.intensity*Math.PI}set power(e){this.intensity=e/Math.PI}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.distance=e.distance,this.angle=e.angle,this.penumbra=e.penumbra,this.decay=e.decay,this.target=e.target.clone(),this.map=e.map,this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.distance=this.distance,t.object.angle=this.angle,t.object.decay=this.decay,t.object.penumbra=this.penumbra,t.object.target=this.target.uuid,this.map&&this.map.isTexture&&(t.object.map=this.map.toJSON(e).uuid),t.object.shadow=this.shadow.toJSON(),t}},hh=class extends Rs{constructor(){super(new Zt(90,1,.5,500)),this.isPointLightShadow=!0}},oo=class extends As{constructor(e,t,n=0,i=2){super(e,t),this.isPointLight=!0,this.type="PointLight",this.distance=n,this.decay=i,this.shadow=new hh}get power(){return this.intensity*4*Math.PI}set power(e){this.intensity=e/(4*Math.PI)}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.distance=e.distance,this.decay=e.decay,this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.distance=this.distance,t.object.decay=this.decay,t.object.shadow=this.shadow.toJSON(),t}},ni=class extends ro{constructor(e=-1,t=1,n=1,i=-1,r=.1,a=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=e,this.right=t,this.top=n,this.bottom=i,this.near=r,this.far=a,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.left=e.left,this.right=e.right,this.top=e.top,this.bottom=e.bottom,this.near=e.near,this.far=e.far,this.zoom=e.zoom,this.view=e.view===null?null:Object.assign({},e.view),this}setViewOffset(e,t,n,i,r,a){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=n,this.view.offsetY=i,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=(this.right-this.left)/(2*this.zoom),t=(this.top-this.bottom)/(2*this.zoom),n=(this.right+this.left)/2,i=(this.top+this.bottom)/2,r=n-e,a=n+e,o=i+t,c=i-t;if(this.view!==null&&this.view.enabled){let l=(this.right-this.left)/this.view.fullWidth/this.zoom,u=(this.top-this.bottom)/this.view.fullHeight/this.zoom;r+=l*this.view.offsetX,a=r+l*this.view.width,o-=u*this.view.offsetY,c=o-u*this.view.height}this.projectionMatrix.makeOrthographic(r,a,o,c,this.near,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.zoom=this.zoom,t.object.left=this.left,t.object.right=this.right,t.object.top=this.top,t.object.bottom=this.bottom,t.object.near=this.near,t.object.far=this.far,this.view!==null&&(t.object.view=Object.assign({},this.view)),t}},dh=class extends Rs{constructor(){super(new ni(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},co=class extends As{constructor(e,t){super(e,t),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy(Ot.DEFAULT_UP),this.updateMatrix(),this.target=new Ot,this.shadow=new dh}dispose(){super.dispose(),this.shadow.dispose()}copy(e){return super.copy(e),this.target=e.target.clone(),this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.shadow=this.shadow.toJSON(),t.object.target=this.target.uuid,t}};var is=class{static extractUrlBase(e){let t=e.lastIndexOf("/");return t===-1?"./":e.slice(0,t+1)}static resolveURL(e,t){return typeof e!="string"||e===""?"":(/^https?:\/\//i.test(t)&&/^\//.test(e)&&(t=t.replace(/(^https?:\/\/[^\/]+).*/i,"$1")),/^(https?:)?\/\//i.test(e)||/^data:.*,.*$/i.test(e)||/^blob:.*$/i.test(e)?e:t+e)}},lo=class extends Ft{constructor(){super(),this.isInstancedBufferGeometry=!0,this.type="InstancedBufferGeometry",this.instanceCount=1/0}copy(e){return super.copy(e),this.instanceCount=e.instanceCount,this}toJSON(){let e=super.toJSON();return e.instanceCount=this.instanceCount,e.isInstancedBufferGeometry=!0,e}};var th=new WeakMap,uo=class extends Ii{constructor(e){super(e),this.isImageBitmapLoader=!0,typeof createImageBitmap>"u"&&Je("ImageBitmapLoader: createImageBitmap() not supported."),typeof fetch>"u"&&Je("ImageBitmapLoader: fetch() not supported."),this.options={premultiplyAlpha:"none"},this._abortController=new AbortController}setOptions(e){return this.options=e,this}load(e,t,n,i){e===void 0&&(e=""),this.path!==void 0&&(e=this.path+e),e=this.manager.resolveURL(e);let r=this,a=Ci.get(`image-bitmap:${e}`);if(a!==void 0){if(r.manager.itemStart(e),a.then){a.then(l=>{th.has(a)===!0?(i&&i(th.get(a)),r.manager.itemError(e),r.manager.itemEnd(e)):(t&&t(l),r.manager.itemEnd(e))});return}setTimeout(function(){t&&t(a),r.manager.itemEnd(e)},0);return}let o={};o.credentials=this.withCredentials||this.crossOrigin!=="anonymous"?"include":"same-origin",o.headers=this.requestHeader,o.priority=this.priority,o.cache=this.cache,o.signal=typeof AbortSignal.any=="function"?AbortSignal.any([this._abortController.signal,this.manager.abortController.signal]):this._abortController.signal;let c=fetch(e,o).then(function(l){return l.blob()}).then(function(l){return createImageBitmap(l,Object.assign({},r.options,{colorSpaceConversion:"none"}))}).then(function(l){return Ci.add(`image-bitmap:${e}`,l),t&&t(l),r.manager.itemEnd(e),l}).catch(function(l){i&&i(l),th.set(c,l),Ci.remove(`image-bitmap:${e}`),r.manager.itemError(e),r.manager.itemEnd(e)});Ci.add(`image-bitmap:${e}`,c),r.manager.itemStart(e)}abort(){return this._abortController.abort(),this._abortController=new AbortController,this}};var Cr=-90,Pr=1,$r=class extends Ot{constructor(e,t,n){super(),this.type="CubeCamera",this.renderTarget=n,this.coordinateSystem=null,this.activeMipmapLevel=0;let i=new Zt(Cr,Pr,e,t);i.layers=this.layers,this.add(i);let r=new Zt(Cr,Pr,e,t);r.layers=this.layers,this.add(r);let a=new Zt(Cr,Pr,e,t);a.layers=this.layers,this.add(a);let o=new Zt(Cr,Pr,e,t);o.layers=this.layers,this.add(o);let c=new Zt(Cr,Pr,e,t);c.layers=this.layers,this.add(c);let l=new Zt(Cr,Pr,e,t);l.layers=this.layers,this.add(l)}updateCoordinateSystem(){let e=this.coordinateSystem,t=this.children.concat(),[n,i,r,a,o,c]=t;for(let l of t)this.remove(l);if(e===Zn)n.up.set(0,1,0),n.lookAt(1,0,0),i.up.set(0,1,0),i.lookAt(-1,0,0),r.up.set(0,0,-1),r.lookAt(0,1,0),a.up.set(0,0,1),a.lookAt(0,-1,0),o.up.set(0,1,0),o.lookAt(0,0,1),c.up.set(0,1,0),c.lookAt(0,0,-1);else if(e===ws)n.up.set(0,-1,0),n.lookAt(-1,0,0),i.up.set(0,-1,0),i.lookAt(1,0,0),r.up.set(0,0,1),r.lookAt(0,1,0),a.up.set(0,0,-1),a.lookAt(0,-1,0),o.up.set(0,-1,0),o.lookAt(0,0,1),c.up.set(0,-1,0),c.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+e);for(let l of t)this.add(l),l.updateMatrixWorld()}update(e,t){this.parent===null&&this.updateMatrixWorld();let{renderTarget:n,activeMipmapLevel:i}=this;this.coordinateSystem!==e.coordinateSystem&&(this.coordinateSystem=e.coordinateSystem,this.updateCoordinateSystem());let[r,a,o,c,l,u]=this.children,h=e.getRenderTarget(),d=e.getActiveCubeFace(),f=e.getActiveMipmapLevel(),p=e.xr.enabled;e.xr.enabled=!1;let v=n.texture.mipmapsAutoUpdate;n.texture.mipmapsAutoUpdate=!1;let g=!1;e.isWebGLRenderer===!0?g=e.state.buffers.depth.getReversed():g=e.reversedDepthBuffer,e.setRenderTarget(n,0,i),g&&e.autoClear===!1&&e.clearDepth(),e.render(t,r),e.setRenderTarget(n,1,i),g&&e.autoClear===!1&&e.clearDepth(),e.render(t,a),e.setRenderTarget(n,2,i),g&&e.autoClear===!1&&e.clearDepth(),e.render(t,o),e.setRenderTarget(n,3,i),g&&e.autoClear===!1&&e.clearDepth(),e.render(t,c),e.setRenderTarget(n,4,i),g&&e.autoClear===!1&&e.clearDepth(),e.render(t,l),n.texture.mipmapsAutoUpdate=v,e.setRenderTarget(n,5,i),g&&e.autoClear===!1&&e.clearDepth(),e.render(t,u),e.setRenderTarget(h,d,f),e.xr.enabled=p,n.texture.needsPMREMUpdate=!0}},Wc=class extends Zt{constructor(e=[]){super(),this.isArrayCamera=!0,this.isMultiViewCamera=!1,this.cameras=e,this.perCameraFrustumCulled=!1}};var qc=class{constructor(e,t,n){this.binding=e,this.valueSize=n;let i,r,a;switch(t){case"quaternion":i=this._slerp,r=this._slerpAdditive,a=this._setAdditiveIdentityQuaternion,this.buffer=new Float64Array(n*6),this._workIndex=5;break;case"string":case"bool":i=this._select,r=this._select,a=this._setAdditiveIdentityOther,this.buffer=new Array(n*5);break;default:i=this._lerp,r=this._lerpAdditive,a=this._setAdditiveIdentityNumeric,this.buffer=new Float64Array(n*5)}this._mixBufferRegion=i,this._mixBufferRegionAdditive=r,this._setIdentity=a,this._origIndex=3,this._addIndex=4,this.cumulativeWeight=0,this.cumulativeWeightAdditive=0,this.useCount=0,this.referenceCount=0}accumulate(e,t){let n=this.buffer,i=this.valueSize,r=e*i+i,a=this.cumulativeWeight;if(a===0){for(let o=0;o!==i;++o)n[r+o]=n[o];a=t}else{a+=t;let o=t/a;this._mixBufferRegion(n,r,0,o,i)}this.cumulativeWeight=a}accumulateAdditive(e){let t=this.buffer,n=this.valueSize,i=n*this._addIndex;this.cumulativeWeightAdditive===0&&this._setIdentity(),this._mixBufferRegionAdditive(t,i,0,e,n),this.cumulativeWeightAdditive+=e}apply(e){let t=this.valueSize,n=this.buffer,i=e*t+t,r=this.cumulativeWeight,a=this.cumulativeWeightAdditive,o=this.binding;if(this.cumulativeWeight=0,this.cumulativeWeightAdditive=0,r<1){let c=t*this._origIndex;this._mixBufferRegion(n,i,c,1-r,t)}a>0&&this._mixBufferRegionAdditive(n,i,this._addIndex*t,1,t);for(let c=t,l=t+t;c!==l;++c)if(n[c]!==n[c+t]){o.setValue(n,i);break}}saveOriginalState(){let e=this.binding,t=this.buffer,n=this.valueSize,i=n*this._origIndex;e.getValue(t,i);for(let r=n,a=i;r!==a;++r)t[r]=t[i+r%n];this._setIdentity(),this.cumulativeWeight=0,this.cumulativeWeightAdditive=0}restoreOriginalState(){let e=this.valueSize*3;this.binding.setValue(this.buffer,e)}_setAdditiveIdentityNumeric(){let e=this._addIndex*this.valueSize,t=e+this.valueSize;for(let n=e;n<t;n++)this.buffer[n]=0}_setAdditiveIdentityQuaternion(){this._setAdditiveIdentityNumeric(),this.buffer[this._addIndex*this.valueSize+3]=1}_setAdditiveIdentityOther(){let e=this._origIndex*this.valueSize,t=this._addIndex*this.valueSize;for(let n=0;n<this.valueSize;n++)this.buffer[t+n]=this.buffer[e+n]}_select(e,t,n,i,r){if(i>=.5)for(let a=0;a!==r;++a)e[t+a]=e[n+a]}_slerp(e,t,n,i){un.slerpFlat(e,t,e,t,e,n,i)}_slerpAdditive(e,t,n,i,r){let a=this._workIndex*r;un.multiplyQuaternionsFlat(e,a,e,t,e,n),un.slerpFlat(e,t,e,t,e,a,i)}_lerp(e,t,n,i,r){let a=1-i;for(let o=0;o!==r;++o){let c=t+o;e[c]=e[c]*a+e[n+o]*i}}_lerpAdditive(e,t,n,i,r){for(let a=0;a!==r;++a){let o=t+a;e[o]=e[o]+e[n+a]*i}}},Zh="\\[\\]\\.:\\/",Ib=new RegExp("["+Zh+"]","g"),Qh="[^"+Zh+"]",Db="[^"+Zh.replace("\\.","")+"]",Fb=/((?:WC+[\/:])*)/.source.replace("WC",Qh),Nb=/(WCOD+)?/.source.replace("WCOD",Db),kb=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",Qh),Ub=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",Qh),Ob=new RegExp("^"+Fb+Nb+kb+Ub+"$"),Bb=["material","materials","bones","map"],fh=class{constructor(e,t,n){let i=n||Lt.parseTrackName(t);this._targetGroup=e,this._bindings=e.subscribe_(t,i)}getValue(e,t){this.bind();let n=this._targetGroup.nCachedObjects_,i=this._bindings[n];i!==void 0&&i.getValue(e,t)}setValue(e,t){let n=this._bindings;for(let i=this._targetGroup.nCachedObjects_,r=n.length;i!==r;++i)n[i].setValue(e,t)}bind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,n=e.length;t!==n;++t)e[t].bind()}unbind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,n=e.length;t!==n;++t)e[t].unbind()}},Lt=class s{constructor(e,t,n){this.path=t,this.parsedPath=n||s.parseTrackName(t),this.node=s.findNode(e,this.parsedPath.nodeName),this.rootNode=e,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(e,t,n){return e&&e.isAnimationObjectGroup?new s.Composite(e,t,n):new s(e,t,n)}static sanitizeNodeName(e){return e.replace(/\s/g,"_").replace(Ib,"")}static parseTrackName(e){let t=Ob.exec(e);if(t===null)throw new Error("THREE.PropertyBinding: Cannot parse trackName: "+e);let n={nodeName:t[2],objectName:t[3],objectIndex:t[4],propertyName:t[5],propertyIndex:t[6]},i=n.nodeName&&n.nodeName.lastIndexOf(".");if(i!==void 0&&i!==-1){let r=n.nodeName.substring(i+1);Bb.indexOf(r)!==-1&&(n.nodeName=n.nodeName.substring(0,i),n.objectName=r)}if(n.propertyName===null||n.propertyName.length===0)throw new Error("THREE.PropertyBinding: can not parse propertyName from trackName: "+e);return n}static findNode(e,t){if(t===void 0||t===""||t==="."||t===-1||t===e.name||t===e.uuid)return e;if(e.skeleton){let n=e.skeleton.getBoneByName(t);if(n!==void 0)return n}if(e.children){let n=function(r){for(let a=0;a<r.length;a++){let o=r[a];if(o.name===t||o.uuid===t)return o;let c=n(o.children);if(c)return c}return null},i=n(e.children);if(i)return i}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(e,t){e[t]=this.targetObject[this.propertyName]}_getValue_array(e,t){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)e[t++]=n[i]}_getValue_arrayElement(e,t){e[t]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(e,t){this.resolvedProperty.toArray(e,t)}_setValue_direct(e,t){this.targetObject[this.propertyName]=e[t]}_setValue_direct_setNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(e,t){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)n[i]=e[t++]}_setValue_array_setNeedsUpdate(e,t){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)n[i]=e[t++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(e,t){let n=this.resolvedProperty;for(let i=0,r=n.length;i!==r;++i)n[i]=e[t++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(e,t){this.resolvedProperty[this.propertyIndex]=e[t]}_setValue_arrayElement_setNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(e,t){this.resolvedProperty.fromArray(e,t)}_setValue_fromArray_setNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(e,t){this.bind(),this.getValue(e,t)}_setValue_unbound(e,t){this.bind(),this.setValue(e,t)}bind(){let e=this.node,t=this.parsedPath,n=t.objectName,i=t.propertyName,r=t.propertyIndex;if(e||(e=s.findNode(this.rootNode,t.nodeName),this.node=e),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!e){Je("PropertyBinding: No target node found for track: "+this.path+".");return}if(n){let l=t.objectIndex;switch(n){case"materials":if(!e.material){nt("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.materials){nt("PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}e=e.material.materials;break;case"bones":if(!e.skeleton){nt("PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}e=e.skeleton.bones;for(let u=0;u<e.length;u++)if(e[u].name===l){l=u;break}break;case"map":if("map"in e){e=e.map;break}if(!e.material){nt("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.map){nt("PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}e=e.material.map;break;default:if(e[n]===void 0){nt("PropertyBinding: Can not bind to objectName of node undefined.",this);return}e=e[n]}if(l!==void 0){if(e[l]===void 0){nt("PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,e);return}e=e[l]}}let a=e[i];if(a===void 0){let l=t.nodeName;nt("PropertyBinding: Trying to update property for track: "+l+"."+i+" but it wasn't found.",e);return}let o=this.Versioning.None;this.targetObject=e,e.isMaterial===!0?o=this.Versioning.NeedsUpdate:e.isObject3D===!0&&(o=this.Versioning.MatrixWorldNeedsUpdate);let c=this.BindingType.Direct;if(r!==void 0){if(i==="morphTargetInfluences"){if(!e.geometry){nt("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!e.geometry.morphAttributes){nt("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}e.morphTargetDictionary[r]!==void 0&&(r=e.morphTargetDictionary[r])}c=this.BindingType.ArrayElement,this.resolvedProperty=a,this.propertyIndex=r}else a.fromArray!==void 0&&a.toArray!==void 0?(c=this.BindingType.HasFromToArray,this.resolvedProperty=a):Array.isArray(a)?(c=this.BindingType.EntireArray,this.resolvedProperty=a):this.propertyName=i;this.getValue=this.GetterByBindingType[c],this.setValue=this.SetterByBindingTypeAndVersioning[c][o]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};Lt.Composite=fh;Lt.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};Lt.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};Lt.prototype.GetterByBindingType=[Lt.prototype._getValue_direct,Lt.prototype._getValue_array,Lt.prototype._getValue_arrayElement,Lt.prototype._getValue_toArray];Lt.prototype.SetterByBindingTypeAndVersioning=[[Lt.prototype._setValue_direct,Lt.prototype._setValue_direct_setNeedsUpdate,Lt.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[Lt.prototype._setValue_array,Lt.prototype._setValue_array_setNeedsUpdate,Lt.prototype._setValue_array_setMatrixWorldNeedsUpdate],[Lt.prototype._setValue_arrayElement,Lt.prototype._setValue_arrayElement_setNeedsUpdate,Lt.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[Lt.prototype._setValue_fromArray,Lt.prototype._setValue_fromArray_setNeedsUpdate,Lt.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var Xc=class{constructor(e,t,n=null,i=t.blendMode){this._mixer=e,this._clip=t,this._localRoot=n,this.blendMode=i;let r=t.tracks,a=r.length,o=new Array(a),c={endingStart:Ws,endingEnd:Ws};for(let l=0;l!==a;++l){let u=r[l].createInterpolant(null);o[l]=u,u.settings=c}this._interpolantSettings=c,this._interpolants=o,this._propertyBindings=new Array(a),this._cacheIndex=null,this._byClipCacheIndex=null,this._timeScaleInterpolant=null,this._restoreTimeScale=null,this._weightInterpolant=null,this.loop=Zp,this._loopCount=-1,this._startTime=null,this.time=0,this.timeScale=1,this._effectiveTimeScale=1,this.weight=1,this._effectiveWeight=1,this.repetitions=1/0,this.paused=!1,this.enabled=!0,this.clampWhenFinished=!1,this.zeroSlopeAtStart=!0,this.zeroSlopeAtEnd=!0}play(){return this._mixer._activateAction(this),this}stop(){return this._mixer._deactivateAction(this),this.reset()}reset(){return this.paused=!1,this.enabled=!0,this.time=0,this._loopCount=-1,this._startTime=null,this.stopFading().stopWarping()}isRunning(){return this.enabled&&!this.paused&&this.timeScale!==0&&this._startTime===null&&this._mixer._isActiveAction(this)}isScheduled(){return this._mixer._isActiveAction(this)}startAt(e){return this._startTime=e,this}setLoop(e,t){return this.loop=e,this.repetitions=t,this}setEffectiveWeight(e){return this.weight=e,this._effectiveWeight=this.enabled?e:0,this.stopFading()}getEffectiveWeight(){return this._effectiveWeight}fadeIn(e){return this._scheduleFading(e,0,1)}fadeOut(e){return this._scheduleFading(e,1,0)}crossFadeFrom(e,t,n=!1){if(e.fadeOut(t),this.fadeIn(t),n===!0){let i=this._clip.duration,r=e._clip.duration,a=r/i,o=i/r;e._restoreTimeScale=e.timeScale,this._restoreTimeScale=this.timeScale,e.warp(1,a,t),this.warp(o,1,t)}return this}crossFadeTo(e,t,n=!1){return e.crossFadeFrom(this,t,n)}stopFading(){let e=this._weightInterpolant;return e!==null&&(this._weightInterpolant=null,this._mixer._takeBackControlInterpolant(e)),this}setEffectiveTimeScale(e){return this.timeScale=e,this._effectiveTimeScale=this.paused?0:e,this.stopWarping()}getEffectiveTimeScale(){return this._effectiveTimeScale}setDuration(e){return this.timeScale=this._clip.duration/e,this.stopWarping()}syncWith(e){return this.time=e.time,this.timeScale=e.timeScale,this.stopWarping()}halt(e){return this.warp(this._effectiveTimeScale,0,e)}warp(e,t,n){let i=this._mixer,r=i.time,a=this.timeScale,o=this._timeScaleInterpolant;o===null&&(o=i._lendControlInterpolant(),this._timeScaleInterpolant=o);let c=o.parameterPositions,l=o.sampleValues;return c[0]=r,c[1]=r+n,l[0]=e/a,l[1]=t/a,this}stopWarping(){let e=this._timeScaleInterpolant;return e!==null&&(this._timeScaleInterpolant=null,this._mixer._takeBackControlInterpolant(e)),this._restoreTimeScale=null,this}getMixer(){return this._mixer}getClip(){return this._clip}getRoot(){return this._localRoot||this._mixer._root}_update(e,t,n,i){if(!this.enabled){this._updateWeight(e);return}let r=this._startTime;if(r!==null){let c=(e-r)*n;c<0||n===0?t=0:(this._startTime=null,t=n*c)}t*=this._updateTimeScale(e);let a=this._updateTime(t),o=this._updateWeight(e);if(o>0){let c=this._interpolants,l=this._propertyBindings;switch(this.blendMode){case em:for(let u=0,h=c.length;u!==h;++u)c[u].evaluate(a),l[u].accumulateAdditive(o);break;case Fl:default:for(let u=0,h=c.length;u!==h;++u)c[u].evaluate(a),l[u].accumulate(i,o)}}}_updateWeight(e){let t=0;if(this.enabled){t=this.weight;let n=this._weightInterpolant;if(n!==null){let i=n.evaluate(e)[0];t*=i,e>n.parameterPositions[1]&&(this.stopFading(),i===0&&(this.enabled=!1))}}return this._effectiveWeight=t,t}_updateTimeScale(e){let t=0;if(!this.paused){t=this.timeScale;let n=this._timeScaleInterpolant;if(n!==null){let i=n.evaluate(e)[0];t*=i,e>n.parameterPositions[1]&&(t===0?this.paused=!0:(this._restoreTimeScale!==null&&(t=this._restoreTimeScale),this.timeScale=t),this.stopWarping())}}return this._effectiveTimeScale=t,t}_updateTime(e){let t=this._clip.duration,n=this.loop,i=this.time+e,r=this._loopCount,a=n===Qp;if(e===0)return r===-1?i:a&&(r&1)===1?t-i:i;if(n===Dl){r===-1&&(this._loopCount=0,this._setEndings(!0,!0,!1));e:{if(i>=t)i=t;else if(i<0)i=0;else{this.time=i;break e}this.clampWhenFinished?this.paused=!0:this.enabled=!1,this.time=i,this._mixer.dispatchEvent({type:"finished",action:this,direction:e<0?-1:1})}}else{if(r===-1&&(e>=0?(r=0,this._setEndings(!0,this.repetitions===0,a)):this._setEndings(this.repetitions===0,!0,a)),i>=t||i<0){let o=Math.floor(i/t);i-=t*o,r+=Math.abs(o);let c=this.repetitions-r;if(c<=0)this.clampWhenFinished?this.paused=!0:this.enabled=!1,i=e>0?t:0,this.time=i,this._mixer.dispatchEvent({type:"finished",action:this,direction:e>0?1:-1});else{if(c===1){let l=e<0;this._setEndings(l,!l,a)}else this._setEndings(!1,!1,a);this._loopCount=r,this.time=i,this._mixer.dispatchEvent({type:"loop",action:this,loopDelta:o})}}else this._loopCount=r,this.time=i;if(a&&(r&1)===1)return t-i}return i}_setEndings(e,t,n){let i=this._interpolantSettings;n?(i.endingStart=qs,i.endingEnd=qs):(e?i.endingStart=this.zeroSlopeAtStart?qs:Ws:i.endingStart=ka,t?i.endingEnd=this.zeroSlopeAtEnd?qs:Ws:i.endingEnd=ka)}_scheduleFading(e,t,n){let i=this._mixer,r=i.time,a=this._weightInterpolant;a===null&&(a=i._lendControlInterpolant(),this._weightInterpolant=a);let o=a.parameterPositions,c=a.sampleValues;return o[0]=r,c[0]=t,o[1]=r+e,c[1]=n,this}},zb=new Float32Array(1),ho=class extends mi{constructor(e){super(),this._root=e,this._initMemoryManager(),this._accuIndex=0,this.time=0,this.timeScale=1,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}_bindAction(e,t){let n=e._localRoot||this._root,i=e._clip.tracks,r=i.length,a=e._propertyBindings,o=e._interpolants,c=n.uuid,l=this._bindingsByRootAndName,u=l[c];u===void 0&&(u={},l[c]=u);for(let h=0;h!==r;++h){let d=i[h],f=d.name,p=u[f];if(p!==void 0)++p.referenceCount,a[h]=p;else{if(p=a[h],p!==void 0){p._cacheIndex===null&&(++p.referenceCount,this._addInactiveBinding(p,c,f));continue}let v=t&&t._propertyBindings[h].binding.parsedPath;p=new qc(Lt.create(n,f,v),d.ValueTypeName,d.getValueSize()),++p.referenceCount,this._addInactiveBinding(p,c,f),a[h]=p}o[h].resultBuffer=p.buffer}}_activateAction(e){if(!this._isActiveAction(e)){if(e._cacheIndex===null){let n=(e._localRoot||this._root).uuid,i=e._clip.uuid,r=this._actionsByClip[i];this._bindAction(e,r&&r.knownActions[0]),this._addInactiveAction(e,i,n)}let t=e._propertyBindings;for(let n=0,i=t.length;n!==i;++n){let r=t[n];r.useCount++===0&&(this._lendBinding(r),r.saveOriginalState())}this._lendAction(e)}}_deactivateAction(e){if(this._isActiveAction(e)){let t=e._propertyBindings;for(let n=0,i=t.length;n!==i;++n){let r=t[n];--r.useCount===0&&(r.restoreOriginalState(),this._takeBackBinding(r))}this._takeBackAction(e)}}_initMemoryManager(){this._actions=[],this._nActiveActions=0,this._actionsByClip={},this._bindings=[],this._nActiveBindings=0,this._bindingsByRootAndName={},this._controlInterpolants=[],this._nActiveControlInterpolants=0;let e=this;this.stats={actions:{get total(){return e._actions.length},get inUse(){return e._nActiveActions}},bindings:{get total(){return e._bindings.length},get inUse(){return e._nActiveBindings}},controlInterpolants:{get total(){return e._controlInterpolants.length},get inUse(){return e._nActiveControlInterpolants}}}}_isActiveAction(e){let t=e._cacheIndex;return t!==null&&t<this._nActiveActions}_addInactiveAction(e,t,n){let i=this._actions,r=this._actionsByClip,a=r[t];if(a===void 0)a={knownActions:[e],actionByRoot:{}},e._byClipCacheIndex=0,r[t]=a;else{let o=a.knownActions;e._byClipCacheIndex=o.length,o.push(e)}e._cacheIndex=i.length,i.push(e),a.actionByRoot[n]=e}_removeInactiveAction(e){let t=this._actions,n=t[t.length-1],i=e._cacheIndex;n._cacheIndex=i,t[i]=n,t.pop(),e._cacheIndex=null;let r=e._clip.uuid,a=this._actionsByClip,o=a[r],c=o.knownActions,l=c[c.length-1],u=e._byClipCacheIndex;l._byClipCacheIndex=u,c[u]=l,c.pop(),e._byClipCacheIndex=null;let h=o.actionByRoot,d=(e._localRoot||this._root).uuid;delete h[d],c.length===0&&delete a[r],this._removeInactiveBindingsForAction(e)}_removeInactiveBindingsForAction(e){let t=e._propertyBindings;for(let n=0,i=t.length;n!==i;++n){let r=t[n];--r.referenceCount===0&&this._removeInactiveBinding(r)}}_lendAction(e){let t=this._actions,n=e._cacheIndex,i=this._nActiveActions++,r=t[i];e._cacheIndex=i,t[i]=e,r._cacheIndex=n,t[n]=r}_takeBackAction(e){let t=this._actions,n=e._cacheIndex,i=--this._nActiveActions,r=t[i];e._cacheIndex=i,t[i]=e,r._cacheIndex=n,t[n]=r}_addInactiveBinding(e,t,n){let i=this._bindingsByRootAndName,r=this._bindings,a=i[t];a===void 0&&(a={},i[t]=a),a[n]=e,e._cacheIndex=r.length,r.push(e)}_removeInactiveBinding(e){let t=this._bindings,n=e.binding,i=n.rootNode.uuid,r=n.path,a=this._bindingsByRootAndName,o=a[i],c=t[t.length-1],l=e._cacheIndex;c._cacheIndex=l,t[l]=c,t.pop(),delete o[r],Object.keys(o).length===0&&delete a[i]}_lendBinding(e){let t=this._bindings,n=e._cacheIndex,i=this._nActiveBindings++,r=t[i];e._cacheIndex=i,t[i]=e,r._cacheIndex=n,t[n]=r}_takeBackBinding(e){let t=this._bindings,n=e._cacheIndex,i=--this._nActiveBindings,r=t[i];e._cacheIndex=i,t[i]=e,r._cacheIndex=n,t[n]=r}_lendControlInterpolant(){let e=this._controlInterpolants,t=this._nActiveControlInterpolants++,n=e[t];return n===void 0&&(n=new io(new Float32Array(2),new Float32Array(2),1,zb),n.__cacheIndex=t,e[t]=n),n}_takeBackControlInterpolant(e){let t=this._controlInterpolants,n=e.__cacheIndex,i=--this._nActiveControlInterpolants,r=t[i];e.__cacheIndex=i,t[i]=e,r.__cacheIndex=n,t[n]=r}clipAction(e,t,n){let i=t||this._root,r=i.uuid,a=typeof e=="string"?tr.findByName(i,e):e,o=a!==null?a.uuid:e,c=this._actionsByClip[o],l=null;if(n===void 0&&(a!==null?n=a.blendMode:n=Fl),c!==void 0){let h=c.actionByRoot[r];if(h!==void 0&&h.blendMode===n)return h;l=c.knownActions[0],a===null&&(a=l._clip)}if(a===null)return null;let u=new Xc(this,a,t,n);return this._bindAction(u,l),this._addInactiveAction(u,o,r),u}existingAction(e,t){let n=t||this._root,i=n.uuid,r=typeof e=="string"?tr.findByName(n,e):e,a=r?r.uuid:e,o=this._actionsByClip[a];return o!==void 0&&o.actionByRoot[i]||null}stopAllAction(){let e=this._actions,t=this._nActiveActions;for(let n=t-1;n>=0;--n)e[n].stop();return this}update(e){e*=this.timeScale;let t=this._actions,n=this._nActiveActions,i=this.time+=e,r=Math.sign(e),a=this._accuIndex^=1;for(let l=0;l!==n;++l)t[l]._update(i,e,r,a);let o=this._bindings,c=this._nActiveBindings;for(let l=0;l!==c;++l)o[l].apply(a);return this}setTime(e){this.time=0;for(let t=0;t<this._actions.length;t++)this._actions[t].time=0;return this.update(e)}getRoot(){return this._root}uncacheClip(e){let t=this._actions,n=e.uuid,i=this._actionsByClip,r=i[n];if(r!==void 0){let a=r.knownActions;for(let o=0,c=a.length;o!==c;++o){let l=a[o];this._deactivateAction(l);let u=l._cacheIndex,h=t[t.length-1];l._cacheIndex=null,l._byClipCacheIndex=null,h._cacheIndex=u,t[u]=h,t.pop(),this._removeInactiveBindingsForAction(l)}delete i[n]}}uncacheRoot(e){let t=e.uuid,n=this._actionsByClip;for(let a in n){let o=n[a].actionByRoot,c=o[t];c!==void 0&&(this._deactivateAction(c),this._removeInactiveAction(c))}let i=this._bindingsByRootAndName,r=i[t];if(r!==void 0)for(let a in r){let o=r[a];o.restoreOriginalState(),this._removeInactiveBinding(o)}}uncacheAction(e,t){let n=this.existingAction(e,t);n!==null&&(this._deactivateAction(n),this._removeInactiveAction(n))}};var Tp=new $e,fo=class{constructor(e,t,n=0,i=1/0){this.ray=new Es(e,t),this.near=n,this.far=i,this.camera=null,this.layers=new Ur,this.params={Mesh:{},Line:{threshold:1},LOD:{},Points:{threshold:1},Sprite:{}}}set(e,t){this.ray.set(e,t)}setFromCamera(e,t){t.isPerspectiveCamera?(this.ray.origin.setFromMatrixPosition(t.matrixWorld),this.ray.direction.set(e.x,e.y,.5).unproject(t).sub(this.ray.origin).normalize(),this.camera=t):t.isOrthographicCamera?(this.ray.origin.set(e.x,e.y,t.projectionMatrix.elements[14]).unproject(t),this.ray.direction.set(0,0,-1).transformDirection(t.matrixWorld),this.camera=t):nt("Raycaster: Unsupported camera type: "+t.type)}setFromXRController(e){return Tp.identity().extractRotation(e.matrixWorld),this.ray.origin.setFromMatrixPosition(e.matrixWorld),this.ray.direction.set(0,0,-1).applyMatrix4(Tp),this}intersectObject(e,t=!0,n=[]){return ph(e,this,n,t),n.sort(Ap),n}intersectObjects(e,t=!0,n=[]){for(let i=0,r=e.length;i<r;i++)ph(e[i],this,n,t);return n.sort(Ap),n}};function Ap(s,e){return s.distance-e.distance}function ph(s,e,t,n){let i=!0;if(s.layers.test(e.layers)&&s.raycast(e,t)===!1&&(i=!1),i===!0&&n===!0){let r=s.children;for(let a=0,o=r.length;a<o;a++)ph(r[a],e,t,!0)}}var mh=class{static{this.prototype.isMatrix2=!0}constructor(e,t,n,i){this.elements=[1,0,0,1],e!==void 0&&this.set(e,t,n,i)}identity(){return this.set(1,0,0,1),this}fromArray(e,t=0){for(let n=0;n<4;n++)this.elements[n]=e[n+t];return this}set(e,t,n,i){let r=this.elements;return r[0]=e,r[2]=t,r[1]=n,r[3]=i,this}};function ed(s,e,t,n){let i=Gb(n);switch(t){case Nh:return s*e;case Qc:return s*e/i.components*i.byteLength;case el:return s*e/i.components*i.byteLength;case Cs:return s*e*2/i.components*i.byteLength;case tl:return s*e*2/i.components*i.byteLength;case kh:return s*e*3/i.components*i.byteLength;case bn:return s*e*4/i.components*i.byteLength;case nl:return s*e*4/i.components*i.byteLength;case po:case mo:return Math.floor((s+3)/4)*Math.floor((e+3)/4)*8;case go:case bo:return Math.floor((s+3)/4)*Math.floor((e+3)/4)*16;case sl:case al:return Math.max(s,16)*Math.max(e,8)/4;case il:case rl:return Math.max(s,8)*Math.max(e,8)/2;case ol:case cl:case ul:case hl:return Math.floor((s+3)/4)*Math.floor((e+3)/4)*8;case ll:case xo:case dl:return Math.floor((s+3)/4)*Math.floor((e+3)/4)*16;case fl:return Math.floor((s+3)/4)*Math.floor((e+3)/4)*16;case pl:return Math.floor((s+4)/5)*Math.floor((e+3)/4)*16;case ml:return Math.floor((s+4)/5)*Math.floor((e+4)/5)*16;case gl:return Math.floor((s+5)/6)*Math.floor((e+4)/5)*16;case bl:return Math.floor((s+5)/6)*Math.floor((e+5)/6)*16;case xl:return Math.floor((s+7)/8)*Math.floor((e+4)/5)*16;case vl:return Math.floor((s+7)/8)*Math.floor((e+5)/6)*16;case _l:return Math.floor((s+7)/8)*Math.floor((e+7)/8)*16;case yl:return Math.floor((s+9)/10)*Math.floor((e+4)/5)*16;case Ml:return Math.floor((s+9)/10)*Math.floor((e+5)/6)*16;case Sl:return Math.floor((s+9)/10)*Math.floor((e+7)/8)*16;case wl:return Math.floor((s+9)/10)*Math.floor((e+9)/10)*16;case El:return Math.floor((s+11)/12)*Math.floor((e+9)/10)*16;case Tl:return Math.floor((s+11)/12)*Math.floor((e+11)/12)*16;case Al:case Rl:case Cl:return Math.ceil(s/4)*Math.ceil(e/4)*16;case Pl:case Ll:return Math.ceil(s/4)*Math.ceil(e/4)*8;case vo:case Il:return Math.ceil(s/4)*Math.ceil(e/4)*16}throw new Error(`Unable to determine texture byte length for ${t} format.`)}function Gb(s){switch(s){case gn:case Lh:return{byteLength:1,components:1};case na:case Ih:case Ln:return{byteLength:2,components:1};case $c:case Zc:return{byteLength:2,components:4};case _i:case Jc:case jn:return{byteLength:4,components:1};case Dh:case Fh:return{byteLength:4,components:3}}throw new Error(`THREE.TextureUtils: Unknown texture type ${s}.`)}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"187"}}));typeof window<"u"&&(window.__THREE__?Je("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="187");function zm(){let s=null,e=!1,t=null,n=null;function i(r,a){n=s.requestAnimationFrame(i),t(r,a)}return{start:function(){e!==!0&&t!==null&&s!==null&&(n=s.requestAnimationFrame(i),e=!0)},stop:function(){s!==null&&s.cancelAnimationFrame(n),e=!1},setAnimationLoop:function(r){t=r},setContext:function(r){s=r}}}function Vb(s){let e=new WeakMap;function t(o,c){let l=o.array,u=o.usage,h=l.byteLength,d=s.createBuffer();s.bindBuffer(c,d),s.bufferData(c,l,u),o.onUploadCallback();let f;if(l instanceof Float32Array)f=s.FLOAT;else if(typeof Float16Array<"u"&&l instanceof Float16Array)f=s.HALF_FLOAT;else if(l instanceof Uint16Array)o.isFloat16BufferAttribute?f=s.HALF_FLOAT:f=s.UNSIGNED_SHORT;else if(l instanceof Int16Array)f=s.SHORT;else if(l instanceof Uint32Array)f=s.UNSIGNED_INT;else if(l instanceof Int32Array)f=s.INT;else if(l instanceof Int8Array)f=s.BYTE;else if(l instanceof Uint8Array)f=s.UNSIGNED_BYTE;else if(l instanceof Uint8ClampedArray)f=s.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+l);return{buffer:d,type:f,bytesPerElement:l.BYTES_PER_ELEMENT,version:o.version,size:h}}function n(o,c,l){let u=c.array,h=c.updateRanges;if(s.bindBuffer(l,o),h.length===0)s.bufferSubData(l,0,u);else{h.sort((f,p)=>f.start-p.start);let d=0;for(let f=1;f<h.length;f++){let p=h[d],v=h[f];v.start<=p.start+p.count+1?p.count=Math.max(p.count,v.start+v.count-p.start):(++d,h[d]=v)}h.length=d+1;for(let f=0,p=h.length;f<p;f++){let v=h[f];s.bufferSubData(l,v.start*u.BYTES_PER_ELEMENT,u,v.start,v.count)}c.clearUpdateRanges()}c.onUploadCallback()}function i(o){return o.isInterleavedBufferAttribute&&(o=o.data),e.get(o)}function r(o){o.isInterleavedBufferAttribute&&(o=o.data);let c=e.get(o);c&&(s.deleteBuffer(c.buffer),e.delete(o))}function a(o,c){if(o.isInterleavedBufferAttribute&&(o=o.data),o.isGLBufferAttribute){let u=e.get(o);(!u||u.version<o.version)&&e.set(o,{buffer:o.buffer,type:o.type,bytesPerElement:o.elementSize,version:o.version});return}let l=e.get(o);if(l===void 0)e.set(o,t(o,c));else if(l.version<o.version){if(l.size!==o.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");n(l.buffer,o,c),l.version=o.version}}return{get:i,remove:r,update:a}}var Wb=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,qb=`#ifdef USE_ALPHAHASH
	const float ALPHA_HASH_SCALE = 0.05;
	float hash2D( vec2 value ) {
		return fract( 1.0e4 * sin( 17.0 * value.x + 0.1 * value.y ) * ( 0.1 + abs( sin( 13.0 * value.y + value.x ) ) ) );
	}
	float hash3D( vec3 value ) {
		return hash2D( vec2( hash2D( value.xy ), value.z ) );
	}
	float getAlphaHashThreshold( vec3 position ) {
		float maxDeriv = max(
			length( dFdx( position.xyz ) ),
			length( dFdy( position.xyz ) )
		);
		float pixScale = 1.0 / ( ALPHA_HASH_SCALE * maxDeriv );
		vec2 pixScales = vec2(
			exp2( floor( log2( pixScale ) ) ),
			exp2( ceil( log2( pixScale ) ) )
		);
		vec2 alpha = vec2(
			hash3D( floor( pixScales.x * position.xyz ) ),
			hash3D( floor( pixScales.y * position.xyz ) )
		);
		float lerpFactor = fract( log2( pixScale ) );
		float x = ( 1.0 - lerpFactor ) * alpha.x + lerpFactor * alpha.y;
		float a = min( lerpFactor, 1.0 - lerpFactor );
		vec3 cases = vec3(
			x * x / ( 2.0 * a * ( 1.0 - a ) ),
			( x - 0.5 * a ) / ( 1.0 - a ),
			1.0 - ( ( 1.0 - x ) * ( 1.0 - x ) / ( 2.0 * a * ( 1.0 - a ) ) )
		);
		float threshold = ( x < ( 1.0 - a ) )
			? ( ( x < a ) ? cases.x : cases.y )
			: cases.z;
		return clamp( threshold , 1.0e-6, 1.0 );
	}
#endif`,Xb=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,Kb=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,jb=`#ifdef USE_ALPHATEST
	#ifdef ALPHA_TO_COVERAGE
	diffuseColor.a = smoothstep( alphaTest, alphaTest + fwidth( diffuseColor.a ), diffuseColor.a );
	if ( diffuseColor.a == 0.0 ) discard;
	#else
	if ( diffuseColor.a < alphaTest ) discard;
	#endif
#endif`,Yb=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,Jb=`#ifdef USE_AOMAP
	float ambientOcclusion = ( texture2D( aoMap, vAoMapUv ).r - 1.0 ) * aoMapIntensity + 1.0;
	reflectedLight.indirectDiffuse *= ambientOcclusion;
	#if defined( USE_CLEARCOAT ) 
		clearcoatSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( USE_SHEEN ) 
		sheenSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( USE_ENVMAP ) && defined( STANDARD )
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		reflectedLight.indirectSpecular *= computeSpecularOcclusion( dotNV, ambientOcclusion, material.roughness );
	#endif
#endif`,$b=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,Zb=`#ifdef USE_BATCHING
	#if ! defined( GL_ANGLE_multi_draw )
	#define gl_DrawID _gl_DrawID
	uniform int _gl_DrawID;
	#endif
	uniform highp sampler2D batchingTexture;
	uniform highp usampler2D batchingIdTexture;
	mat4 getBatchingMatrix( const in float i ) {
		int size = textureSize( batchingTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( batchingTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( batchingTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( batchingTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( batchingTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
	float getIndirectIndex( const in int i ) {
		int size = textureSize( batchingIdTexture, 0 ).x;
		int x = i % size;
		int y = i / size;
		return float( texelFetch( batchingIdTexture, ivec2( x, y ), 0 ).r );
	}
#endif
#ifdef USE_BATCHING_COLOR
	uniform sampler2D batchingColorTexture;
	vec4 getBatchingColor( const in float i ) {
		int size = textureSize( batchingColorTexture, 0 ).x;
		int j = int( i );
		int x = j % size;
		int y = j / size;
		return texelFetch( batchingColorTexture, ivec2( x, y ), 0 );
	}
#endif`,Qb=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( getIndirectIndex( gl_DrawID ) );
#endif`,ex=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,tx=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,nx=`float G_BlinnPhong_Implicit( ) {
	return 0.25;
}
float D_BlinnPhong( const in float shininess, const in float dotNH ) {
	return RECIPROCAL_PI * ( shininess * 0.5 + 1.0 ) * pow( dotNH, shininess );
}
vec3 BRDF_BlinnPhong( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 specularColor, const in float shininess ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( specularColor, 1.0, dotVH );
	float G = G_BlinnPhong_Implicit( );
	float D = D_BlinnPhong( shininess, dotNH );
	return F * ( G * D );
} // validated`,ix=`#ifdef USE_IRIDESCENCE
	const mat3 XYZ_TO_REC709 = mat3(
		 3.2404542, -0.9692660,  0.0556434,
		-1.5371385,  1.8760108, -0.2040259,
		-0.4985314,  0.0415560,  1.0572252
	);
	vec3 Fresnel0ToIor( vec3 fresnel0 ) {
		vec3 sqrtF0 = sqrt( fresnel0 );
		return ( vec3( 1.0 ) + sqrtF0 ) / ( vec3( 1.0 ) - sqrtF0 );
	}
	vec3 IorToFresnel0( vec3 transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - vec3( incidentIor ) ) / ( transmittedIor + vec3( incidentIor ) ) );
	}
	float IorToFresnel0( float transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - incidentIor ) / ( transmittedIor + incidentIor ));
	}
	vec3 evalSensitivity( float OPD, vec3 shift ) {
		float phase = 2.0 * PI * OPD * 1.0e-9;
		vec3 val = vec3( 5.4856e-13, 4.4201e-13, 5.2481e-13 );
		vec3 pos = vec3( 1.6810e+06, 1.7953e+06, 2.2084e+06 );
		vec3 var = vec3( 4.3278e+09, 9.3046e+09, 6.6121e+09 );
		vec3 xyz = val * sqrt( 2.0 * PI * var ) * cos( pos * phase + shift ) * exp( - pow2( phase ) * var );
		xyz.x += 9.7470e-14 * sqrt( 2.0 * PI * 4.5282e+09 ) * cos( 2.2399e+06 * phase + shift[ 0 ] ) * exp( - 4.5282e+09 * pow2( phase ) );
		xyz /= 1.0685e-7;
		vec3 rgb = XYZ_TO_REC709 * xyz;
		return rgb;
	}
	vec3 evalIridescence( float outsideIOR, float eta2, float cosTheta1, float thinFilmThickness, vec3 baseF0 ) {
		vec3 I;
		float iridescenceIOR = mix( outsideIOR, eta2, smoothstep( 0.0, 0.03, thinFilmThickness ) );
		float sinTheta2Sq = pow2( outsideIOR / iridescenceIOR ) * ( 1.0 - pow2( cosTheta1 ) );
		float cosTheta2Sq = 1.0 - sinTheta2Sq;
		if ( cosTheta2Sq < 0.0 ) {
			return vec3( 1.0 );
		}
		float cosTheta2 = sqrt( cosTheta2Sq );
		float R0 = IorToFresnel0( iridescenceIOR, outsideIOR );
		float R12 = F_Schlick( R0, 1.0, cosTheta1 );
		float T121 = 1.0 - R12;
		float phi12 = 0.0;
		if ( iridescenceIOR < outsideIOR ) phi12 = PI;
		float phi21 = PI - phi12;
		vec3 baseIOR = Fresnel0ToIor( clamp( baseF0, 0.0, 0.9999 ) );		vec3 R1 = IorToFresnel0( baseIOR, iridescenceIOR );
		vec3 R23 = F_Schlick( R1, 1.0, cosTheta2 );
		vec3 phi23 = vec3( 0.0 );
		if ( baseIOR[ 0 ] < iridescenceIOR ) phi23[ 0 ] = PI;
		if ( baseIOR[ 1 ] < iridescenceIOR ) phi23[ 1 ] = PI;
		if ( baseIOR[ 2 ] < iridescenceIOR ) phi23[ 2 ] = PI;
		float OPD = 2.0 * iridescenceIOR * thinFilmThickness * cosTheta2;
		vec3 phi = vec3( phi21 ) + phi23;
		vec3 R123 = clamp( R12 * R23, 1e-5, 0.9999 );
		vec3 r123 = sqrt( R123 );
		vec3 Rs = pow2( T121 ) * R23 / ( vec3( 1.0 ) - R123 );
		vec3 C0 = R12 + Rs;
		I = C0;
		vec3 Cm = Rs - T121;
		for ( int m = 1; m <= 2; ++ m ) {
			Cm *= r123;
			vec3 Sm = 2.0 * evalSensitivity( float( m ) * OPD, float( m ) * phi );
			I += Cm * Sm;
		}
		return max( I, vec3( 0.0 ) );
	}
#endif`,sx=`#ifdef USE_BUMPMAP
	uniform sampler2D bumpMap;
	uniform float bumpScale;
	vec2 dHdxy_fwd() {
		vec2 dSTdx = dFdx( vBumpMapUv );
		vec2 dSTdy = dFdy( vBumpMapUv );
		float Hll = bumpScale * texture2D( bumpMap, vBumpMapUv ).x;
		float dBx = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdx ).x - Hll;
		float dBy = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdy ).x - Hll;
		return vec2( dBx, dBy );
	}
	vec3 perturbNormalArb( vec3 surf_pos, vec3 surf_norm, vec2 dHdxy, float faceDirection ) {
		vec3 vSigmaX = normalize( dFdx( surf_pos.xyz ) );
		vec3 vSigmaY = normalize( dFdy( surf_pos.xyz ) );
		vec3 vN = surf_norm;
		vec3 R1 = cross( vSigmaY, vN );
		vec3 R2 = cross( vN, vSigmaX );
		float fDet = dot( vSigmaX, R1 ) * faceDirection;
		vec3 vGrad = sign( fDet ) * ( dHdxy.x * R1 + dHdxy.y * R2 );
		return normalize( abs( fDet ) * surf_norm - vGrad );
	}
#endif`,rx=`#if NUM_CLIPPING_PLANES > 0
	vec4 plane;
	#ifdef ALPHA_TO_COVERAGE
		float distanceToPlane, distanceGradient;
		float clipOpacity = 1.0;
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
			distanceGradient = fwidth( distanceToPlane ) / 2.0;
			clipOpacity *= smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			if ( clipOpacity == 0.0 ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			float unionClipOpacity = 1.0;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
				distanceGradient = fwidth( distanceToPlane ) / 2.0;
				unionClipOpacity *= 1.0 - smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			}
			#pragma unroll_loop_end
			clipOpacity *= 1.0 - unionClipOpacity;
		#endif
		diffuseColor.a *= clipOpacity;
		if ( diffuseColor.a == 0.0 ) discard;
	#else
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			if ( dot( vClipPosition, plane.xyz ) > plane.w ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			bool clipped = true;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				clipped = ( dot( vClipPosition, plane.xyz ) > plane.w ) && clipped;
			}
			#pragma unroll_loop_end
			if ( clipped ) discard;
		#endif
	#endif
#endif`,ax=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,ox=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,cx=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,lx=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#endif`,ux=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#endif`,hx=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	varying vec4 vColor;
#endif`,dx=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	vColor = vec4( 1.0 );
#endif
#ifdef USE_COLOR_ALPHA
	vColor *= color;
#elif defined( USE_COLOR )
	vColor.rgb *= color;
#endif
#ifdef USE_INSTANCING_COLOR
	vColor.rgb *= instanceColor.rgb;
#endif
#ifdef USE_BATCHING_COLOR
	vColor *= getBatchingColor( getIndirectIndex( gl_DrawID ) );
#endif`,fx=`#define PI 3.141592653589793
#define PI2 6.283185307179586
#define PI_HALF 1.5707963267948966
#define RECIPROCAL_PI 0.3183098861837907
#define RECIPROCAL_PI2 0.15915494309189535
#define EPSILON 1e-6
#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
#define whiteComplement( a ) ( 1.0 - saturate( a ) )
float pow2( const in float x ) { return x*x; }
vec3 pow2( const in vec3 x ) { return x*x; }
float pow3( const in float x ) { return x*x*x; }
float pow4( const in float x ) { float x2 = x*x; return x2*x2; }
float max3( const in vec3 v ) { return max( max( v.x, v.y ), v.z ); }
float average( const in vec3 v ) { return dot( v, vec3( 0.3333333 ) ); }
highp float rand( const in vec2 uv ) {
	const highp float a = 12.9898, b = 78.233, c = 43758.5453;
	highp float dt = dot( uv.xy, vec2( a,b ) ), sn = mod( dt, PI );
	return fract( sin( sn ) * c );
}
#ifdef HIGH_PRECISION
	float precisionSafeLength( vec3 v ) { return length( v ); }
#else
	float precisionSafeLength( vec3 v ) {
		float maxComponent = max3( abs( v ) );
		return length( v / maxComponent ) * maxComponent;
	}
#endif
struct IncidentLight {
	vec3 color;
	vec3 direction;
	bool visible;
};
struct ReflectedLight {
	vec3 directDiffuse;
	vec3 directSpecular;
	vec3 indirectDiffuse;
	vec3 indirectSpecular;
};
#ifdef USE_ALPHAHASH
	varying vec3 vPosition;
#endif
vec3 transformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );
}
#define inverseTransformDirection transformDirectionByInverseViewMatrix
vec3 transformNormalByInverseViewMatrix( in vec3 normal, in mat4 viewMatrix ) {
	return normalize( ( vec4( normal, 0.0 ) * viewMatrix ).xyz );
}
vec3 transformDirectionByInverseViewMatrix( in vec3 dir, in mat4 viewMatrix ) {
	return normalize( ( vec4( dir, 0.0 ) * viewMatrix ).xyz );
}
bool isPerspectiveMatrix( mat4 m ) {
	return m[ 2 ][ 3 ] == - 1.0;
}
vec2 equirectUv( in vec3 dir ) {
	float u = atan( dir.z, dir.x ) * RECIPROCAL_PI2 + 0.5;
	float v = asin( clamp( dir.y, - 1.0, 1.0 ) ) * RECIPROCAL_PI + 0.5;
	return vec2( u, v );
}
vec3 BRDF_Lambert( const in vec3 diffuseColor ) {
	return RECIPROCAL_PI * diffuseColor;
}
vec3 F_Schlick( const in vec3 f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
}
float F_Schlick( const in float f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
} // validated`,px=`vec3 transformedNormal = objectNormal;
#ifdef USE_TANGENT
	vec3 transformedTangent = objectTangent;
#endif
#ifdef USE_BATCHING
	mat3 bm = mat3( batchingMatrix );
	transformedNormal /= vec3( dot( bm[ 0 ], bm[ 0 ] ), dot( bm[ 1 ], bm[ 1 ] ), dot( bm[ 2 ], bm[ 2 ] ) );
	transformedNormal = bm * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = bm * transformedTangent;
	#endif
#endif
#ifdef USE_INSTANCING
	mat3 im = mat3( instanceMatrix );
	transformedNormal /= vec3( dot( im[ 0 ], im[ 0 ] ), dot( im[ 1 ], im[ 1 ] ), dot( im[ 2 ], im[ 2 ] ) );
	transformedNormal = im * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = im * transformedTangent;
	#endif
#endif
transformedNormal = normalMatrix * transformedNormal;
#ifdef FLIP_SIDED
	transformedNormal = - transformedNormal;
#endif
#ifdef USE_TANGENT
	transformedTangent = ( modelViewMatrix * vec4( transformedTangent, 0.0 ) ).xyz;
#endif`,mx=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,gx=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,bx=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	#ifdef DECODE_VIDEO_TEXTURE_EMISSIVE
		emissiveColor = sRGBTransferEOTF( emissiveColor );
	#endif
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,xx=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,vx="gl_FragColor = linearToOutputTexel( gl_FragColor );",_x=`vec4 LinearTransferOETF( in vec4 value ) {
	return value;
}
vec4 sRGBTransferEOTF( in vec4 value ) {
	return vec4( mix( pow( value.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), value.rgb * 0.0773993808, vec3( lessThanEqual( value.rgb, vec3( 0.04045 ) ) ) ), value.a );
}
vec4 sRGBTransferOETF( in vec4 value ) {
	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );
}`,yx=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vec3 cameraToFrag;
		if ( isOrthographic ) {
			cameraToFrag = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToFrag = normalize( vWorldPosition - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vec3 reflectVec = reflect( cameraToFrag, worldNormal );
		#else
			vec3 reflectVec = refract( cameraToFrag, worldNormal, refractionRatio );
		#endif
	#else
		vec3 reflectVec = vReflect;
	#endif
	#ifdef ENVMAP_TYPE_CUBE
		vec4 envColor = textureCube( envMap, envMapRotation * reflectVec );
		#ifdef ENVMAP_BLENDING_MULTIPLY
			outgoingLight = mix( outgoingLight, outgoingLight * envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_MIX )
			outgoingLight = mix( outgoingLight, envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_ADD )
			outgoingLight += envColor.xyz * specularStrength * reflectivity;
		#endif
	#endif
#endif`,Mx=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform mat3 envMapRotation;
	uniform samplerCube envMap;
	#ifdef ENVMAP_TYPE_PMREM
		float roughnessToMip( const in float roughness ) {
			float r = clamp( roughness, 0.0, 1.0 );
			return ENVMAP_MAX_LOD * r * ( 2.0 - r );
		}
	#endif
#endif`,Sx=`#ifdef USE_ENVMAP
	uniform float reflectivity;
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		varying vec3 vWorldPosition;
		uniform float refractionRatio;
	#else
		varying vec3 vReflect;
	#endif
#endif`,wx=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,Ex=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vWorldPosition = worldPosition.xyz;
	#else
		vec3 cameraToVertex;
		if ( isOrthographic ) {
			cameraToVertex = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToVertex = normalize( worldPosition.xyz - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vReflect = reflect( cameraToVertex, worldNormal );
		#else
			vReflect = refract( cameraToVertex, worldNormal, refractionRatio );
		#endif
	#endif
#endif`,Tx=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,Ax=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,Rx=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,Cx=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,Px=`#ifdef USE_GRADIENTMAP
	uniform sampler2D gradientMap;
#endif
vec3 getGradientIrradiance( vec3 normal, vec3 lightDirection ) {
	float dotNL = dot( normal, lightDirection );
	vec2 coord = vec2( dotNL * 0.5 + 0.5, 0.0 );
	#ifdef USE_GRADIENTMAP
		return vec3( texture2D( gradientMap, coord ).r );
	#else
		vec2 fw = fwidth( coord ) * 0.5;
		return mix( vec3( 0.7 ), vec3( 1.0 ), smoothstep( 0.7 - fw.x, 0.7 + fw.x, coord.x ) );
	#endif
}`,Lx=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,Ix=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,Dx=`varying vec3 vViewPosition;
struct LambertMaterial {
	vec3 diffuseColor;
	float specularStrength;
};
void RE_Direct_Lambert( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Lambert( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Lambert
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,Fx=`uniform bool receiveShadow;
uniform vec3 ambientLightColor;
#if defined( USE_LIGHT_PROBES )
	uniform vec3 lightProbe[ 9 ];
#endif
vec3 shGetIrradianceAt( in vec3 normal, in vec3 shCoefficients[ 9 ] ) {
	float x = normal.x, y = normal.y, z = normal.z;
	vec3 result = shCoefficients[ 0 ] * 0.886227;
	result += shCoefficients[ 1 ] * 2.0 * 0.511664 * y;
	result += shCoefficients[ 2 ] * 2.0 * 0.511664 * z;
	result += shCoefficients[ 3 ] * 2.0 * 0.511664 * x;
	result += shCoefficients[ 4 ] * 2.0 * 0.429043 * x * y;
	result += shCoefficients[ 5 ] * 2.0 * 0.429043 * y * z;
	result += shCoefficients[ 6 ] * ( 0.743125 * z * z - 0.247708 );
	result += shCoefficients[ 7 ] * 2.0 * 0.429043 * x * z;
	result += shCoefficients[ 8 ] * 0.429043 * ( x * x - y * y );
	return result;
}
vec3 getLightProbeIrradiance( const in vec3 lightProbe[ 9 ], const in vec3 normal ) {
	vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
	vec3 irradiance = shGetIrradianceAt( worldNormal, lightProbe );
	return irradiance;
}
vec3 getAmbientLightIrradiance( const in vec3 ambientLightColor ) {
	vec3 irradiance = ambientLightColor;
	return irradiance;
}
float getDistanceAttenuation( const in float lightDistance, const in float cutoffDistance, const in float decayExponent ) {
	float distanceFalloff = 1.0 / max( pow( lightDistance, decayExponent ), 0.01 );
	if ( cutoffDistance > 0.0 ) {
		distanceFalloff *= pow2( saturate( 1.0 - pow4( lightDistance / cutoffDistance ) ) );
	}
	return distanceFalloff;
}
float getSpotAttenuation( const in float coneCosine, const in float penumbraCosine, const in float angleCosine ) {
	return smoothstep( coneCosine, penumbraCosine, angleCosine );
}
#if NUM_SUN_LIGHTS > 0
	struct SunLight {
		vec3 direction;
		vec3 color;
	};
	uniform SunLight sunLights[ NUM_SUN_LIGHTS ];
	void getSunLightInfo( const in SunLight sunLight, out IncidentLight light ) {
		light.color = sunLight.color;
		light.direction = sunLight.direction;
		light.visible = true;
	}
#endif
#if NUM_DIR_LIGHTS > 0
	struct DirectionalLight {
		vec3 direction;
		vec3 color;
	};
	uniform DirectionalLight directionalLights[ NUM_DIR_LIGHTS ];
	void getDirectionalLightInfo( const in DirectionalLight directionalLight, out IncidentLight light ) {
		light.color = directionalLight.color;
		light.direction = directionalLight.direction;
		light.visible = true;
	}
#endif
#if NUM_POINT_LIGHTS > 0
	struct PointLight {
		vec3 position;
		vec3 color;
		float distance;
		float decay;
	};
	uniform PointLight pointLights[ NUM_POINT_LIGHTS ];
	void getPointLightInfo( const in PointLight pointLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = pointLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float lightDistance = length( lVector );
		light.color = pointLight.color;
		light.color *= getDistanceAttenuation( lightDistance, pointLight.distance, pointLight.decay );
		light.visible = ( light.color != vec3( 0.0 ) );
	}
#endif
#if NUM_SPOT_LIGHTS > 0
	struct SpotLight {
		vec3 position;
		vec3 direction;
		vec3 color;
		float distance;
		float decay;
		float coneCos;
		float penumbraCos;
	};
	uniform SpotLight spotLights[ NUM_SPOT_LIGHTS ];
	void getSpotLightInfo( const in SpotLight spotLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = spotLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float angleCos = dot( light.direction, spotLight.direction );
		float spotAttenuation = getSpotAttenuation( spotLight.coneCos, spotLight.penumbraCos, angleCos );
		if ( spotAttenuation > 0.0 ) {
			float lightDistance = length( lVector );
			light.color = spotLight.color * spotAttenuation;
			light.color *= getDistanceAttenuation( lightDistance, spotLight.distance, spotLight.decay );
			light.visible = ( light.color != vec3( 0.0 ) );
		} else {
			light.color = vec3( 0.0 );
			light.visible = false;
		}
	}
#endif
#if NUM_RECT_AREA_LIGHTS > 0
	struct RectAreaLight {
		vec3 color;
		vec3 position;
		vec3 halfWidth;
		vec3 halfHeight;
	};
	uniform sampler2D ltc_1;	uniform sampler2D ltc_2;
	uniform RectAreaLight rectAreaLights[ NUM_RECT_AREA_LIGHTS ];
#endif
#if NUM_HEMI_LIGHTS > 0
	struct HemisphereLight {
		vec3 direction;
		vec3 skyColor;
		vec3 groundColor;
	};
	uniform HemisphereLight hemisphereLights[ NUM_HEMI_LIGHTS ];
	vec3 getHemisphereLightIrradiance( const in HemisphereLight hemiLight, const in vec3 normal ) {
		float dotNL = dot( normal, hemiLight.direction );
		float hemiDiffuseWeight = 0.5 * dotNL + 0.5;
		vec3 irradiance = mix( hemiLight.groundColor, hemiLight.skyColor, hemiDiffuseWeight );
		return irradiance;
	}
#endif
#include <lightprobes_pars_fragment>`,Nx=`#ifdef USE_ENVMAP
	vec3 getIBLIrradiance( const in vec3 normal ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * worldNormal, ENVMAP_MAX_LOD );
			return PI * envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	vec3 getIBLRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 reflectVec = reflect( - viewDir, normal );
			reflectVec = normalize( mix( reflectVec, normal, pow4( roughness ) ) );
			reflectVec = transformDirectionByInverseViewMatrix( reflectVec, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * reflectVec, roughnessToMip( roughness ) );
			return envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	#ifdef USE_RETROREFLECTION
		vec3 getIBLRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
			#ifdef ENVMAP_TYPE_PMREM
				vec3 retroVec = normalize( mix( viewDir, normal, pow4( roughness ) ) );
				retroVec = transformDirectionByInverseViewMatrix( retroVec, viewMatrix );
				vec4 envMapColor = textureLod( envMap, envMapRotation * retroVec, roughnessToMip( roughness ) );
				return envMapColor.rgb * envMapIntensity;
			#else
				return vec3( 0.0 );
			#endif
		}
	#endif
	#ifdef USE_ANISOTROPY
		vec3 getIBLAnisotropyRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
			#ifdef ENVMAP_TYPE_PMREM
				vec3 bentNormal = cross( bitangent, viewDir );
				bentNormal = normalize( cross( bentNormal, bitangent ) );
				bentNormal = normalize( mix( bentNormal, normal, pow2( pow2( 1.0 - anisotropy * ( 1.0 - roughness ) ) ) ) );
				return getIBLRadiance( viewDir, bentNormal, roughness );
			#else
				return vec3( 0.0 );
			#endif
		}
		#ifdef USE_RETROREFLECTION
			vec3 getIBLAnisotropyRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
				#ifdef ENVMAP_TYPE_PMREM
					vec3 bentNormal = cross( bitangent, viewDir );
					bentNormal = normalize( cross( bentNormal, bitangent ) );
					bentNormal = normalize( mix( bentNormal, normal, pow2( pow2( 1.0 - anisotropy * ( 1.0 - roughness ) ) ) ) );
					return getIBLRetroRadiance( viewDir, bentNormal, roughness );
				#else
					return vec3( 0.0 );
				#endif
			}
		#endif
	#endif
#endif`,kx=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,Ux=`varying vec3 vViewPosition;
struct ToonMaterial {
	vec3 diffuseColor;
};
void RE_Direct_Toon( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 irradiance = getGradientIrradiance( geometryNormal, directLight.direction ) * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Toon( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Toon
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,Ox=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,Bx=`varying vec3 vViewPosition;
struct BlinnPhongMaterial {
	vec3 diffuseColor;
	vec3 specularColor;
	float specularShininess;
	float specularStrength;
};
void RE_Direct_BlinnPhong( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
	reflectedLight.directSpecular += irradiance * BRDF_BlinnPhong( directLight.direction, geometryViewDir, geometryNormal, material.specularColor, material.specularShininess ) * material.specularStrength;
}
void RE_IndirectDiffuse_BlinnPhong( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_BlinnPhong
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,zx=`PhysicalMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.diffuseContribution = diffuseColor.rgb * ( 1.0 - metalnessFactor );
material.metalness = metalnessFactor;
vec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );
float geometryRoughness = max( max( dxy.x, dxy.y ), dxy.z );
material.roughness = max( roughnessFactor, 0.045 );
material.roughness += geometryRoughness;
material.roughness = min( material.roughness, 1.0 );
#ifdef USE_DIFFUSE_ROUGHNESS
	float diffuseRoughnessFactor = diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		diffuseRoughnessFactor *= texture2D( diffuseRoughnessMap, vDiffuseRoughnessMapUv ).r;
	#endif
	material.diffuseRoughness = saturate( diffuseRoughnessFactor );
#endif
#ifdef IOR
	material.ior = ior;
	#ifdef USE_SPECULAR
		float specularIntensityFactor = specularIntensity;
		vec3 specularColorFactor = specularColor;
		#ifdef USE_SPECULAR_COLORMAP
			specularColorFactor *= texture2D( specularColorMap, vSpecularColorMapUv ).rgb;
		#endif
		#ifdef USE_SPECULAR_INTENSITYMAP
			specularIntensityFactor *= texture2D( specularIntensityMap, vSpecularIntensityMapUv ).a;
		#endif
		material.specularF90 = mix( specularIntensityFactor, 1.0, metalnessFactor );
	#else
		float specularIntensityFactor = 1.0;
		vec3 specularColorFactor = vec3( 1.0 );
		material.specularF90 = 1.0;
	#endif
	material.specularColor = min( pow2( ( material.ior - 1.0 ) / ( material.ior + 1.0 ) ) * specularColorFactor, vec3( 1.0 ) ) * specularIntensityFactor;
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
#else
	material.specularColor = vec3( 0.04 );
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
	material.specularF90 = 1.0;
#endif
#ifdef USE_CLEARCOAT
	material.clearcoat = clearcoat;
	material.clearcoatRoughness = clearcoatRoughness;
	material.clearcoatF0 = vec3( 0.04 );
	material.clearcoatF90 = 1.0;
	#ifdef USE_CLEARCOATMAP
		material.clearcoat *= texture2D( clearcoatMap, vClearcoatMapUv ).x;
	#endif
	#ifdef USE_CLEARCOAT_ROUGHNESSMAP
		material.clearcoatRoughness *= texture2D( clearcoatRoughnessMap, vClearcoatRoughnessMapUv ).y;
	#endif
	material.clearcoat = saturate( material.clearcoat );	material.clearcoatRoughness = max( material.clearcoatRoughness, 0.045 );
	material.clearcoatRoughness += geometryRoughness;
	material.clearcoatRoughness = min( material.clearcoatRoughness, 1.0 );
#endif
#ifdef USE_DISPERSION
	material.dispersion = dispersion;
#endif
#ifdef USE_RETROREFLECTION
	material.retroreflectivity = retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	material.iridescence = iridescence;
	material.iridescenceIOR = iridescenceIOR;
	#ifdef USE_IRIDESCENCEMAP
		material.iridescence *= texture2D( iridescenceMap, vIridescenceMapUv ).r;
	#endif
	#ifdef USE_IRIDESCENCE_THICKNESSMAP
		material.iridescenceThickness = (iridescenceThicknessMaximum - iridescenceThicknessMinimum) * texture2D( iridescenceThicknessMap, vIridescenceThicknessMapUv ).g + iridescenceThicknessMinimum;
	#else
		material.iridescenceThickness = iridescenceThicknessMaximum;
	#endif
#endif
#ifdef USE_SHEEN
	material.sheenColor = sheenColor;
	#ifdef USE_SHEEN_COLORMAP
		material.sheenColor *= texture2D( sheenColorMap, vSheenColorMapUv ).rgb;
	#endif
	material.sheenRoughness = clamp( sheenRoughness, 0.0001, 1.0 );
	#ifdef USE_SHEEN_ROUGHNESSMAP
		material.sheenRoughness *= texture2D( sheenRoughnessMap, vSheenRoughnessMapUv ).a;
	#endif
#endif
#ifdef USE_ANISOTROPY
	#ifdef USE_ANISOTROPYMAP
		mat2 anisotropyMat = mat2( anisotropyVector.x, anisotropyVector.y, - anisotropyVector.y, anisotropyVector.x );
		vec3 anisotropyPolar = texture2D( anisotropyMap, vAnisotropyMapUv ).rgb;
		vec2 anisotropyV = anisotropyMat * normalize( 2.0 * anisotropyPolar.rg - vec2( 1.0 ) ) * anisotropyPolar.b;
	#else
		vec2 anisotropyV = anisotropyVector;
	#endif
	material.anisotropy = length( anisotropyV );
	if( material.anisotropy == 0.0 ) {
		anisotropyV = vec2( 1.0, 0.0 );
	} else {
		anisotropyV /= material.anisotropy;
		material.anisotropy = saturate( material.anisotropy );
	}
	material.alphaT = mix( pow2( material.roughness ), 1.0, pow2( material.anisotropy ) );
	material.anisotropyT = tbn[ 0 ] * anisotropyV.x + tbn[ 1 ] * anisotropyV.y;
	material.anisotropyB = tbn[ 1 ] * anisotropyV.x - tbn[ 0 ] * anisotropyV.y;
#endif`,Gx=`uniform sampler2D dfgLUT;
struct PhysicalMaterial {
	vec3 diffuseColor;
	vec3 diffuseContribution;
	vec3 specularColor;
	vec3 specularColorBlended;
	float roughness;
	float metalness;
	float specularF90;
	float dispersion;
	vec2 dfg;
	vec3 multiScatteringCompensation;
	#ifdef USE_DIFFUSE_ROUGHNESS
		float diffuseRoughness;
	#endif
	#ifdef USE_RETROREFLECTION
		float retroreflectivity;
	#endif
	#ifdef USE_CLEARCOAT
		float clearcoat;
		float clearcoatRoughness;
		vec3 clearcoatF0;
		float clearcoatF90;
	#endif
	#ifdef USE_IRIDESCENCE
		float iridescence;
		float iridescenceIOR;
		float iridescenceThickness;
		vec3 iridescenceFresnel;
		vec3 iridescenceF0Dielectric;
		vec3 iridescenceF0Metallic;
	#endif
	#ifdef USE_SHEEN
		vec3 sheenColor;
		float sheenRoughness;
	#endif
	#ifdef IOR
		float ior;
	#endif
	#ifdef USE_TRANSMISSION
		float transmission;
		float transmissionAlpha;
		float thickness;
		float attenuationDistance;
		vec3 attenuationColor;
	#endif
	#ifdef USE_ANISOTROPY
		float anisotropy;
		float alphaT;
		vec3 anisotropyT;
		vec3 anisotropyB;
	#endif
};
vec3 clearcoatSpecularDirect = vec3( 0.0 );
vec3 clearcoatSpecularIndirect = vec3( 0.0 );
vec3 sheenSpecularDirect = vec3( 0.0 );
vec3 sheenSpecularIndirect = vec3(0.0 );
vec3 Schlick_to_F0( const in vec3 f, const in float f90, const in float dotVH ) {
    float x = clamp( 1.0 - dotVH, 0.0, 1.0 );
    float x2 = x * x;
    float x5 = clamp( x * x2 * x2, 0.0, 0.9999 );
    return ( f - vec3( f90 ) * x5 ) / ( 1.0 - x5 );
}
#ifdef USE_DIFFUSE_ROUGHNESS
	const float EON_EPSILON = 1e-7;
	float FON_DirectionalAlbedo( const in float mu, const in float roughness, const in float A ) {
		float muComp = 1.0 - mu;
		float gOverPi = muComp * ( 0.0571085289 + muComp * ( 0.491881867 + muComp * ( - 0.332181442 + muComp * 0.0714429953 ) ) );
		return A * ( 1.0 + roughness * gOverPi );
	}
	vec3 BRDF_EON( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 diffuseColor, const in float roughness ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return BRDF_Lambert( rho );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float s = dot( lightDir, viewDir ) - dotNL * dotNV;
		float sOverT = ( s > 0.0 ) ? s / max( max( dotNL, dotNV ), EON_EPSILON ) : s;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		vec3 singleScatter = rho * RECIPROCAL_PI * A * ( 1.0 + roughness * sOverT );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		float albedoV = FON_DirectionalAlbedo( dotNV, roughness, A );
		float albedoL = FON_DirectionalAlbedo( dotNL, roughness, A );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		vec3 multiScatter = rhoMultiScatter * RECIPROCAL_PI
			* max( EON_EPSILON, 1.0 - albedoV )
			* max( EON_EPSILON, 1.0 - albedoL )
			/ max( EON_EPSILON, 1.0 - averageAlbedo );
		return singleScatter + multiScatter;
	}
	vec3 EON_DirectionalAlbedo( const in vec3 diffuseColor, const in float roughness, const in float dotNV ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return rho;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		float directionalAlbedo = FON_DirectionalAlbedo( dotNV, roughness, A );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		return rho * directionalAlbedo + rhoMultiScatter * ( 1.0 - directionalAlbedo );
	}
#endif
float V_GGX_SmithCorrelated( const in float alpha, const in float dotNL, const in float dotNV ) {
	float a2 = pow2( alpha );
	float gv = dotNL * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNV ) );
	float gl = dotNV * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNL ) );
	return 0.5 / max( gv + gl, EPSILON );
}
float D_GGX( const in float alpha, const in float dotNH ) {
	float a2 = pow2( alpha );
	float denom = pow2( dotNH ) * ( a2 - 1.0 ) + 1.0;
	return RECIPROCAL_PI * a2 / pow2( denom );
}
#ifdef USE_ANISOTROPY
	float V_GGX_SmithCorrelated_Anisotropic( const in float alphaT, const in float alphaB, const in float dotTV, const in float dotBV, const in float dotTL, const in float dotBL, const in float dotNV, const in float dotNL ) {
		float gv = dotNL * length( vec3( alphaT * dotTV, alphaB * dotBV, dotNV ) );
		float gl = dotNV * length( vec3( alphaT * dotTL, alphaB * dotBL, dotNL ) );
		return 0.5 / max( gv + gl, EPSILON );
	}
	float D_GGX_Anisotropic( const in float alphaT, const in float alphaB, const in float dotNH, const in float dotTH, const in float dotBH ) {
		float a2 = alphaT * alphaB;
		highp vec3 v = vec3( alphaB * dotTH, alphaT * dotBH, a2 * dotNH );
		highp float v2 = dot( v, v );
		float w2 = a2 / v2;
		return RECIPROCAL_PI * a2 * pow2 ( w2 );
	}
#endif
#ifdef USE_CLEARCOAT
	vec3 BRDF_GGX_Clearcoat( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material) {
		vec3 f0 = material.clearcoatF0;
		float f90 = material.clearcoatF90;
		float roughness = max( material.clearcoatRoughness, 0.045 );
		float alpha = pow2( roughness );
		vec3 halfDir = normalize( lightDir + viewDir );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float dotNH = saturate( dot( normal, halfDir ) );
		float dotVH = saturate( dot( viewDir, halfDir ) );
		vec3 F = F_Schlick( f0, f90, dotVH );
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
		return F * ( V * D );
	}
#endif
vec3 BRDF_GGX( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material ) {
	vec3 f0 = material.specularColorBlended;
	float f90 = material.specularF90;
	float roughness = max( material.roughness, 0.045 );
	float alpha = pow2( roughness );
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( f0, f90, dotVH );
	#ifdef USE_IRIDESCENCE
		F = mix( F, material.iridescenceFresnel, material.iridescence );
	#endif
	#ifdef USE_ANISOTROPY
		float dotTL = dot( material.anisotropyT, lightDir );
		float dotTV = dot( material.anisotropyT, viewDir );
		float dotTH = dot( material.anisotropyT, halfDir );
		float dotBL = dot( material.anisotropyB, lightDir );
		float dotBV = dot( material.anisotropyB, viewDir );
		float dotBH = dot( material.anisotropyB, halfDir );
		float alphaT = max( material.alphaT, alpha );
		float V = V_GGX_SmithCorrelated_Anisotropic( alphaT, alpha, dotTV, dotBV, dotTL, dotBL, dotNV, dotNL );
		float D = D_GGX_Anisotropic( alphaT, alpha, dotNH, dotTH, dotBH );
	#else
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
	#endif
	return F * ( V * D );
}
vec2 LTC_Uv( const in vec3 N, const in vec3 V, const in float roughness ) {
	const float LUT_SIZE = 64.0;
	const float LUT_SCALE = ( LUT_SIZE - 1.0 ) / LUT_SIZE;
	const float LUT_BIAS = 0.5 / LUT_SIZE;
	float dotNV = saturate( dot( N, V ) );
	vec2 uv = vec2( roughness, sqrt( 1.0 - dotNV ) );
	uv = uv * LUT_SCALE + LUT_BIAS;
	return uv;
}
float LTC_ClippedSphereFormFactor( const in vec3 f ) {
	float l = length( f );
	return max( ( l * l + f.z ) / ( l + 1.0 ), 0.0 );
}
vec3 LTC_EdgeVectorFormFactor( const in vec3 v1, const in vec3 v2 ) {
	float x = dot( v1, v2 );
	float y = abs( x );
	float a = 0.8543985 + ( 0.4965155 + 0.0145206 * y ) * y;
	float b = 3.4175940 + ( 4.1616724 + y ) * y;
	float v = a / b;
	float theta_sintheta = ( x > 0.0 ) ? v : 0.5 * inversesqrt( max( 1.0 - x * x, 1e-7 ) ) - v;
	return cross( v1, v2 ) * theta_sintheta;
}
vec3 LTC_Evaluate( const in vec3 N, const in vec3 V, const in vec3 P, const in mat3 mInv, const in vec3 rectCoords[ 4 ] ) {
	vec3 v1 = rectCoords[ 1 ] - rectCoords[ 0 ];
	vec3 v2 = rectCoords[ 3 ] - rectCoords[ 0 ];
	vec3 lightNormal = cross( v1, v2 );
	if( dot( lightNormal, P - rectCoords[ 0 ] ) < 0.0 ) return vec3( 0.0 );
	vec3 T1, T2;
	T1 = normalize( V - N * dot( V, N ) );
	T2 = - cross( N, T1 );
	mat3 mat = mInv * transpose( mat3( T1, T2, N ) );
	vec3 coords[ 4 ];
	coords[ 0 ] = mat * ( rectCoords[ 0 ] - P );
	coords[ 1 ] = mat * ( rectCoords[ 1 ] - P );
	coords[ 2 ] = mat * ( rectCoords[ 2 ] - P );
	coords[ 3 ] = mat * ( rectCoords[ 3 ] - P );
	coords[ 0 ] = normalize( coords[ 0 ] );
	coords[ 1 ] = normalize( coords[ 1 ] );
	coords[ 2 ] = normalize( coords[ 2 ] );
	coords[ 3 ] = normalize( coords[ 3 ] );
	vec3 vectorFormFactor = vec3( 0.0 );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 0 ], coords[ 1 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 1 ], coords[ 2 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 2 ], coords[ 3 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 3 ], coords[ 0 ] );
	float result = LTC_ClippedSphereFormFactor( vectorFormFactor );
	return vec3( result );
}
#if defined( USE_SHEEN )
float D_Charlie( float roughness, float dotNH ) {
	float alpha = pow2( roughness );
	float invAlpha = 1.0 / alpha;
	float cos2h = dotNH * dotNH;
	float sin2h = max( 1.0 - cos2h, 0.0078125 );
	return ( 2.0 + invAlpha ) * pow( sin2h, invAlpha * 0.5 ) / ( 2.0 * PI );
}
float V_Neubelt( float dotNV, float dotNL ) {
	return saturate( 1.0 / ( 4.0 * ( dotNL + dotNV - dotNL * dotNV ) ) );
}
vec3 BRDF_Sheen( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, vec3 sheenColor, const in float sheenRoughness ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float D = D_Charlie( sheenRoughness, dotNH );
	float V = V_Neubelt( dotNV, dotNL );
	return sheenColor * ( D * V );
}
#endif
float IBLSheenBRDF( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	float r2 = roughness * roughness;
	float rInv = 1.0 / ( roughness + 0.1 );
	float a = -1.9362 + 1.0678 * roughness + 0.4573 * r2 - 0.8469 * rInv;
	float b = -0.6014 + 0.5538 * roughness - 0.4670 * r2 - 0.1255 * rInv;
	float DG = exp( a * dotNV + b );
	return saturate( DG );
}
vec3 EnvironmentBRDF( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	vec2 fab = texture2D( dfgLUT, vec2( roughness, dotNV ) ).rg;
	return specularColor * fab.x + specularF90 * fab.y;
}
#ifdef USE_IRIDESCENCE
void computeMultiscatteringIridescence( const in vec2 fab, const in vec3 specularColor, const in float specularF90, const in float iridescence, const in vec3 iridescenceF0, inout vec3 singleScatter, inout vec3 multiScatter ) {
#else
void computeMultiscattering( const in vec2 fab, const in vec3 specularColor, const in float specularF90, inout vec3 singleScatter, inout vec3 multiScatter ) {
#endif
	#ifdef USE_IRIDESCENCE
		vec3 Fr = mix( specularColor, iridescenceF0, iridescence );
	#else
		vec3 Fr = specularColor;
	#endif
	vec3 FssEss = Fr * fab.x + specularF90 * fab.y;
	float Ess = fab.x + fab.y;
	float Ems = 1.0 - Ess;
	vec3 Favg = Fr + ( 1.0 - Fr ) * 0.047619;	vec3 Fms = FssEss * Favg / ( 1.0 - Ems * Favg );
	singleScatter += FssEss;
	multiScatter += Fms * Ems;
}
#if NUM_RECT_AREA_LIGHTS > 0
	void RE_Direct_RectArea_Physical( const in RectAreaLight rectAreaLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
		vec3 normal = geometryNormal;
		vec3 viewDir = geometryViewDir;
		vec3 position = geometryPosition;
		vec3 lightPos = rectAreaLight.position;
		vec3 halfWidth = rectAreaLight.halfWidth;
		vec3 halfHeight = rectAreaLight.halfHeight;
		vec3 lightColor = rectAreaLight.color;
		float roughness = material.roughness;
		vec3 rectCoords[ 4 ];
		rectCoords[ 0 ] = lightPos + halfWidth - halfHeight;		rectCoords[ 1 ] = lightPos - halfWidth - halfHeight;
		rectCoords[ 2 ] = lightPos - halfWidth + halfHeight;
		rectCoords[ 3 ] = lightPos + halfWidth + halfHeight;
		vec2 uv = LTC_Uv( normal, viewDir, roughness );
		vec4 t1 = texture2D( ltc_1, uv );
		vec4 t2 = texture2D( ltc_2, uv );
		mat3 mInv = mat3(
			vec3( t1.x, 0, t1.y ),
			vec3(    0, 1,    0 ),
			vec3( t1.z, 0, t1.w )
		);
		vec3 fresnel = ( material.specularColorBlended * t2.x + ( material.specularF90 - material.specularColorBlended ) * t2.y );
		reflectedLight.directSpecular += lightColor * fresnel * LTC_Evaluate( normal, viewDir, position, mInv, rectCoords );
		reflectedLight.directDiffuse += lightColor * material.diffuseContribution * LTC_Evaluate( normal, viewDir, position, mat3( 1.0 ), rectCoords );
		#ifdef USE_CLEARCOAT
			vec3 Ncc = geometryClearcoatNormal;
			vec2 uvClearcoat = LTC_Uv( Ncc, viewDir, material.clearcoatRoughness );
			vec4 t1Clearcoat = texture2D( ltc_1, uvClearcoat );
			vec4 t2Clearcoat = texture2D( ltc_2, uvClearcoat );
			mat3 mInvClearcoat = mat3(
				vec3( t1Clearcoat.x, 0, t1Clearcoat.y ),
				vec3(             0, 1,             0 ),
				vec3( t1Clearcoat.z, 0, t1Clearcoat.w )
			);
			vec3 fresnelClearcoat = material.clearcoatF0 * t2Clearcoat.x + ( material.clearcoatF90 - material.clearcoatF0 ) * t2Clearcoat.y;
			clearcoatSpecularDirect += lightColor * fresnelClearcoat * LTC_Evaluate( Ncc, viewDir, position, mInvClearcoat, rectCoords );
		#endif
	}
#endif
void RE_Direct_Physical( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	#ifdef USE_CLEARCOAT
		float dotNLcc = saturate( dot( geometryClearcoatNormal, directLight.direction ) );
		vec3 ccIrradiance = dotNLcc * directLight.color;
		clearcoatSpecularDirect += ccIrradiance * BRDF_GGX_Clearcoat( directLight.direction, geometryViewDir, geometryClearcoatNormal, material );
	#endif
	#ifdef USE_SHEEN
 
 		sheenSpecularDirect += irradiance * BRDF_Sheen( directLight.direction, geometryViewDir, geometryNormal, material.sheenColor, material.sheenRoughness );
 
 		float sheenAlbedoV = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
 		float sheenAlbedoL = IBLSheenBRDF( geometryNormal, directLight.direction, material.sheenRoughness );
 
 		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * max( sheenAlbedoV, sheenAlbedoL );
 
 		irradiance *= sheenEnergyComp;
 
 	#endif
	vec3 specularBRDF = BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );
	#ifdef USE_RETROREFLECTION
		vec3 retroViewDir = reflect( - geometryViewDir, geometryNormal );
		vec3 retroSpecularBRDF = BRDF_GGX( directLight.direction, retroViewDir, geometryNormal, material );
		specularBRDF = mix( specularBRDF, retroSpecularBRDF, saturate( material.retroreflectivity ) );
	#endif
	reflectedLight.directSpecular += irradiance * specularBRDF * material.multiScatteringCompensation;
	vec3 halfDir = normalize( directLight.direction + geometryViewDir );
	float dotVH = saturate( dot( geometryViewDir, halfDir ) );
	vec3 F = F_Schlick( material.specularColor, material.specularF90, dotVH );
	#ifdef USE_RETROREFLECTION
		vec3 retroHalfDir = normalize( directLight.direction + retroViewDir );
		float dotRetroVH = saturate( dot( retroViewDir, retroHalfDir ) );
		vec3 retroF = F_Schlick( material.specularColor, material.specularF90, dotRetroVH );
		F = mix( F, retroF, saturate( material.retroreflectivity ) );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		vec3 diffuseBRDF = BRDF_EON( directLight.direction, geometryViewDir, geometryNormal, material.diffuseColor, material.diffuseRoughness ) * ( 1.0 - material.metalness );
	#else
		vec3 diffuseBRDF = BRDF_Lambert( material.diffuseContribution );
	#endif
	reflectedLight.directDiffuse += irradiance * diffuseBRDF * ( 1.0 - F );
}
void RE_IndirectDiffuse_Physical( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 singleScattering = vec3( 0.0 );
	vec3 multiScattering = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScattering, multiScattering );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScattering, multiScattering );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		vec3 diffuseAlbedo = EON_DirectionalAlbedo( material.diffuseColor, material.diffuseRoughness, dotNV ) * ( 1.0 - material.metalness );
		vec3 diffuse = irradiance * RECIPROCAL_PI * diffuseAlbedo * ( 1.0 - singleScattering - multiScattering );
	#else
		vec3 diffuse = irradiance * BRDF_Lambert( material.diffuseContribution ) * ( 1.0 - singleScattering - multiScattering );
	#endif
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		sheenSpecularIndirect += irradiance * material.sheenColor * sheenAlbedo * RECIPROCAL_PI;
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		diffuse *= sheenEnergyComp;
	#endif
	reflectedLight.indirectDiffuse += diffuse;
}
void RE_IndirectSpecular_Physical( const in vec3 radiance, const in vec3 irradiance, const in vec3 clearcoatRadiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight) {
	#ifdef USE_CLEARCOAT
		clearcoatSpecularIndirect += clearcoatRadiance * EnvironmentBRDF( geometryClearcoatNormal, geometryViewDir, material.clearcoatF0, material.clearcoatF90, material.clearcoatRoughness );
	#endif
	#ifdef USE_SHEEN
		sheenSpecularIndirect += irradiance * material.sheenColor * IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness ) * RECIPROCAL_PI;
 	#endif
	vec3 singleScatteringDielectric = vec3( 0.0 );
	vec3 multiScatteringDielectric = vec3( 0.0 );
	vec3 singleScatteringMetallic = vec3( 0.0 );
	vec3 multiScatteringMetallic = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscatteringIridescence( material.dfg, material.diffuseColor, material.specularF90, material.iridescence, material.iridescenceF0Metallic, singleScatteringMetallic, multiScatteringMetallic );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscattering( material.dfg, material.diffuseColor, material.specularF90, singleScatteringMetallic, multiScatteringMetallic );
	#endif
	vec3 singleScattering = mix( singleScatteringDielectric, singleScatteringMetallic, material.metalness );
	vec3 multiScattering = mix( multiScatteringDielectric, multiScatteringMetallic, material.metalness );
	vec3 totalScatteringDielectric = singleScatteringDielectric + multiScatteringDielectric;
	#ifdef USE_DIFFUSE_ROUGHNESS
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		vec3 diffuse = EON_DirectionalAlbedo( material.diffuseColor, material.diffuseRoughness, dotNV ) * ( 1.0 - material.metalness ) * ( 1.0 - totalScatteringDielectric );
	#else
		vec3 diffuse = material.diffuseContribution * ( 1.0 - totalScatteringDielectric );
	#endif
	vec3 cosineWeightedIrradiance = irradiance * RECIPROCAL_PI;
	vec3 indirectSpecular = radiance * singleScattering;
	indirectSpecular += multiScattering * cosineWeightedIrradiance;
	vec3 indirectDiffuse = diffuse * cosineWeightedIrradiance;
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		indirectSpecular *= sheenEnergyComp;
		indirectDiffuse *= sheenEnergyComp;
	#endif
	reflectedLight.indirectSpecular += indirectSpecular;
	reflectedLight.indirectDiffuse += indirectDiffuse;
}
#define RE_Direct				RE_Direct_Physical
#define RE_Direct_RectArea		RE_Direct_RectArea_Physical
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Physical
#define RE_IndirectSpecular		RE_IndirectSpecular_Physical
float computeSpecularOcclusion( const in float dotNV, const in float ambientOcclusion, const in float roughness ) {
	return saturate( pow( dotNV + ambientOcclusion, exp2( - 16.0 * roughness - 1.0 ) ) - 1.0 + ambientOcclusion );
}`,Hx=`
vec3 geometryPosition = - vViewPosition;
vec3 geometryNormal = normal;
vec3 geometryViewDir = ( isOrthographic ) ? vec3( 0, 0, 1 ) : normalize( vViewPosition );
vec3 geometryClearcoatNormal = vec3( 0.0 );
#ifdef USE_CLEARCOAT
	geometryClearcoatNormal = clearcoatNormal;
#endif
#ifdef USE_IRIDESCENCE
	float dotNVi = saturate( dot( normal, geometryViewDir ) );
	if ( material.iridescenceThickness == 0.0 ) {
		material.iridescence = 0.0;
	} else {
		material.iridescence = saturate( material.iridescence );
	}
	if ( material.iridescence > 0.0 ) {
		vec3 iridescenceFresnelDielectric = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.specularColor );
		vec3 iridescenceFresnelMetallic = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.diffuseColor );
		material.iridescenceFresnel = mix( iridescenceFresnelDielectric, iridescenceFresnelMetallic, material.metalness );
		material.iridescenceF0Dielectric = Schlick_to_F0( iridescenceFresnelDielectric, 1.0, dotNVi );
		material.iridescenceF0Metallic = Schlick_to_F0( iridescenceFresnelMetallic, 1.0, dotNVi );
	}
#endif
#ifdef STANDARD
	float dotNVms = saturate( dot( geometryNormal, geometryViewDir ) );
	material.dfg = texture2D( dfgLUT, vec2( material.roughness, dotNVms ) ).rg;
	#if ( NUM_SUN_LIGHTS > 0 || NUM_DIR_LIGHTS > 0 || NUM_POINT_LIGHTS > 0 || NUM_SPOT_LIGHTS > 0 )
		float EssMs = material.dfg.x + material.dfg.y;
		material.multiScatteringCompensation = 1.0 + material.specularColorBlended * ( 1.0 / EssMs - 1.0 );
	#endif
#endif
IncidentLight directLight;
#if ( NUM_POINT_LIGHTS > 0 ) && defined( RE_Direct )
	PointLight pointLight;
	#if defined( USE_SHADOWMAP ) && NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ ) {
		pointLight = pointLights[ i ];
		getPointLightInfo( pointLight, geometryPosition, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_POINT_LIGHT_SHADOWS ) && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
		pointLightShadow = pointLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getPointShadow( pointShadowMap[ i ], pointLightShadow.shadowMapSize, pointLightShadow.shadowIntensity, pointLightShadow.shadowBias, pointLightShadow.shadowRadius, vPointShadowCoord[ i ], pointLightShadow.shadowCameraNear, pointLightShadow.shadowCameraFar ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SPOT_LIGHTS > 0 ) && defined( RE_Direct )
	SpotLight spotLight;
	vec4 spotColor;
	vec3 spotLightCoord;
	bool inSpotLightMap;
	#if defined( USE_SHADOWMAP ) && NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHTS; i ++ ) {
		spotLight = spotLights[ i ];
		getSpotLightInfo( spotLight, geometryPosition, directLight );
		#if ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#define SPOT_LIGHT_MAP_INDEX UNROLLED_LOOP_INDEX
		#elif ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		#define SPOT_LIGHT_MAP_INDEX NUM_SPOT_LIGHT_MAPS
		#else
		#define SPOT_LIGHT_MAP_INDEX ( UNROLLED_LOOP_INDEX - NUM_SPOT_LIGHT_SHADOWS + NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#endif
		#if ( SPOT_LIGHT_MAP_INDEX < NUM_SPOT_LIGHT_MAPS )
			spotLightCoord = vSpotLightCoord[ i ].xyz / vSpotLightCoord[ i ].w;
			inSpotLightMap = all( lessThan( abs( spotLightCoord * 2. - 1. ), vec3( 1.0 ) ) );
			spotColor = texture2D( spotLightMap[ SPOT_LIGHT_MAP_INDEX ], spotLightCoord.xy );
			directLight.color = inSpotLightMap ? directLight.color * spotColor.rgb : directLight.color;
		#endif
		#undef SPOT_LIGHT_MAP_INDEX
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		spotLightShadow = spotLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( spotShadowMap[ i ], spotLightShadow.shadowMapSize, spotLightShadow.shadowIntensity, spotLightShadow.shadowBias, spotLightShadow.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SUN_LIGHTS > 0 ) && defined( RE_Direct )
	SunLight sunLight;
	#if defined( USE_SHADOWMAP ) && NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHTS; i ++ ) {
		sunLight = sunLights[ i ];
		getSunLightInfo( sunLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SUN_LIGHT_SHADOWS )
		sunLightShadow = sunLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getSunShadow( sunShadowMap[ i ], sunLightShadow, UNROLLED_LOOP_INDEX ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )
	DirectionalLight directionalLight;
	#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHTS; i ++ ) {
		directionalLight = directionalLights[ i ];
		getDirectionalLightInfo( directionalLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_DIR_LIGHT_SHADOWS )
		directionalLightShadow = directionalLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowIntensity, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_RECT_AREA_LIGHTS > 0 ) && defined( RE_Direct_RectArea )
	RectAreaLight rectAreaLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_RECT_AREA_LIGHTS; i ++ ) {
		rectAreaLight = rectAreaLights[ i ];
		RE_Direct_RectArea( rectAreaLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if defined( RE_IndirectDiffuse )
	vec3 iblIrradiance = vec3( 0.0 );
	vec3 irradiance = getAmbientLightIrradiance( ambientLightColor );
	#if defined( USE_LIGHT_PROBES )
		irradiance += getLightProbeIrradiance( lightProbe, geometryNormal );
	#endif
	#if ( NUM_HEMI_LIGHTS > 0 )
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_LIGHT_PROBE_GRIDS > 0
		vec3 probeWorldPos = ( ( vec4( geometryPosition, 1.0 ) - viewMatrix[ 3 ] ) * viewMatrix ).xyz;
		vec3 probeWorldNormal = transformNormalByInverseViewMatrix( geometryNormal, viewMatrix );
		int probeGrid = - 1;
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( isInsideLightProbeGrid( probeWorldPos, probeWorldNormal, probesMin[ i ], probesMax[ i ], probesResolution[ i ] ) ) probeGrid = UNROLLED_LOOP_INDEX;
		}
		#pragma unroll_loop_end
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( probeGrid == UNROLLED_LOOP_INDEX ) irradiance += getLightProbeGridIrradiance( probesSH[ i ], probesMin[ i ], probesMax[ i ], probesResolution[ i ], probeWorldPos, probeWorldNormal );
		}
		#pragma unroll_loop_end
	#endif
#endif
#if defined( RE_IndirectSpecular )
	vec3 radiance = vec3( 0.0 );
	vec3 clearcoatRadiance = vec3( 0.0 );
#endif`,Vx=`#if defined( RE_IndirectDiffuse )
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;
		irradiance += lightMapIrradiance;
	#endif
	#if defined( USE_ENVMAP ) && defined( ENVMAP_TYPE_PMREM )
		#if defined( STANDARD ) || defined( LAMBERT ) || defined( PHONG )
			iblIrradiance += getIBLIrradiance( geometryNormal );
		#endif
	#endif
#endif
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 iblRadiance = getIBLAnisotropyRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 iblRadiance = getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );
	#endif
	#ifdef USE_RETROREFLECTION
		#ifdef USE_ANISOTROPY
			vec3 retroIBLRadiance = getIBLAnisotropyRetroRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
		#else
			vec3 retroIBLRadiance = getIBLRetroRadiance( geometryViewDir, geometryNormal, material.roughness );
		#endif
		iblRadiance = mix( iblRadiance, retroIBLRadiance, saturate( material.retroreflectivity ) );
	#endif
	radiance += iblRadiance;
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIBLRadiance( geometryViewDir, geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,Wx=`#if defined( RE_IndirectDiffuse )
	#if defined( LAMBERT ) || defined( PHONG )
		irradiance += iblIrradiance;
	#endif
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, iblIrradiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,qx=`#if NUM_LIGHT_PROBE_GRIDS > 0
uniform highp sampler3D probesSH[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMin[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMax[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesResolution[ NUM_LIGHT_PROBE_GRIDS ];
bool isInsideLightProbeGrid( vec3 worldPos, vec3 worldNormal, vec3 probesMin, vec3 probesMax, vec3 probesResolution ) {
	vec3 spacing = ( probesMax - probesMin ) / probesResolution;
	vec3 samplePos = worldPos + worldNormal * spacing * 0.5;
	vec3 margin = spacing * 0.01;
	return all( greaterThanEqual( samplePos, probesMin - margin ) ) && all( lessThanEqual( samplePos, probesMax + margin ) );
}
vec3 getLightProbeGridIrradiance( highp sampler3D probesSH, vec3 probesMin, vec3 probesMax, vec3 probesResolution, vec3 worldPos, vec3 worldNormal ) {
	vec3 res = probesResolution;
	vec3 gridRange = probesMax - probesMin;
	vec3 probeSpacing = gridRange / res;
	vec3 samplePos = worldPos + worldNormal * probeSpacing * 0.5;
	vec3 uvw = clamp( ( samplePos - probesMin ) / gridRange, 0.5 / res, 1.0 - 0.5 / res );
	float nz          = res.z;
	float paddedSlices = nz + 2.0;
	float atlasDepth  = 7.0 * paddedSlices;
	float uvZBase     = uvw.z * nz + 1.0;
	vec4 s0 = texture( probesSH, vec3( uvw.xy, ( uvZBase                       ) / atlasDepth ) );
	vec4 s1 = texture( probesSH, vec3( uvw.xy, ( uvZBase +       paddedSlices   ) / atlasDepth ) );
	vec4 s2 = texture( probesSH, vec3( uvw.xy, ( uvZBase + 2.0 * paddedSlices   ) / atlasDepth ) );
	vec4 s3 = texture( probesSH, vec3( uvw.xy, ( uvZBase + 3.0 * paddedSlices   ) / atlasDepth ) );
	vec4 s4 = texture( probesSH, vec3( uvw.xy, ( uvZBase + 4.0 * paddedSlices   ) / atlasDepth ) );
	vec4 s5 = texture( probesSH, vec3( uvw.xy, ( uvZBase + 5.0 * paddedSlices   ) / atlasDepth ) );
	vec4 s6 = texture( probesSH, vec3( uvw.xy, ( uvZBase + 6.0 * paddedSlices   ) / atlasDepth ) );
	vec3 c0 = s0.xyz;
	vec3 c1 = vec3( s0.w, s1.xy );
	vec3 c2 = vec3( s1.zw, s2.x );
	vec3 c3 = s2.yzw;
	vec3 c4 = s3.xyz;
	vec3 c5 = vec3( s3.w, s4.xy );
	vec3 c6 = vec3( s4.zw, s5.x );
	vec3 c7 = s5.yzw;
	vec3 c8 = s6.xyz;
	float x = worldNormal.x, y = worldNormal.y, z = worldNormal.z;
	vec3 result = c0 * 0.886227;
	result += c1 * 2.0 * 0.511664 * y;
	result += c2 * 2.0 * 0.511664 * z;
	result += c3 * 2.0 * 0.511664 * x;
	result += c4 * 2.0 * 0.429043 * x * y;
	result += c5 * 2.0 * 0.429043 * y * z;
	result += c6 * ( 0.743125 * z * z - 0.247708 );
	result += c7 * 2.0 * 0.429043 * x * z;
	result += c8 * 0.429043 * ( x * x - y * y );
	return max( result, vec3( 0.0 ) );
}
#endif`,Xx=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	gl_FragDepth = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,Kx=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,jx=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,Yx=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	vFragDepth = 1.0 + gl_Position.w;
	vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
#endif`,Jx=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = sRGBTransferEOTF( sampledDiffuseColor );
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,$x=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,Zx=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
	#if defined( USE_POINTS_UV )
		vec2 uv = vUv;
	#else
		vec2 uv = ( uvTransform * vec3( gl_PointCoord.x, 1.0 - gl_PointCoord.y, 1 ) ).xy;
	#endif
#endif
#ifdef USE_MAP
	diffuseColor *= texture2D( map, uv );
#endif
#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, uv ).g;
#endif`,Qx=`#if defined( USE_POINTS_UV )
	varying vec2 vUv;
#else
	#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
		uniform mat3 uvTransform;
	#endif
#endif
#ifdef USE_MAP
	uniform sampler2D map;
#endif
#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,ev=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,tv=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,nv=`#ifdef USE_INSTANCING_MORPH
	float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	float morphTargetBaseInfluence = texelFetch( morphTexture, ivec2( 0, gl_InstanceID ), 0 ).r;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		morphTargetInfluences[i] =  texelFetch( morphTexture, ivec2( i + 1, gl_InstanceID ), 0 ).r;
	}
#endif`,iv=`#if defined( USE_MORPHCOLORS )
	#if defined( USE_COLOR_ALPHA )
		vColor *= morphTargetBaseInfluence;
	#elif defined( USE_COLOR )
		vColor.rgb *= morphTargetBaseInfluence;
	#endif
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		#if defined( USE_COLOR_ALPHA )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];
		#elif defined( USE_COLOR )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor.rgb += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];
		#endif
	}
#endif`,sv=`#ifdef USE_MORPHNORMALS
	objectNormal *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,rv=`#ifdef USE_MORPHTARGETS
	#ifndef USE_INSTANCING_MORPH
		uniform float morphTargetBaseInfluence;
		uniform float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	#endif
	uniform sampler2DArray morphTargetsTexture;
	uniform ivec2 morphTargetsTextureSize;
	vec4 getMorph( const in int vertexIndex, const in int morphTargetIndex, const in int offset ) {
		int texelIndex = vertexIndex * MORPHTARGETS_TEXTURE_STRIDE + offset;
		int y = texelIndex / morphTargetsTextureSize.x;
		int x = texelIndex - y * morphTargetsTextureSize.x;
		ivec3 morphUV = ivec3( x, y, morphTargetIndex );
		return texelFetch( morphTargetsTexture, morphUV, 0 );
	}
#endif`,av=`#ifdef USE_MORPHTARGETS
	transformed *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,ov=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
#ifdef FLAT_SHADED
	vec3 fdx = dFdx( vViewPosition );
	vec3 fdy = dFdy( vViewPosition );
	vec3 normal = normalize( cross( fdx, fdy ) );
#else
	vec3 normal = normalize( vNormal );
	#ifdef DOUBLE_SIDED
		normal *= faceDirection;
	#endif
#endif
#if defined( USE_NORMALMAP_TANGENTSPACE ) || defined( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY )
	#ifdef USE_TANGENT
		mat3 tbn = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn = getTangentFrame( - vViewPosition, normal,
		#if defined( USE_NORMALMAP )
			vNormalMapUv
		#elif defined( USE_CLEARCOAT_NORMALMAP )
			vClearcoatNormalMapUv
		#else
			vUv
		#endif
		);
	#endif
	#ifdef DOUBLE_SIDED
		tbn[0] *= faceDirection;
		tbn[1] *= faceDirection;
	#endif
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	#ifdef USE_TANGENT
		mat3 tbn2 = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn2 = getTangentFrame( - vViewPosition, normal, vClearcoatNormalMapUv );
	#endif
	#ifdef DOUBLE_SIDED
		tbn2[0] *= faceDirection;
		tbn2[1] *= faceDirection;
	#endif
#endif
vec3 nonPerturbedNormal = normal;`,cv=`#ifdef USE_NORMALMAP_OBJECTSPACE
	normal = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#ifdef FLIP_SIDED
		normal = - normal;
	#endif
	#ifdef DOUBLE_SIDED
		normal = normal * faceDirection;
	#endif
	normal = normalize( normalMatrix * normal );
#elif defined( USE_NORMALMAP_TANGENTSPACE )
	vec3 mapN = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#if defined( USE_PACKED_NORMALMAP )
		mapN = vec3( mapN.xy, sqrt( saturate( 1.0 - dot( mapN.xy, mapN.xy ) ) ) );
	#endif
	mapN.xy *= normalScale;
	normal = normalize( tbn * mapN );
#elif defined( USE_BUMPMAP )
	normal = perturbNormalArb( - vViewPosition, normal, dHdxy_fwd(), faceDirection );
#endif`,lv=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,uv=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,hv=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
		#ifdef FLIP_SIDED
			vBitangent = - vBitangent;
		#endif
	#endif
#endif`,dv=`#ifdef USE_NORMALMAP
	uniform sampler2D normalMap;
	uniform vec2 normalScale;
#endif
#ifdef USE_NORMALMAP_OBJECTSPACE
	uniform mat3 normalMatrix;
#endif
#if ! defined ( USE_TANGENT ) && ( defined ( USE_NORMALMAP_TANGENTSPACE ) || defined ( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY ) )
	mat3 getTangentFrame( vec3 eye_pos, vec3 surf_norm, vec2 uv ) {
		vec3 q0 = dFdx( eye_pos.xyz );
		vec3 q1 = dFdy( eye_pos.xyz );
		vec2 st0 = dFdx( uv.st );
		vec2 st1 = dFdy( uv.st );
		vec3 N = surf_norm;
		vec3 q1perp = cross( q1, N );
		vec3 q0perp = cross( N, q0 );
		vec3 T = q1perp * st0.x + q0perp * st1.x;
		vec3 B = q1perp * st0.y + q0perp * st1.y;
		float det = max( dot( T, T ), dot( B, B ) );
		float scale = ( det == 0.0 ) ? 0.0 : inversesqrt( det );
		return mat3( T * scale, B * scale, N );
	}
#endif`,fv=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,pv=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,mv=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,gv=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,bv=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,xv=`vec3 packNormalToRGB( const in vec3 normal ) {
	return normalize( normal ) * 0.5 + 0.5;
}
vec3 unpackRGBToNormal( const in vec3 rgb ) {
	return 2.0 * rgb.xyz - 1.0;
}
const float PackUpscale = 256. / 255.;const float UnpackDownscale = 255. / 256.;const float ShiftRight8 = 1. / 256.;
const float Inv255 = 1. / 255.;
const vec4 PackFactors = vec4( 1.0, 256.0, 256.0 * 256.0, 256.0 * 256.0 * 256.0 );
const vec2 UnpackFactors2 = vec2( UnpackDownscale, 1.0 / PackFactors.g );
const vec3 UnpackFactors3 = vec3( UnpackDownscale / PackFactors.rg, 1.0 / PackFactors.b );
const vec4 UnpackFactors4 = vec4( UnpackDownscale / PackFactors.rgb, 1.0 / PackFactors.a );
vec4 packDepthToRGBA( const in float v ) {
	if( v <= 0.0 )
		return vec4( 0., 0., 0., 0. );
	if( v >= 1.0 )
		return vec4( 1., 1., 1., 1. );
	float vuf;
	float af = modf( v * PackFactors.a, vuf );
	float bf = modf( vuf * ShiftRight8, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec4( vuf * Inv255, gf * PackUpscale, bf * PackUpscale, af );
}
vec3 packDepthToRGB( const in float v ) {
	if( v <= 0.0 )
		return vec3( 0., 0., 0. );
	if( v >= 1.0 )
		return vec3( 1., 1., 1. );
	float vuf;
	float bf = modf( v * PackFactors.b, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec3( vuf * Inv255, gf * PackUpscale, bf );
}
vec2 packDepthToRG( const in float v ) {
	if( v <= 0.0 )
		return vec2( 0., 0. );
	if( v >= 1.0 )
		return vec2( 1., 1. );
	float vuf;
	float gf = modf( v * 256., vuf );
	return vec2( vuf * Inv255, gf );
}
float unpackRGBAToDepth( const in vec4 v ) {
	return dot( v, UnpackFactors4 );
}
float unpackRGBToDepth( const in vec3 v ) {
	return dot( v, UnpackFactors3 );
}
float unpackRGToDepth( const in vec2 v ) {
	return v.r * UnpackFactors2.r + v.g * UnpackFactors2.g;
}
vec4 pack2HalfToRGBA( const in vec2 v ) {
	vec4 r = vec4( v.x, fract( v.x * 255.0 ), v.y, fract( v.y * 255.0 ) );
	return vec4( r.x - r.y / 255.0, r.y, r.z - r.w / 255.0, r.w );
}
vec2 unpackRGBATo2Half( const in vec4 v ) {
	return vec2( v.x + ( v.y / 255.0 ), v.z + ( v.w / 255.0 ) );
}
float viewZToOrthographicDepth( const in float viewZ, const in float near, const in float far ) {
	return ( viewZ + near ) / ( near - far );
}
float orthographicDepthToViewZ( const in float depth, const in float near, const in float far ) {
	#ifdef USE_REVERSED_DEPTH_BUFFER
	
		return depth * ( far - near ) - far;
	#else
		return depth * ( near - far ) - near;
	#endif
}
float viewZToPerspectiveDepth( const in float viewZ, const in float near, const in float far ) {
	return ( ( near + viewZ ) * far ) / ( ( far - near ) * viewZ );
}
float perspectiveDepthToViewZ( const in float depth, const in float near, const in float far ) {
	
	#ifdef USE_REVERSED_DEPTH_BUFFER
		return ( near * far ) / ( ( near - far ) * depth - near );
	#else
		return ( near * far ) / ( ( far - near ) * depth - far );
	#endif
}`,vv=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,_v=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,yv=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,Mv=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,Sv=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,wv=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,Ev=`#if NUM_SPOT_LIGHT_COORDS > 0
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#if NUM_SPOT_LIGHT_MAPS > 0
	uniform sampler2D spotLightMap[ NUM_SPOT_LIGHT_MAPS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		#define SUN_LIGHT_CASCADES 2
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#else
			uniform sampler2D sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#endif
		uniform mat4 sunShadowMatrix[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		uniform vec4 sunShadowCascade[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
		struct SunLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SunLightShadow sunLightShadows[ NUM_SUN_LIGHT_SHADOWS ];
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#else
			uniform sampler2D directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#endif
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#else
			uniform sampler2D spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#endif
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform samplerCubeShadow pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#elif defined( SHADOWMAP_TYPE_BASIC )
			uniform samplerCube pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#endif
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float interleavedGradientNoise( vec2 position ) {
			return fract( 52.9829189 * fract( dot( position, vec2( 0.06711056, 0.00583715 ) ) ) );
		}
		vec2 vogelDiskSample( int sampleIndex, int samplesCount, float phi ) {
			const float goldenAngle = 2.399963229728653;
			float r = sqrt( ( float( sampleIndex ) + 0.5 ) / float( samplesCount ) );
			float theta = float( sampleIndex ) * goldenAngle + phi;
			return vec2( cos( theta ), sin( theta ) ) * r;
		}
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float getShadow( sampler2DShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
				vec2 radius = shadowRadius * texelSize;
				float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
				shadow = (
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 0, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 1, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 2, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 3, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 4, 5, phi ) * radius, shadowCoord.z ) )
				) * 0.2;
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#elif defined( SHADOWMAP_TYPE_VSM )
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 distribution = texture2D( shadowMap, shadowCoord.xy ).rg;
				float mean = distribution.x;
				float variance = distribution.y * distribution.y;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					float hard_shadow = step( mean, shadowCoord.z );
				#else
					float hard_shadow = step( shadowCoord.z, mean );
				#endif
				
				if ( hard_shadow == 1.0 ) {
					shadow = 1.0;
				} else {
					variance = max( variance, 0.0000001 );
					float d = shadowCoord.z - mean;
					float p_max = variance / ( variance + d * d );
					p_max = clamp( ( p_max - 0.3 ) / 0.65, 0.0, 1.0 );
					shadow = max( hard_shadow, p_max );
				}
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#else
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				float depth = texture2D( shadowMap, shadowCoord.xy ).r;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					shadow = step( depth, shadowCoord.z );
				#else
					shadow = step( shadowCoord.z, depth );
				#endif
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#endif
	#if NUM_SUN_LIGHT_SHADOWS > 0
		float getSunShadow(
			#if defined( SHADOWMAP_TYPE_PCF )
				sampler2DShadow shadowMap,
			#else
				sampler2D shadowMap,
			#endif
			SunLightShadow sunLightShadow,
			int shadowIndex
		) {
			vec4 shadowWorldPosition = vec4( vSunShadowWorldPosition.xyz + vSunShadowWorldNormal * sunLightShadow.shadowNormalBias, 1.0 );
			float viewDepth = vSunShadowWorldPosition.w;
			int cascadeOffset = shadowIndex * SUN_LIGHT_CASCADES;
			float shadow = 1.0;
			for ( int i = SUN_LIGHT_CASCADES - 1; i >= 0; i -- ) {
				vec4 cascade = sunShadowCascade[ cascadeOffset + i ];
				if ( viewDepth >= cascade.x && viewDepth < cascade.y ) {
					float cascadeShadow = getShadow(
						shadowMap,
						sunLightShadow.shadowMapSize,
						sunLightShadow.shadowIntensity,
						sunLightShadow.shadowBias,
						sunLightShadow.shadowRadius,
						sunShadowMatrix[ cascadeOffset + i ] * shadowWorldPosition
					);
					shadow = mix( cascadeShadow, shadow, smoothstep( cascade.z, cascade.y, viewDepth ) );
				}
			}
			return shadow;
		}
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
	#if defined( SHADOWMAP_TYPE_PCF )
	float getPointShadow( samplerCubeShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 bd3D = normalize( lightToPosition );
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float lightDistance = length( lightToPosition );
			float depthRange = shadowCameraFar - shadowCameraNear;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				float depthA = - shadowCameraNear / depthRange - shadowBias;
				float depthB = shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#else
				float depthA = shadowCameraFar / depthRange + shadowBias;
				float depthB = - shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#endif
			float texelSize = shadowRadius / shadowMapSize.x;
			vec3 absDir = abs( bd3D );
			vec3 tangent = absDir.x > absDir.z ? vec3( 0.0, 1.0, 0.0 ) : vec3( 1.0, 0.0, 0.0 );
			tangent = normalize( cross( bd3D, tangent ) );
			vec3 bitangent = cross( bd3D, tangent );
			float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
			shadow = 0.0;
			for ( int i = 0; i < 5; i ++ ) {
				vec2 offset = vogelDiskSample( i, 5, phi );
				vec3 direction = bd3D + ( tangent * offset.x + bitangent * offset.y ) * texelSize;
				vec3 absDirection = abs( direction );
				float dp = depthA + depthB / max( max( absDirection.x, absDirection.y ), absDirection.z );
				shadow += texture( shadowMap, vec4( direction, dp ) );
			}
			shadow *= 0.2;
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#elif defined( SHADOWMAP_TYPE_BASIC )
	float getPointShadow( samplerCube shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float dp = ( shadowCameraFar * ( viewSpaceZ - shadowCameraNear ) ) / ( viewSpaceZ * ( shadowCameraFar - shadowCameraNear ) );
			dp += shadowBias;
			vec3 bd3D = normalize( lightToPosition );
			float depth = textureCube( shadowMap, bd3D ).r;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				depth = 1.0 - depth;
			#endif
			shadow = step( dp, depth );
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#endif
	#endif
#endif`,Tv=`#if NUM_SPOT_LIGHT_COORDS > 0
	uniform mat4 spotLightMatrix[ NUM_SPOT_LIGHT_COORDS ];
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform mat4 directionalShadowMatrix[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform mat4 pointShadowMatrix[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
#endif`,Av=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_SUN_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
	#ifdef HAS_NORMAL
		vec3 shadowWorldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
	#else
		vec3 shadowWorldNormal = vec3( 0.0 );
	#endif
	vec4 shadowWorldPosition;
#endif
#if defined( USE_SHADOWMAP )
	#if NUM_SUN_LIGHT_SHADOWS > 0
		vSunShadowWorldPosition = vec4( worldPosition.xyz, - mvPosition.z );
		vSunShadowWorldNormal = shadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * directionalLightShadows[ i ].shadowNormalBias, 0 );
			vDirectionalShadowCoord[ i ] = directionalShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * pointLightShadows[ i ].shadowNormalBias, 0 );
			vPointShadowCoord[ i ] = pointShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
#endif
#if NUM_SPOT_LIGHT_COORDS > 0
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_COORDS; i ++ ) {
		shadowWorldPosition = worldPosition;
		#if ( defined( USE_SHADOWMAP ) && UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
			shadowWorldPosition.xyz += shadowWorldNormal * spotLightShadows[ i ].shadowNormalBias;
		#endif
		vSpotLightCoord[ i ] = spotLightMatrix[ i ] * shadowWorldPosition;
	}
	#pragma unroll_loop_end
#endif`,Rv=`float getShadowMask() {
	float shadow = 1.0;
	#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHT_SHADOWS; i ++ ) {
		sunLight = sunLightShadows[ i ];
		shadow *= receiveShadow ? getSunShadow( sunShadowMap[ i ], sunLight, UNROLLED_LOOP_INDEX ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
		directionalLight = directionalLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( directionalShadowMap[ i ], directionalLight.shadowMapSize, directionalLight.shadowIntensity, directionalLight.shadowBias, directionalLight.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_SHADOWS; i ++ ) {
		spotLight = spotLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( spotShadowMap[ i ], spotLight.shadowMapSize, spotLight.shadowIntensity, spotLight.shadowBias, spotLight.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0 && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
	PointLightShadow pointLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
		pointLight = pointLightShadows[ i ];
		shadow *= receiveShadow ? getPointShadow( pointShadowMap[ i ], pointLight.shadowMapSize, pointLight.shadowIntensity, pointLight.shadowBias, pointLight.shadowRadius, vPointShadowCoord[ i ], pointLight.shadowCameraNear, pointLight.shadowCameraFar ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#endif
	return shadow;
}`,Cv=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,Pv=`#ifdef USE_SKINNING
	uniform mat4 bindMatrix;
	uniform mat4 bindMatrixInverse;
	uniform highp sampler2D boneTexture;
	mat4 getBoneMatrix( const in float i ) {
		int size = textureSize( boneTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( boneTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( boneTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( boneTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( boneTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
#endif`,Lv=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,Iv=`#ifdef USE_SKINNING
	mat4 skinMatrix = mat4( 0.0 );
	skinMatrix += skinWeight.x * boneMatX;
	skinMatrix += skinWeight.y * boneMatY;
	skinMatrix += skinWeight.z * boneMatZ;
	skinMatrix += skinWeight.w * boneMatW;
	skinMatrix = bindMatrixInverse * skinMatrix * bindMatrix;
	objectNormal = vec4( skinMatrix * vec4( objectNormal, 0.0 ) ).xyz;
	#ifdef USE_TANGENT
		objectTangent = vec4( skinMatrix * vec4( objectTangent, 0.0 ) ).xyz;
	#endif
#endif`,Dv=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,Fv=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,Nv=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,kv=`#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
uniform float toneMappingExposure;
vec3 LinearToneMapping( vec3 color ) {
	return saturate( toneMappingExposure * color );
}
vec3 ReinhardToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	return saturate( color / ( vec3( 1.0 ) + color ) );
}
vec3 CineonToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	color = max( vec3( 0.0 ), color - 0.004 );
	return pow( ( color * ( 6.2 * color + 0.5 ) ) / ( color * ( 6.2 * color + 1.7 ) + 0.06 ), vec3( 2.2 ) );
}
vec3 RRTAndODTFit( vec3 v ) {
	vec3 a = v * ( v + 0.0245786 ) - 0.000090537;
	vec3 b = v * ( 0.983729 * v + 0.4329510 ) + 0.238081;
	return a / b;
}
vec3 ACESFilmicToneMapping( vec3 color ) {
	const mat3 ACESInputMat = mat3(
		vec3( 0.59719, 0.07600, 0.02840 ),		vec3( 0.35458, 0.90834, 0.13383 ),
		vec3( 0.04823, 0.01566, 0.83777 )
	);
	const mat3 ACESOutputMat = mat3(
		vec3(  1.60475, -0.10208, -0.00327 ),		vec3( -0.53108,  1.10813, -0.07276 ),
		vec3( -0.07367, -0.00605,  1.07602 )
	);
	color *= toneMappingExposure / 0.6;
	color = ACESInputMat * color;
	color = RRTAndODTFit( color );
	color = ACESOutputMat * color;
	return saturate( color );
}
const mat3 LINEAR_REC2020_TO_LINEAR_SRGB = mat3(
	vec3( 1.6605, - 0.1246, - 0.0182 ),
	vec3( - 0.5876, 1.1329, - 0.1006 ),
	vec3( - 0.0728, - 0.0083, 1.1187 )
);
const mat3 LINEAR_SRGB_TO_LINEAR_REC2020 = mat3(
	vec3( 0.6274, 0.0691, 0.0164 ),
	vec3( 0.3293, 0.9195, 0.0880 ),
	vec3( 0.0433, 0.0113, 0.8956 )
);
vec3 agxDefaultContrastApprox( vec3 x ) {
	vec3 x2 = x * x;
	vec3 x4 = x2 * x2;
	return + 15.5 * x4 * x2
		- 40.14 * x4 * x
		+ 31.96 * x4
		- 6.868 * x2 * x
		+ 0.4298 * x2
		+ 0.1191 * x
		- 0.00232;
}
vec3 AgXToneMapping( vec3 color ) {
	const mat3 AgXInsetMatrix = mat3(
		vec3( 0.856627153315983, 0.137318972929847, 0.11189821299995 ),
		vec3( 0.0951212405381588, 0.761241990602591, 0.0767994186031903 ),
		vec3( 0.0482516061458583, 0.101439036467562, 0.811302368396859 )
	);
	const mat3 AgXOutsetMatrix = mat3(
		vec3( 1.1271005818144368, - 0.1413297634984383, - 0.14132976349843826 ),
		vec3( - 0.11060664309660323, 1.157823702216272, - 0.11060664309660294 ),
		vec3( - 0.016493938717834573, - 0.016493938717834257, 1.2519364065950405 )
	);
	const float AgxMinEv = - 12.47393;	const float AgxMaxEv = 4.026069;
	color *= toneMappingExposure;
	color = LINEAR_SRGB_TO_LINEAR_REC2020 * color;
	color = AgXInsetMatrix * color;
	color = max( color, 1e-10 );	color = log2( color );
	color = ( color - AgxMinEv ) / ( AgxMaxEv - AgxMinEv );
	color = clamp( color, 0.0, 1.0 );
	color = agxDefaultContrastApprox( color );
	color = AgXOutsetMatrix * color;
	color = pow( max( vec3( 0.0 ), color ), vec3( 2.2 ) );
	color = LINEAR_REC2020_TO_LINEAR_SRGB * color;
	color = clamp( color, 0.0, 1.0 );
	return color;
}
vec3 NeutralToneMapping( vec3 color ) {
	const float StartCompression = 0.8 - 0.04;
	const float Desaturation = 0.15;
	color *= toneMappingExposure;
	float x = min( color.r, min( color.g, color.b ) );
	float offset = x < 0.08 ? x - 6.25 * x * x : 0.04;
	color -= offset;
	float peak = max( color.r, max( color.g, color.b ) );
	if ( peak < StartCompression ) return color;
	float d = 1. - StartCompression;
	float newPeak = 1. - d * d / ( peak + d - StartCompression );
	color *= newPeak / peak;
	float g = 1. - 1. / ( Desaturation * ( peak - newPeak ) + 1. );
	return mix( color, vec3( newPeak ), g );
}
vec3 CustomToneMapping( vec3 color ) { return color; }`,Uv=`#ifdef USE_TRANSMISSION
	material.transmission = transmission;
	material.transmissionAlpha = 1.0;
	material.thickness = thickness;
	material.attenuationDistance = attenuationDistance;
	material.attenuationColor = attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		material.transmission *= texture2D( transmissionMap, vTransmissionMapUv ).r;
	#endif
	#ifdef USE_THICKNESSMAP
		material.thickness *= texture2D( thicknessMap, vThicknessMapUv ).g;
	#endif
	vec3 pos = vWorldPosition;
	vec3 v = normalize( cameraPosition - pos );
	vec3 n = transformNormalByInverseViewMatrix( normal, viewMatrix );
	vec4 transmitted = getIBLVolumeRefraction(
		n, v, material.roughness, material.diffuseContribution, material.specularColorBlended, material.specularF90,
		pos, modelMatrix, viewMatrix, projectionMatrix, material.dispersion, material.ior, material.thickness,
		material.attenuationColor, material.attenuationDistance );
	material.transmissionAlpha = mix( material.transmissionAlpha, transmitted.a, material.transmission );
	totalDiffuse = mix( totalDiffuse, transmitted.rgb, material.transmission );
#endif`,Ov=`#ifdef USE_TRANSMISSION
	uniform float transmission;
	uniform float thickness;
	uniform float attenuationDistance;
	uniform vec3 attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		uniform sampler2D transmissionMap;
	#endif
	#ifdef USE_THICKNESSMAP
		uniform sampler2D thicknessMap;
	#endif
	uniform vec2 transmissionSamplerSize;
	uniform sampler2D transmissionSamplerMap;
	uniform mat4 modelMatrix;
	uniform mat4 projectionMatrix;
	varying vec3 vWorldPosition;
	float w0( float a ) {
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - a + 3.0 ) - 3.0 ) + 1.0 );
	}
	float w1( float a ) {
		return ( 1.0 / 6.0 ) * ( a *  a * ( 3.0 * a - 6.0 ) + 4.0 );
	}
	float w2( float a ){
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - 3.0 * a + 3.0 ) + 3.0 ) + 1.0 );
	}
	float w3( float a ) {
		return ( 1.0 / 6.0 ) * ( a * a * a );
	}
	float g0( float a ) {
		return w0( a ) + w1( a );
	}
	float g1( float a ) {
		return w2( a ) + w3( a );
	}
	float h0( float a ) {
		return - 1.0 + w1( a ) / ( w0( a ) + w1( a ) );
	}
	float h1( float a ) {
		return 1.0 + w3( a ) / ( w2( a ) + w3( a ) );
	}
	vec4 bicubic( sampler2D tex, vec2 uv, vec4 texelSize, float lod ) {
		uv = uv * texelSize.zw + 0.5;
		vec2 iuv = floor( uv );
		vec2 fuv = fract( uv );
		float g0x = g0( fuv.x );
		float g1x = g1( fuv.x );
		float h0x = h0( fuv.x );
		float h1x = h1( fuv.x );
		float h0y = h0( fuv.y );
		float h1y = h1( fuv.y );
		vec2 p0 = ( vec2( iuv.x + h0x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p1 = ( vec2( iuv.x + h1x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p2 = ( vec2( iuv.x + h0x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		vec2 p3 = ( vec2( iuv.x + h1x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		return g0( fuv.y ) * ( g0x * textureLod( tex, p0, lod ) + g1x * textureLod( tex, p1, lod ) ) +
			g1( fuv.y ) * ( g0x * textureLod( tex, p2, lod ) + g1x * textureLod( tex, p3, lod ) );
	}
	vec4 textureBicubic( sampler2D sampler, vec2 uv, float lod ) {
		vec2 fLodSize = vec2( textureSize( sampler, int( lod ) ) );
		vec2 cLodSize = vec2( textureSize( sampler, int( lod + 1.0 ) ) );
		vec2 fLodSizeInv = 1.0 / fLodSize;
		vec2 cLodSizeInv = 1.0 / cLodSize;
		vec4 fSample = bicubic( sampler, uv, vec4( fLodSizeInv, fLodSize ), floor( lod ) );
		vec4 cSample = bicubic( sampler, uv, vec4( cLodSizeInv, cLodSize ), ceil( lod ) );
		return mix( fSample, cSample, fract( lod ) );
	}
	vec3 getVolumeTransmissionRay( const in vec3 n, const in vec3 v, const in float thickness, const in float ior, const in mat4 modelMatrix ) {
		vec3 refractionVector = refract( - v, normalize( n ), 1.0 / ior );
		vec3 modelScale;
		modelScale.x = length( vec3( modelMatrix[ 0 ].xyz ) );
		modelScale.y = length( vec3( modelMatrix[ 1 ].xyz ) );
		modelScale.z = length( vec3( modelMatrix[ 2 ].xyz ) );
		return normalize( refractionVector ) * thickness * modelScale;
	}
	float applyIorToRoughness( const in float roughness, const in float ior ) {
		return roughness * clamp( ior * 2.0 - 2.0, 0.0, 1.0 );
	}
	vec4 getTransmissionSample( const in vec2 fragCoord, const in float roughness, const in float ior ) {
		float lod = log2( transmissionSamplerSize.x ) * applyIorToRoughness( roughness, ior );
		return textureBicubic( transmissionSamplerMap, fragCoord.xy, lod );
	}
	vec3 volumeAttenuation( const in float transmissionDistance, const in vec3 attenuationColor, const in float attenuationDistance ) {
		if ( isinf( attenuationDistance ) ) {
			return vec3( 1.0 );
		} else {
			vec3 attenuationCoefficient = -log( attenuationColor ) / attenuationDistance;
			vec3 transmittance = exp( - attenuationCoefficient * transmissionDistance );			return transmittance;
		}
	}
	vec4 getIBLVolumeRefraction( const in vec3 n, const in vec3 v, const in float roughness, const in vec3 diffuseColor,
		const in vec3 specularColor, const in float specularF90, const in vec3 position, const in mat4 modelMatrix,
		const in mat4 viewMatrix, const in mat4 projMatrix, const in float dispersion, const in float ior, const in float thickness,
		const in vec3 attenuationColor, const in float attenuationDistance ) {
		vec4 transmittedLight;
		vec3 transmittance;
		#ifdef USE_DISPERSION
			float halfSpread = ( ior - 1.0 ) * 0.025 * dispersion;
			vec3 iors = vec3( ior - halfSpread, ior, ior + halfSpread );
			for ( int i = 0; i < 3; i ++ ) {
				vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, iors[ i ], modelMatrix );
				vec3 refractedRayExit = position + transmissionRay;
				vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
				vec2 refractionCoords = ndcPos.xy / ndcPos.w;
				refractionCoords += 1.0;
				refractionCoords /= 2.0;
				vec4 transmissionSample = getTransmissionSample( refractionCoords, roughness, iors[ i ] );
				transmittedLight[ i ] = transmissionSample[ i ];
				transmittedLight.a += transmissionSample.a;
				transmittance[ i ] = diffuseColor[ i ] * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance )[ i ];
			}
			transmittedLight.a /= 3.0;
		#else
			vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, ior, modelMatrix );
			vec3 refractedRayExit = position + transmissionRay;
			vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
			vec2 refractionCoords = ndcPos.xy / ndcPos.w;
			refractionCoords += 1.0;
			refractionCoords /= 2.0;
			transmittedLight = getTransmissionSample( refractionCoords, roughness, ior );
			transmittance = diffuseColor * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance );
		#endif
		vec3 attenuatedColor = transmittance * transmittedLight.rgb;
		vec3 F = EnvironmentBRDF( n, v, specularColor, specularF90, roughness );
		float transmittanceFactor = ( transmittance.r + transmittance.g + transmittance.b ) / 3.0;
		return vec4( ( 1.0 - F ) * attenuatedColor, 1.0 - ( 1.0 - transmittedLight.a ) * transmittanceFactor );
	}
#endif`,Bv=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_SPECULARMAP
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,zv=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	uniform mat3 mapTransform;
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	uniform mat3 alphaMapTransform;
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	uniform mat3 lightMapTransform;
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	uniform mat3 aoMapTransform;
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	uniform mat3 bumpMapTransform;
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	uniform mat3 normalMapTransform;
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_DISPLACEMENTMAP
	uniform mat3 displacementMapTransform;
	varying vec2 vDisplacementMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	uniform mat3 emissiveMapTransform;
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	uniform mat3 metalnessMapTransform;
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	uniform mat3 roughnessMapTransform;
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	uniform mat3 diffuseRoughnessMapTransform;
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	uniform mat3 anisotropyMapTransform;
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	uniform mat3 clearcoatMapTransform;
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform mat3 clearcoatNormalMapTransform;
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform mat3 clearcoatRoughnessMapTransform;
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	uniform mat3 sheenColorMapTransform;
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	uniform mat3 sheenRoughnessMapTransform;
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	uniform mat3 iridescenceMapTransform;
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform mat3 iridescenceThicknessMapTransform;
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SPECULARMAP
	uniform mat3 specularMapTransform;
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	uniform mat3 specularColorMapTransform;
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	uniform mat3 specularIntensityMapTransform;
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,Gv=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	vUv = vec3( uv, 1 ).xy;
#endif
#ifdef USE_MAP
	vMapUv = ( mapTransform * vec3( MAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ALPHAMAP
	vAlphaMapUv = ( alphaMapTransform * vec3( ALPHAMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_LIGHTMAP
	vLightMapUv = ( lightMapTransform * vec3( LIGHTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_AOMAP
	vAoMapUv = ( aoMapTransform * vec3( AOMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_BUMPMAP
	vBumpMapUv = ( bumpMapTransform * vec3( BUMPMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_NORMALMAP
	vNormalMapUv = ( normalMapTransform * vec3( NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DISPLACEMENTMAP
	vDisplacementMapUv = ( displacementMapTransform * vec3( DISPLACEMENTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_EMISSIVEMAP
	vEmissiveMapUv = ( emissiveMapTransform * vec3( EMISSIVEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_METALNESSMAP
	vMetalnessMapUv = ( metalnessMapTransform * vec3( METALNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ROUGHNESSMAP
	vRoughnessMapUv = ( roughnessMapTransform * vec3( ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	vDiffuseRoughnessMapUv = ( diffuseRoughnessMapTransform * vec3( DIFFUSE_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ANISOTROPYMAP
	vAnisotropyMapUv = ( anisotropyMapTransform * vec3( ANISOTROPYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOATMAP
	vClearcoatMapUv = ( clearcoatMapTransform * vec3( CLEARCOATMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	vClearcoatNormalMapUv = ( clearcoatNormalMapTransform * vec3( CLEARCOAT_NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	vClearcoatRoughnessMapUv = ( clearcoatRoughnessMapTransform * vec3( CLEARCOAT_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCEMAP
	vIridescenceMapUv = ( iridescenceMapTransform * vec3( IRIDESCENCEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	vIridescenceThicknessMapUv = ( iridescenceThicknessMapTransform * vec3( IRIDESCENCE_THICKNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_COLORMAP
	vSheenColorMapUv = ( sheenColorMapTransform * vec3( SHEEN_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	vSheenRoughnessMapUv = ( sheenRoughnessMapTransform * vec3( SHEEN_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULARMAP
	vSpecularMapUv = ( specularMapTransform * vec3( SPECULARMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_COLORMAP
	vSpecularColorMapUv = ( specularColorMapTransform * vec3( SPECULAR_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	vSpecularIntensityMapUv = ( specularIntensityMapTransform * vec3( SPECULAR_INTENSITYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_TRANSMISSIONMAP
	vTransmissionMapUv = ( transmissionMapTransform * vec3( TRANSMISSIONMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_THICKNESSMAP
	vThicknessMapUv = ( thicknessMapTransform * vec3( THICKNESSMAP_UV, 1 ) ).xy;
#endif`,Hv=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,Vv=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,Wv=`uniform sampler2D t2D;
uniform float backgroundIntensity;
varying vec2 vUv;
void main() {
	vec4 texColor = texture2D( t2D, vUv );
	#ifdef DECODE_VIDEO_TEXTURE
		texColor = vec4( mix( pow( texColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), texColor.rgb * 0.0773993808, vec3( lessThanEqual( texColor.rgb, vec3( 0.04045 ) ) ) ), texColor.w );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,qv=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,Xv=`uniform float backgroundBlurriness;
uniform float backgroundIntensity;
uniform mat3 backgroundRotation;
varying vec3 vWorldDirection;
#include <envmap_common_pars_fragment>
void main() {
	#ifdef ENVMAP_TYPE_PMREM
		vec4 texColor = textureLod( envMap, backgroundRotation * vWorldDirection, roughnessToMip( backgroundBlurriness ) );
	#else
		vec4 texColor = textureCube( envMap, backgroundRotation * vWorldDirection );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Kv=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,jv=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Yv=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
varying vec2 vHighPrecisionZW;
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vHighPrecisionZW = gl_Position.zw;
}`,Jv=`#if DEPTH_PACKING == 3200
	uniform float opacity;
#endif
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
varying vec2 vHighPrecisionZW;
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#if DEPTH_PACKING == 3200
		diffuseColor.a = opacity;
	#endif
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <logdepthbuf_fragment>
	#ifdef USE_REVERSED_DEPTH_BUFFER
		float fragCoordZ = vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ];
	#else
		float fragCoordZ = 0.5 * vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ] + 0.5;
	#endif
	#if DEPTH_PACKING == 3200
		gl_FragColor = vec4( vec3( 1.0 - fragCoordZ ), opacity );
	#elif DEPTH_PACKING == 3201
		gl_FragColor = packDepthToRGBA( fragCoordZ );
	#elif DEPTH_PACKING == 3202
		gl_FragColor = vec4( packDepthToRGB( fragCoordZ ), 1.0 );
	#elif DEPTH_PACKING == 3203
		gl_FragColor = vec4( packDepthToRG( fragCoordZ ), 0.0, 1.0 );
	#endif
}`,$v=`#define DISTANCE
varying vec3 vWorldPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <worldpos_vertex>
	#include <clipping_planes_vertex>
	vWorldPosition = worldPosition.xyz;
}`,Zv=`#define DISTANCE
uniform vec3 referencePosition;
uniform float nearDistance;
uniform float farDistance;
varying vec3 vWorldPosition;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	float dist = length( vWorldPosition - referencePosition );
	dist = ( dist - nearDistance ) / ( farDistance - nearDistance );
	dist = saturate( dist );
	gl_FragColor = vec4( dist, 0.0, 0.0, 1.0 );
}`,Qv=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,e1=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,t1=`uniform float scale;
attribute float lineDistance;
varying float vLineDistance;
#include <common>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	vLineDistance = scale * lineDistance;
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,n1=`uniform vec3 diffuse;
uniform float opacity;
uniform float dashSize;
uniform float totalSize;
varying float vLineDistance;
#include <common>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	if ( mod( vLineDistance, totalSize ) > dashSize ) {
		discard;
	}
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,i1=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#if defined ( USE_ENVMAP ) || defined ( USE_SKINNING )
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinbase_vertex>
		#include <skinnormal_vertex>
		#include <defaultnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <fog_vertex>
}`,s1=`uniform vec3 diffuse;
uniform float opacity;
#ifndef FLAT_SHADED
	varying vec3 vNormal;
#endif
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		reflectedLight.indirectDiffuse += lightMapTexel.rgb * lightMapIntensity * RECIPROCAL_PI;
	#else
		reflectedLight.indirectDiffuse += vec3( 1.0 );
	#endif
	#include <aomap_fragment>
	reflectedLight.indirectDiffuse *= diffuseColor.rgb;
	vec3 outgoingLight = reflectedLight.indirectDiffuse;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,r1=`#define LAMBERT
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,a1=`#define LAMBERT
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_lambert_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_lambert_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,o1=`#define MATCAP
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <displacementmap_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
	vViewPosition = - mvPosition.xyz;
}`,c1=`#define MATCAP
uniform vec3 diffuse;
uniform float opacity;
uniform sampler2D matcap;
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	vec3 viewDir = normalize( vViewPosition );
	vec3 x = normalize( vec3( viewDir.z, 0.0, - viewDir.x ) );
	vec3 y = cross( viewDir, x );
	vec2 uv = vec2( dot( x, normal ), dot( y, normal ) ) * 0.495 + 0.5;
	#ifdef USE_MATCAP
		vec4 matcapColor = texture2D( matcap, uv );
	#else
		vec4 matcapColor = vec4( vec3( mix( 0.2, 0.8, uv.y ) ), 1.0 );
	#endif
	vec3 outgoingLight = diffuseColor.rgb * matcapColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,l1=`#define NORMAL
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	vViewPosition = - mvPosition.xyz;
#endif
}`,u1=`#define NORMAL
uniform float opacity;
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <uv_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 0.0, 0.0, 0.0, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	gl_FragColor = vec4( normalize( normal ) * 0.5 + 0.5, diffuseColor.a );
	#ifdef OPAQUE
		gl_FragColor.a = 1.0;
	#endif
}`,h1=`#define PHONG
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,d1=`#define PHONG
uniform vec3 diffuse;
uniform vec3 emissive;
uniform vec3 specular;
uniform float shininess;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_phong_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_phong_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + reflectedLight.directSpecular + reflectedLight.indirectSpecular + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,f1=`#define STANDARD
varying vec3 vViewPosition;
#ifdef USE_TRANSMISSION
	varying vec3 vWorldPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
#ifdef USE_TRANSMISSION
	vWorldPosition = worldPosition.xyz;
#endif
}`,p1=`#define STANDARD
#ifdef PHYSICAL
	#define IOR
	#define USE_SPECULAR
#endif
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float roughness;
uniform float metalness;
uniform float opacity;
#ifdef IOR
	uniform float ior;
#endif
#ifdef USE_SPECULAR
	uniform float specularIntensity;
	uniform vec3 specularColor;
	#ifdef USE_SPECULAR_COLORMAP
		uniform sampler2D specularColorMap;
	#endif
	#ifdef USE_SPECULAR_INTENSITYMAP
		uniform sampler2D specularIntensityMap;
	#endif
#endif
#ifdef USE_CLEARCOAT
	uniform float clearcoat;
	uniform float clearcoatRoughness;
#endif
#ifdef USE_DIFFUSE_ROUGHNESS
	uniform float diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		uniform sampler2D diffuseRoughnessMap;
	#endif
#endif
#ifdef USE_DISPERSION
	uniform float dispersion;
#endif
#ifdef USE_RETROREFLECTION
	uniform float retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	uniform float iridescence;
	uniform float iridescenceIOR;
	uniform float iridescenceThicknessMinimum;
	uniform float iridescenceThicknessMaximum;
#endif
#ifdef USE_SHEEN
	uniform vec3 sheenColor;
	uniform float sheenRoughness;
	#ifdef USE_SHEEN_COLORMAP
		uniform sampler2D sheenColorMap;
	#endif
	#ifdef USE_SHEEN_ROUGHNESSMAP
		uniform sampler2D sheenRoughnessMap;
	#endif
#endif
#ifdef USE_ANISOTROPY
	uniform vec2 anisotropyVector;
	#ifdef USE_ANISOTROPYMAP
		uniform sampler2D anisotropyMap;
	#endif
#endif
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <iridescence_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_physical_pars_fragment>
#include <transmission_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <clearcoat_pars_fragment>
#include <iridescence_pars_fragment>
#include <roughnessmap_pars_fragment>
#include <metalnessmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <roughnessmap_fragment>
	#include <metalnessmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <clearcoat_normal_fragment_begin>
	#include <clearcoat_normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_physical_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;
	vec3 totalSpecular = reflectedLight.directSpecular + reflectedLight.indirectSpecular;
	#include <transmission_fragment>
	vec3 outgoingLight = totalDiffuse + totalSpecular + totalEmissiveRadiance;
	#ifdef USE_SHEEN
 
		outgoingLight = outgoingLight + sheenSpecularDirect + sheenSpecularIndirect;
 
 	#endif
	#ifdef USE_CLEARCOAT
		float dotNVcc = saturate( dot( geometryClearcoatNormal, geometryViewDir ) );
		vec3 Fcc = F_Schlick( material.clearcoatF0, material.clearcoatF90, dotNVcc );
		outgoingLight = outgoingLight * ( 1.0 - material.clearcoat * Fcc ) + ( clearcoatSpecularDirect + clearcoatSpecularIndirect ) * material.clearcoat;
	#endif
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,m1=`#define TOON
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,g1=`#define TOON
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <gradientmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_toon_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_toon_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,b1=`uniform float size;
uniform float scale;
#include <common>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
#ifdef USE_POINTS_UV
	varying vec2 vUv;
	uniform mat3 uvTransform;
#endif
void main() {
	#ifdef USE_POINTS_UV
		vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	#endif
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	gl_PointSize = size;
	#ifdef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) gl_PointSize *= ( scale / - mvPosition.z );
	#endif
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <fog_vertex>
}`,x1=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <color_pars_fragment>
#include <map_particle_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_particle_fragment>
	#include <color_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,v1=`#include <common>
#include <batching_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <shadowmap_pars_vertex>
void main() {
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,_1=`uniform vec3 color;
uniform float opacity;
#include <common>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <logdepthbuf_pars_fragment>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
void main() {
	#include <logdepthbuf_fragment>
	gl_FragColor = vec4( color, opacity * ( 1.0 - getShadowMask() ) );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,y1=`uniform float rotation;
uniform vec2 center;
#include <common>
#include <uv_pars_vertex>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	vec4 mvPosition = modelViewMatrix[ 3 ];
	vec2 scale = vec2( length( modelMatrix[ 0 ].xyz ), length( modelMatrix[ 1 ].xyz ) );
	#ifndef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) scale *= - mvPosition.z;
	#endif
	vec2 alignedPosition = ( position.xy - ( center - vec2( 0.5 ) ) ) * scale;
	vec2 rotatedPosition;
	rotatedPosition.x = cos( rotation ) * alignedPosition.x - sin( rotation ) * alignedPosition.y;
	rotatedPosition.y = sin( rotation ) * alignedPosition.x + cos( rotation ) * alignedPosition.y;
	mvPosition.xy += rotatedPosition;
	gl_Position = projectionMatrix * mvPosition;
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,M1=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,ot={alphahash_fragment:Wb,alphahash_pars_fragment:qb,alphamap_fragment:Xb,alphamap_pars_fragment:Kb,alphatest_fragment:jb,alphatest_pars_fragment:Yb,aomap_fragment:Jb,aomap_pars_fragment:$b,batching_pars_vertex:Zb,batching_vertex:Qb,begin_vertex:ex,beginnormal_vertex:tx,bsdfs:nx,iridescence_fragment:ix,bumpmap_pars_fragment:sx,clipping_planes_fragment:rx,clipping_planes_pars_fragment:ax,clipping_planes_pars_vertex:ox,clipping_planes_vertex:cx,color_fragment:lx,color_pars_fragment:ux,color_pars_vertex:hx,color_vertex:dx,common:fx,defaultnormal_vertex:px,displacementmap_pars_vertex:mx,displacementmap_vertex:gx,emissivemap_fragment:bx,emissivemap_pars_fragment:xx,colorspace_fragment:vx,colorspace_pars_fragment:_x,envmap_fragment:yx,envmap_common_pars_fragment:Mx,envmap_pars_fragment:Sx,envmap_pars_vertex:wx,envmap_physical_pars_fragment:Nx,envmap_vertex:Ex,fog_vertex:Tx,fog_pars_vertex:Ax,fog_fragment:Rx,fog_pars_fragment:Cx,gradientmap_pars_fragment:Px,lightmap_pars_fragment:Lx,lights_lambert_fragment:Ix,lights_lambert_pars_fragment:Dx,lights_pars_begin:Fx,lights_toon_fragment:kx,lights_toon_pars_fragment:Ux,lights_phong_fragment:Ox,lights_phong_pars_fragment:Bx,lights_physical_fragment:zx,lights_physical_pars_fragment:Gx,lights_fragment_begin:Hx,lights_fragment_maps:Vx,lights_fragment_end:Wx,lightprobes_pars_fragment:qx,logdepthbuf_fragment:Xx,logdepthbuf_pars_fragment:Kx,logdepthbuf_pars_vertex:jx,logdepthbuf_vertex:Yx,map_fragment:Jx,map_pars_fragment:$x,map_particle_fragment:Zx,map_particle_pars_fragment:Qx,metalnessmap_fragment:ev,metalnessmap_pars_fragment:tv,morphinstance_vertex:nv,morphcolor_vertex:iv,morphnormal_vertex:sv,morphtarget_pars_vertex:rv,morphtarget_vertex:av,normal_fragment_begin:ov,normal_fragment_maps:cv,normal_pars_fragment:lv,normal_pars_vertex:uv,normal_vertex:hv,normalmap_pars_fragment:dv,clearcoat_normal_fragment_begin:fv,clearcoat_normal_fragment_maps:pv,clearcoat_pars_fragment:mv,iridescence_pars_fragment:gv,opaque_fragment:bv,packing:xv,premultiplied_alpha_fragment:vv,project_vertex:_v,dithering_fragment:yv,dithering_pars_fragment:Mv,roughnessmap_fragment:Sv,roughnessmap_pars_fragment:wv,shadowmap_pars_fragment:Ev,shadowmap_pars_vertex:Tv,shadowmap_vertex:Av,shadowmask_pars_fragment:Rv,skinbase_vertex:Cv,skinning_pars_vertex:Pv,skinning_vertex:Lv,skinnormal_vertex:Iv,specularmap_fragment:Dv,specularmap_pars_fragment:Fv,tonemapping_fragment:Nv,tonemapping_pars_fragment:kv,transmission_fragment:Uv,transmission_pars_fragment:Ov,uv_pars_fragment:Bv,uv_pars_vertex:zv,uv_vertex:Gv,worldpos_vertex:Hv,background_vert:Vv,background_frag:Wv,backgroundCube_vert:qv,backgroundCube_frag:Xv,cube_vert:Kv,cube_frag:jv,depth_vert:Yv,depth_frag:Jv,distance_vert:$v,distance_frag:Zv,equirect_vert:Qv,equirect_frag:e1,linedashed_vert:t1,linedashed_frag:n1,meshbasic_vert:i1,meshbasic_frag:s1,meshlambert_vert:r1,meshlambert_frag:a1,meshmatcap_vert:o1,meshmatcap_frag:c1,meshnormal_vert:l1,meshnormal_frag:u1,meshphong_vert:h1,meshphong_frag:d1,meshphysical_vert:f1,meshphysical_frag:p1,meshtoon_vert:m1,meshtoon_frag:g1,points_vert:b1,points_frag:x1,shadow_vert:v1,shadow_frag:_1,sprite_vert:y1,sprite_frag:M1},ke={common:{diffuse:{value:new Ve(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new rt},alphaMap:{value:null},alphaMapTransform:{value:new rt},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new rt}},envmap:{envMap:{value:null},envMapRotation:{value:new rt},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98},dfgLUT:{value:null}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new rt}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new rt}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new rt},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new rt},normalScale:{value:new _e(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new rt},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new rt}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new rt}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new rt}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new Ve(16777215)}},lights:{ambientLightColor:{value:[]},lightProbe:{value:[]},sunLights:{value:[],properties:{direction:{},color:{}}},sunLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},sunShadowMatrix:{value:[]},sunShadowCascade:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null},probesSH:{value:[]},probesMin:{value:[]},probesMax:{value:[]},probesResolution:{value:[]}},points:{diffuse:{value:new Ve(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new rt},alphaTest:{value:0},uvTransform:{value:new rt}},sprite:{diffuse:{value:new Ve(16777215)},opacity:{value:1},center:{value:new _e(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new rt},alphaMap:{value:null},alphaMapTransform:{value:new rt},alphaTest:{value:0}}},Fi={basic:{uniforms:Sn([ke.common,ke.specularmap,ke.envmap,ke.aomap,ke.lightmap,ke.fog]),vertexShader:ot.meshbasic_vert,fragmentShader:ot.meshbasic_frag},lambert:{uniforms:Sn([ke.common,ke.specularmap,ke.envmap,ke.aomap,ke.lightmap,ke.emissivemap,ke.bumpmap,ke.normalmap,ke.displacementmap,ke.fog,ke.lights,{emissive:{value:new Ve(0)},envMapIntensity:{value:1}}]),vertexShader:ot.meshlambert_vert,fragmentShader:ot.meshlambert_frag},phong:{uniforms:Sn([ke.common,ke.specularmap,ke.envmap,ke.aomap,ke.lightmap,ke.emissivemap,ke.bumpmap,ke.normalmap,ke.displacementmap,ke.fog,ke.lights,{emissive:{value:new Ve(0)},specular:{value:new Ve(1118481)},shininess:{value:30},envMapIntensity:{value:1}}]),vertexShader:ot.meshphong_vert,fragmentShader:ot.meshphong_frag},standard:{uniforms:Sn([ke.common,ke.envmap,ke.aomap,ke.lightmap,ke.emissivemap,ke.bumpmap,ke.normalmap,ke.displacementmap,ke.roughnessmap,ke.metalnessmap,ke.fog,ke.lights,{emissive:{value:new Ve(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:ot.meshphysical_vert,fragmentShader:ot.meshphysical_frag},toon:{uniforms:Sn([ke.common,ke.aomap,ke.lightmap,ke.emissivemap,ke.bumpmap,ke.normalmap,ke.displacementmap,ke.gradientmap,ke.fog,ke.lights,{emissive:{value:new Ve(0)}}]),vertexShader:ot.meshtoon_vert,fragmentShader:ot.meshtoon_frag},matcap:{uniforms:Sn([ke.common,ke.bumpmap,ke.normalmap,ke.displacementmap,ke.fog,{matcap:{value:null}}]),vertexShader:ot.meshmatcap_vert,fragmentShader:ot.meshmatcap_frag},points:{uniforms:Sn([ke.points,ke.fog]),vertexShader:ot.points_vert,fragmentShader:ot.points_frag},dashed:{uniforms:Sn([ke.common,ke.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:ot.linedashed_vert,fragmentShader:ot.linedashed_frag},depth:{uniforms:Sn([ke.common,ke.displacementmap]),vertexShader:ot.depth_vert,fragmentShader:ot.depth_frag},normal:{uniforms:Sn([ke.common,ke.bumpmap,ke.normalmap,ke.displacementmap,{opacity:{value:1}}]),vertexShader:ot.meshnormal_vert,fragmentShader:ot.meshnormal_frag},sprite:{uniforms:Sn([ke.sprite,ke.fog]),vertexShader:ot.sprite_vert,fragmentShader:ot.sprite_frag},background:{uniforms:{uvTransform:{value:new rt},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:ot.background_vert,fragmentShader:ot.background_frag},backgroundCube:{uniforms:{envMap:{value:null},backgroundBlurriness:{value:0},backgroundIntensity:{value:1},backgroundRotation:{value:new rt}},vertexShader:ot.backgroundCube_vert,fragmentShader:ot.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:ot.cube_vert,fragmentShader:ot.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:ot.equirect_vert,fragmentShader:ot.equirect_frag},distance:{uniforms:Sn([ke.common,ke.displacementmap,{referencePosition:{value:new q},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:ot.distance_vert,fragmentShader:ot.distance_frag},shadow:{uniforms:Sn([ke.lights,ke.fog,{color:{value:new Ve(0)},opacity:{value:1}}]),vertexShader:ot.shadow_vert,fragmentShader:ot.shadow_frag}};Fi.physical={uniforms:Sn([Fi.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new rt},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new rt},clearcoatNormalScale:{value:new _e(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new rt},diffuseRoughness:{value:0},diffuseRoughnessMap:{value:null},diffuseRoughnessMapTransform:{value:new rt},dispersion:{value:0},retroreflectivity:{value:0},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new rt},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new rt},sheen:{value:0},sheenColor:{value:new Ve(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new rt},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new rt},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new rt},transmissionSamplerSize:{value:new _e},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new rt},attenuationDistance:{value:0},attenuationColor:{value:new Ve(0)},specularColor:{value:new Ve(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new rt},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new rt},anisotropyVector:{value:new _e},anisotropyMap:{value:null},anisotropyMapTransform:{value:new rt}}]),vertexShader:ot.meshphysical_vert,fragmentShader:ot.meshphysical_frag};var zl={r:0,b:0,g:0},S1=new $e,Gm=new rt;Gm.set(-1,0,0,0,1,0,0,0,1);function w1(s,e,t,n,i,r){let a=new Ve(0),o=i===!0?0:1,c,l,u=null,h=0,d=null;function f(_){let w=_.isScene===!0?_.background:null;if(w&&w.isTexture){let M=_.backgroundBlurriness>0;w=e.get(w,M)}return w}function p(_){let w=!1,M=f(_);M===null?g(a,o):M&&M.isColor&&(g(M,1),w=!0);let C=s.xr.getEnvironmentBlendMode();C==="additive"?t.buffers.color.setClear(0,0,0,1,r):C==="alpha-blend"&&t.buffers.color.setClear(0,0,0,0,r),(s.autoClear||w)&&(t.buffers.depth.setTest(!0),t.buffers.depth.setMask(!0),t.buffers.color.setMask(!0),s.clear(s.autoClearColor,s.autoClearDepth,s.autoClearStencil))}function v(_,w){let M=f(w);M&&M.isCubeTexture?(l===void 0&&(l=new bt(new Wr(1,1,1),new fn({name:"BackgroundCubeMaterial",uniforms:or(Fi.backgroundCube.uniforms),vertexShader:Fi.backgroundCube.vertexShader,fragmentShader:Fi.backgroundCube.fragmentShader,side:Qt,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),l.geometry.deleteAttribute("normal"),l.geometry.deleteAttribute("uv"),l.onBeforeRender=function(C,S,x){this.matrixWorld.copyPosition(x.matrixWorld)},Object.defineProperty(l.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),n.update(l)),l.material.uniforms.envMap.value=M,l.material.uniforms.backgroundBlurriness.value=w.backgroundBlurriness,l.material.uniforms.backgroundIntensity.value=w.backgroundIntensity,l.material.uniforms.backgroundRotation.value.setFromMatrix4(S1.makeRotationFromEuler(w.backgroundRotation)).transpose(),M.isRenderTargetTexture===!1&&l.material.uniforms.backgroundRotation.value.premultiply(Gm),l.material.toneMapped=ht.getTransfer(M.colorSpace)!==Tt,(u!==M||h!==M.version||d!==s.toneMapping)&&(l.material.needsUpdate=!0,u=M,h=M.version,d=s.toneMapping),l.layers.enableAll(),_.unshift(l,l.geometry,l.material,0,0,null)):M&&M.isTexture&&(c===void 0&&(c=new bt(new vi(2,2),new fn({name:"BackgroundMaterial",uniforms:or(Fi.background.uniforms),vertexShader:Fi.background.vertexShader,fragmentShader:Fi.background.fragmentShader,side:On,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),c.geometry.deleteAttribute("normal"),Object.defineProperty(c.material,"map",{get:function(){return this.uniforms.t2D.value}}),n.update(c)),c.material.uniforms.t2D.value=M,c.material.uniforms.backgroundIntensity.value=w.backgroundIntensity,c.material.toneMapped=ht.getTransfer(M.colorSpace)!==Tt,M.matrixAutoUpdate===!0&&M.updateMatrix(),c.material.uniforms.uvTransform.value.copy(M.matrix),(u!==M||h!==M.version||d!==s.toneMapping)&&(c.material.needsUpdate=!0,u=M,h=M.version,d=s.toneMapping),c.layers.enableAll(),_.unshift(c,c.geometry,c.material,0,0,null))}function g(_,w){_.getRGB(zl,$h(s)),t.buffers.color.setClear(zl.r,zl.g,zl.b,w,r)}function m(){l!==void 0&&(l.geometry.dispose(),l.material.dispose(),l=void 0),c!==void 0&&(c.geometry.dispose(),c.material.dispose(),c=void 0)}return{getClearColor:function(){return a},setClearColor:function(_,w=1){a.set(_),o=w,g(a,o)},getClearAlpha:function(){return o},setClearAlpha:function(_){o=_,g(a,o)},render:p,addToRenderList:v,dispose:m}}function E1(s,e){let t=s.getParameter(s.MAX_VERTEX_ATTRIBS),n={},i=d(null),r=i,a=!1;function o(A,D,B,I,z){let V=!1,O=h(A,I,B,D);r!==O&&(r=O,l(r.object)),V=f(A,I,B,z),V&&p(A,I,B,z),z!==null&&e.update(z,s.ELEMENT_ARRAY_BUFFER),(V||a)&&(a=!1,M(A,D,B,I),z!==null&&s.bindBuffer(s.ELEMENT_ARRAY_BUFFER,e.get(z).buffer))}function c(){return s.createVertexArray()}function l(A){return s.bindVertexArray(A)}function u(A){return s.deleteVertexArray(A)}function h(A,D,B,I){let z=I.wireframe===!0,V=n[D.id];V===void 0&&(V={},n[D.id]=V);let O=A.isInstancedMesh===!0?A.id:0,Y=V[O];Y===void 0&&(Y={},V[O]=Y);let K=Y[B.id];K===void 0&&(K={},Y[B.id]=K);let Z=K[z];return Z===void 0&&(Z=d(c()),K[z]=Z),Z}function d(A){let D=[],B=[],I=[];for(let z=0;z<t;z++)D[z]=0,B[z]=0,I[z]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:D,enabledAttributes:B,attributeDivisors:I,object:A,attributes:{},index:null}}function f(A,D,B,I){let z=r.attributes,V=D.attributes,O=0,Y=B.getAttributes();for(let K in Y)if(Y[K].location>=0){let Q=z[K],fe=V[K];if(fe===void 0&&(K==="instanceMatrix"&&A.instanceMatrix&&(fe=A.instanceMatrix),K==="instanceColor"&&A.instanceColor&&(fe=A.instanceColor)),Q===void 0||Q.attribute!==fe||fe&&Q.data!==fe.data)return!0;O++}return r.attributesNum!==O||r.index!==I}function p(A,D,B,I){let z={},V=D.attributes,O=0,Y=B.getAttributes();for(let K in Y)if(Y[K].location>=0){let Q=V[K];Q===void 0&&(K==="instanceMatrix"&&A.instanceMatrix&&(Q=A.instanceMatrix),K==="instanceColor"&&A.instanceColor&&(Q=A.instanceColor));let fe={};fe.attribute=Q,Q&&Q.data&&(fe.data=Q.data),z[K]=fe,O++}r.attributes=z,r.attributesNum=O,r.index=I}function v(){let A=r.newAttributes;for(let D=0,B=A.length;D<B;D++)A[D]=0}function g(A){m(A,0)}function m(A,D){let B=r.newAttributes,I=r.enabledAttributes,z=r.attributeDivisors;B[A]=1,I[A]===0&&(s.enableVertexAttribArray(A),I[A]=1),z[A]!==D&&(s.vertexAttribDivisor(A,D),z[A]=D)}function _(){let A=r.newAttributes,D=r.enabledAttributes;for(let B=0,I=D.length;B<I;B++)D[B]!==A[B]&&(s.disableVertexAttribArray(B),D[B]=0)}function w(A,D,B,I,z,V,O){O===!0?s.vertexAttribIPointer(A,D,B,z,V):s.vertexAttribPointer(A,D,B,I,z,V)}function M(A,D,B,I){v();let z=I.attributes,V=B.getAttributes(),O=D.defaultAttributeValues;for(let Y in V){let K=V[Y];if(K.location>=0){let Z=z[Y];if(Z===void 0&&(Y==="instanceMatrix"&&A.instanceMatrix&&(Z=A.instanceMatrix),Y==="instanceColor"&&A.instanceColor&&(Z=A.instanceColor)),Z!==void 0){let Q=Z.normalized,fe=Z.itemSize,Te=e.get(Z);if(Te===void 0)continue;let ne=Te.buffer,me=Te.type,Ee=Te.bytesPerElement,ze=me===s.INT||me===s.UNSIGNED_INT||Z.gpuType===Jc;if(Z.isInterleavedBufferAttribute){let ye=Z.data,Ie=ye.isInterleavedBuffer===!0?ye.stride:ye.itemSize,yt=Z.offset;if(ye.isInstancedInterleavedBuffer||ye.isInstancedBufferAttribute){for(let Ge=0;Ge<K.locationSize;Ge++)m(K.location+Ge,ye.meshPerAttribute);A.isInstancedMesh!==!0&&I._maxInstanceCount===void 0&&(I._maxInstanceCount=ye.meshPerAttribute*ye.count)}else for(let Ge=0;Ge<K.locationSize;Ge++)g(K.location+Ge);s.bindBuffer(s.ARRAY_BUFFER,ne);for(let Ge=0;Ge<K.locationSize;Ge++)w(K.location+Ge,fe/K.locationSize,me,Q,Ie*Ee,(yt+fe/K.locationSize*Ge)*Ee,ze)}else{if(Z.isInstancedBufferAttribute){for(let ye=0;ye<K.locationSize;ye++)m(K.location+ye,Z.meshPerAttribute);A.isInstancedMesh!==!0&&I._maxInstanceCount===void 0&&(I._maxInstanceCount=Z.meshPerAttribute*Z.count)}else for(let ye=0;ye<K.locationSize;ye++)g(K.location+ye);s.bindBuffer(s.ARRAY_BUFFER,ne);for(let ye=0;ye<K.locationSize;ye++)w(K.location+ye,fe/K.locationSize,me,Q,fe*Ee,fe/K.locationSize*ye*Ee,ze)}}else if(O!==void 0){let Q=O[Y];if(Q!==void 0)switch(Q.length){case 2:s.vertexAttrib2fv(K.location,Q);break;case 3:s.vertexAttrib3fv(K.location,Q);break;case 4:s.vertexAttrib4fv(K.location,Q);break;default:s.vertexAttrib1fv(K.location,Q)}}}}_()}function C(){E();for(let A in n){let D=n[A];for(let B in D){let I=D[B];for(let z in I){let V=I[z];for(let O in V)u(V[O].object),delete V[O];delete I[z]}}delete n[A]}}function S(A){if(n[A.id]===void 0)return;let D=n[A.id];for(let B in D){let I=D[B];for(let z in I){let V=I[z];for(let O in V)u(V[O].object),delete V[O];delete I[z]}}delete n[A.id]}function x(A){for(let D in n){let B=n[D];for(let I in B){let z=B[I];if(z[A.id]===void 0)continue;let V=z[A.id];for(let O in V)u(V[O].object),delete V[O];delete z[A.id]}}}function y(A){for(let D in n){let B=n[D],I=A.isInstancedMesh===!0?A.id:0,z=B[I];if(z!==void 0){for(let V in z){let O=z[V];for(let Y in O)u(O[Y].object),delete O[Y];delete z[V]}delete B[I],Object.keys(B).length===0&&delete n[D]}}}function E(){b(),a=!0,r!==i&&(r=i,l(r.object))}function b(){i.geometry=null,i.program=null,i.wireframe=!1}return{setup:o,reset:E,resetDefaultState:b,dispose:C,releaseStatesOfGeometry:S,releaseStatesOfObject:y,releaseStatesOfProgram:x,initAttributes:v,enableAttribute:g,disableUnusedAttributes:_}}function T1(s,e,t){let n;function i(c){n=c}function r(c,l){s.drawArrays(n,c,l),t.update(l,n,1)}function a(c,l,u){u!==0&&(s.drawArraysInstanced(n,c,l,u),t.update(l,n,u))}function o(c,l,u){if(u===0)return;e.get("WEBGL_multi_draw").multiDrawArraysWEBGL(n,c,0,l,0,u);let d=0;for(let f=0;f<u;f++)d+=l[f];t.update(d,n,1)}this.setMode=i,this.render=r,this.renderInstances=a,this.renderMultiDraw=o}function A1(s,e,t,n){let i;function r(){if(i!==void 0)return i;if(e.has("EXT_texture_filter_anisotropic")===!0){let x=e.get("EXT_texture_filter_anisotropic");i=s.getParameter(x.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else i=0;return i}function a(x){return!(x!==bn&&n.convert(x)!==s.getParameter(s.IMPLEMENTATION_COLOR_READ_FORMAT))}function o(x){let y=x===Ln&&(e.has("EXT_color_buffer_half_float")||e.has("EXT_color_buffer_float"));return!(x!==gn&&x!==jn&&!y&&n.convert(x)!==s.getParameter(s.IMPLEMENTATION_COLOR_READ_TYPE))}function c(x){if(x==="highp"){if(s.getShaderPrecisionFormat(s.VERTEX_SHADER,s.HIGH_FLOAT).precision>0&&s.getShaderPrecisionFormat(s.FRAGMENT_SHADER,s.HIGH_FLOAT).precision>0)return"highp";x="mediump"}return x==="mediump"&&s.getShaderPrecisionFormat(s.VERTEX_SHADER,s.MEDIUM_FLOAT).precision>0&&s.getShaderPrecisionFormat(s.FRAGMENT_SHADER,s.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let l=t.precision!==void 0?t.precision:"highp",u=c(l);u!==l&&(Je("WebGLRenderer:",l,"not supported, using",u,"instead."),l=u);let h=t.reversedDepthBuffer===!0&&e.has("EXT_clip_control"),d=t.logarithmicDepthBuffer===!0&&h===!1;t.reversedDepthBuffer===!0&&h===!1&&Je("WebGLRenderer: Unable to use reversed depth buffer due to missing EXT_clip_control extension. Fallback to default depth buffer."),t.logarithmicDepthBuffer===!0&&h===!0&&Je("WebGLRenderer: Logarithmic depth buffer is ignored when reversed depth buffer is enabled.");let f=s.getParameter(s.MAX_TEXTURE_IMAGE_UNITS),p=s.getParameter(s.MAX_VERTEX_TEXTURE_IMAGE_UNITS),v=s.getParameter(s.MAX_TEXTURE_SIZE),g=s.getParameter(s.MAX_CUBE_MAP_TEXTURE_SIZE),m=s.getParameter(s.MAX_VERTEX_ATTRIBS),_=s.getParameter(s.MAX_VERTEX_UNIFORM_VECTORS),w=s.getParameter(s.MAX_VARYING_VECTORS),M=s.getParameter(s.MAX_FRAGMENT_UNIFORM_VECTORS),C=s.getParameter(s.MAX_SAMPLES),S=s.getParameter(s.SAMPLES);return{isWebGL2:!0,getMaxAnisotropy:r,getMaxPrecision:c,textureFormatReadable:a,textureTypeReadable:o,precision:l,logarithmicDepthBuffer:d,reversedDepthBuffer:h,maxTextures:f,maxVertexTextures:p,maxTextureSize:v,maxCubemapSize:g,maxAttributes:m,maxVertexUniforms:_,maxVaryings:w,maxFragmentUniforms:M,maxSamples:C,samples:S}}function R1(s){let e=this,t=null,n=0,i=!1,r=!1,a=new Xn,o=new rt,c={value:null,needsUpdate:!1};this.uniform=c,this.numPlanes=0,this.numIntersection=0,this.init=function(h,d){let f=h.length!==0||d||n!==0||i;return i=d,n=h.length,f},this.beginShadows=function(){r=!0,u(null)},this.endShadows=function(){r=!1},this.setGlobalState=function(h,d){t=u(h,d,0)},this.setState=function(h,d,f){let p=h.clippingPlanes,v=h.clipIntersection,g=h.clipShadows,m=s.get(h);if(!i||p===null||p.length===0||r&&!g)r?u(null):l();else{let _=r?0:n,w=_*4,M=m.clippingState||null;c.value=M,M=u(p,d,w,f);for(let C=0;C!==w;++C)M[C]=t[C];m.clippingState=M,this.numIntersection=v?this.numPlanes:0,this.numPlanes+=_}};function l(){c.value!==t&&(c.value=t,c.needsUpdate=n>0),e.numPlanes=n,e.numIntersection=0}function u(h,d,f,p){let v=h!==null?h.length:0,g=null;if(v!==0){if(g=c.value,p!==!0||g===null){let m=f+v*4,_=d.matrixWorldInverse;o.getNormalMatrix(_),(g===null||g.length<m)&&(g=new Float32Array(m));for(let w=0,M=f;w!==v;++w,M+=4)a.copy(h[w]).applyMatrix4(_,o),a.normal.toArray(g,M),g[M+3]=a.constant}c.value=g,c.needsUpdate=!0}return e.numPlanes=v,e.numIntersection=0,g}}var wo=class extends qt{constructor(e=1,t={}){super(e,e,t),this.isWebGLCubeRenderTarget=!0;let n={width:e,height:e,depth:1},i=[n,n,n,n,n,n];this.texture=new qa(i),this._setTextureOptions(t),this.texture.isRenderTargetTexture=!0}fromEquirectangularTexture(e,t){this.texture.type=t.type,this.texture.colorSpace=t.colorSpace,this.texture.generateMipmaps=t.generateMipmaps,this.texture.minFilter=t.minFilter,this.texture.magFilter=t.magFilter;let n={uniforms:{tEquirect:{value:null}},vertexShader:`

				varying vec3 vWorldDirection;

				vec3 transformDirection( in vec3 dir, in mat4 matrix ) {

					return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );

				}

				void main() {

					vWorldDirection = transformDirection( position, modelMatrix );

					#include <begin_vertex>
					#include <project_vertex>

				}
			`,fragmentShader:`

				uniform sampler2D tEquirect;

				varying vec3 vWorldDirection;

				#include <common>

				void main() {

					vec3 direction = normalize( vWorldDirection );

					vec2 sampleUV = equirectUv( direction );

					gl_FragColor = texture2D( tEquirect, sampleUV );

				}
			`},i=new Wr(5,5,5),r=new fn({name:"CubemapFromEquirect",uniforms:or(n.uniforms),vertexShader:n.vertexShader,fragmentShader:n.fragmentShader,side:Qt,blending:ir});r.uniforms.tEquirect.value=t;let a=new bt(i,r),o=t.minFilter;return t.minFilter===Mn&&(t.minFilter=Ut),new $r(1,10,this).update(e,a),t.minFilter=o,a.geometry.dispose(),a.material.dispose(),this}clear(e,t=!0,n=!0,i=!0){let r=e.getRenderTarget();for(let a=0;a<6;a++)e.setRenderTarget(this,a),e.clear(t,n,i);e.setRenderTarget(r)}},vm=256,C1=3,P1=20,Hm=256,Vm=16,L1=3,I1=new q,D1=new Ve,Ps=class s{constructor(e){this._renderer=e,this._cubeSize=0,this._sourceTarget=null,this._cubeCamera=new $r(1,10,null),this._boxMesh=new bt(new Wr(5,5,5),null),this._cubemapMaterial=null,this._equirectMaterial=null,this._blurMaterial=null,this._ggxMaterial=null,this._integrationMaterial=null}fromScene(e,t=0,n=.1,i=100,r={}){let{size:a=256,position:o=I1}=r,c=this._renderer;this._setSize(a);let l=this._allocateTarget(),u=this._getSourceTarget(!0);t>0&&(u.texture.mipmapsAutoUpdate=!1);let h=c.autoClear,d=c.autoClearColor,f=c.autoClearDepth,p=c.autoClearStencil,v=e.background;c.autoClear=!0,c.autoClearColor=!0,c.autoClearDepth=!0,c.autoClearStencil=!0,v===null&&(e.background=c.getClearColor(D1));let g=new $r(n,i,u);return g.position.copy(o),g.update(c,e),c.autoClear=h,c.autoClearColor=d,c.autoClearDepth=f,c.autoClearStencil=p,e.background=v,t>0&&(u.texture.mipmapsAutoUpdate=!0,this._blur(l,t)),this._applyPMREM(l),l}fromEquirectangular(e,t=null){return this._fromTexture(e,t)}fromCubemap(e,t=null){return this._fromTexture(e,t)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=Mm(),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=ym(),this._compileMaterial(this._equirectMaterial))}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._ggxMaterial!==null&&this._ggxMaterial.dispose(),this._integrationMaterial!==null&&this._integrationMaterial.dispose(),this._boxMesh.geometry.dispose()}static lodToRoughness(e,t){return t>0?1-Math.sqrt(1-e/t):0}_setSize(e){this._cubeSize=Math.max(vm,Kh(e))}_fromTexture(e,t){e.mapping===rr||e.mapping===ea?this._setSize(e.image.length===0?vm:e.image[0].width||e.image[0].image.width):this._setSize(e.image.width/4);let n=t||this._allocateTarget();return this._textureToCubemap(e),this._applyPMREM(n),n}_allocateTarget(){let e=this._cubeSize,t=_m(e,!1,!1),n=Math.log2(e)-C1;for(let i=0;i<=n;i++)t.texture.mipmaps.push({width:e>>i,height:e>>i});return t.texture.name="PMREM",t.texture.isPMREMTexture=!0,t}_getSourceTarget(e=!1){let t=this._cubeSize,n=this._sourceTarget;return(n===null||n.width!==t||e&&n.depthBuffer===!1)&&(n!==null&&n.dispose(),this._sourceTarget=_m(t,!0,e)),this._sourceTarget}_compileMaterial(e){this._boxMesh.material=e,this._renderer.compile(this._boxMesh,this._cubeCamera.children[0])}_renderCube(e,t,n){let i=this._boxMesh,r=this._cubeCamera;i.material=n,r.renderTarget=e,r.activeMipmapLevel=t;let a=e.width>>t;e.viewport.set(0,0,a,a),r.update(this._renderer,i),e.viewport.set(0,0,e.width,e.height)}_textureToCubemap(e){let t;e.mapping===rr||e.mapping===ea?(this._cubemapMaterial===null&&(this._cubemapMaterial=Mm()),t=this._cubemapMaterial,t.uniforms.flipEnvMap.value=e.isRenderTargetTexture===!1?-1:1):(this._equirectMaterial===null&&(this._equirectMaterial=ym()),t=this._equirectMaterial),t.uniforms.envMap.value=e,this._renderCube(this._getSourceTarget(),0,t)}_applyPMREM(e){this._ggxMaterial===null&&(this._ggxMaterial=F1(),this._integrationMaterial=N1());let t=this._cubeSize,n=e.texture.mipmaps.length-1,i=this._ggxMaterial.uniforms;i.envMap.value=this._sourceTarget.texture;let r=this._integrationMaterial.uniforms;r.envMap.value=this._sourceTarget.texture,r.sourceLod.value=Math.log2(t/Vm);for(let a=0;a<=n;a++){let o=s.lodToRoughness(a,n);if(a>n-L1)r.roughness.value=o,this._renderCube(e,a,this._integrationMaterial);else{let c=o>0?Math.log2(t)+.5*Math.log2(6/(Hm*Math.pow(o,4)))+.5:0;i.roughness.value=o,i.lodBias.value=c,this._renderCube(e,a,this._ggxMaterial)}}}_blur(e,t){this._blurMaterial===null&&(this._blurMaterial=k1());let n=this._blurMaterial,i=n.uniforms,r=this._sourceTarget;i.sigma.value=Math.min(t,Math.PI)/Math.SQRT2,i.envMap.value=r.texture,this._renderCube(e,0,n),i.envMap.value=e.texture,this._renderCube(r,0,n)}};function _m(s,e,t){return new wo(s,{minFilter:Mn,generateMipmaps:e,type:Ln,colorSpace:Cn,depthBuffer:t})}function Eo(s,e,t){return new fn({name:s,uniforms:e,vertexShader:ot.cube_vert,fragmentShader:t,side:Qt,blending:ir,depthTest:!1,depthWrite:!1})}function F1(){return Eo("PMREMGGXConvolution",{envMap:{value:null},roughness:{value:0},lodBias:{value:0}},`

		#define GGX_SAMPLES ${Hm}u

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float lodBias;

		#include <common>

		// Van der Corput radical inverse
		float radicalInverse_VdC( uint bits ) {

			bits = ( bits << 16u ) | ( bits >> 16u );
			bits = ( ( bits & 0x55555555u ) << 1u ) | ( ( bits & 0xAAAAAAAAu ) >> 1u );
			bits = ( ( bits & 0x33333333u ) << 2u ) | ( ( bits & 0xCCCCCCCCu ) >> 2u );
			bits = ( ( bits & 0x0F0F0F0Fu ) << 4u ) | ( ( bits & 0xF0F0F0F0u ) >> 4u );
			bits = ( ( bits & 0x00FF00FFu ) << 8u ) | ( ( bits & 0xFF00FF00u ) >> 8u );
			return float( bits ) * 2.3283064365386963e-10; // / 0x100000000

		}

		// Hammersley sequence
		vec2 hammersley( uint i, uint N ) {

			return vec2( float( i ) / float( N ), radicalInverse_VdC( i ) );

		}

		void main() {

			vec3 N = normalize( vWorldDirection );

			// For very low roughness, just sample the environment directly
			if ( roughness < 0.001 ) {

				gl_FragColor = vec4( textureLod( envMap, N, 0.0 ).rgb, 1.0 );
				return;

			}

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			// Tangent space basis for VNDF sampling
			vec3 up = abs( N.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, N ) );
			vec3 bitangent = cross( N, tangent );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			for ( uint i = 0u; i < GGX_SAMPLES; i ++ ) {

				vec2 Xi = hammersley( i, GGX_SAMPLES );

				// With V = N, sample the reflected direction directly.
				float invQ = 1.0 / ( 1.0 - Xi.x + alpha2 * Xi.x );
				float NdotL = ( 1.0 - Xi.x - alpha2 * Xi.x ) * invQ;

				if ( NdotL > 0.0 ) {

					float phi = 2.0 * PI * Xi.y;
					float sinTheta = 2.0 * alpha * sqrt( Xi.x * ( 1.0 - Xi.x ) ) * invQ;
					vec3 L = N * NdotL + ( tangent * cos( phi ) + bitangent * sin( phi ) ) * sinTheta;

					// Match the source mip to the sample's solid angle. The terms
					// independent of the sample are precomputed in lodBias.
					float d = alpha2 * invQ;
					float lod = max( log2( d ) + lodBias, 0.0 );

					// Weight by NdotL for the split-sum approximation
					prefilteredColor += textureLod( envMap, L, lod ).rgb * NdotL;
					totalWeight += NdotL;

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function N1(){return Eo("PMREMGGXIntegration",{envMap:{value:null},roughness:{value:0},sourceLod:{value:0},sourceSize:{value:Vm}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float sourceLod;
		uniform int sourceSize;

		void main() {

			vec3 N = normalize( vWorldDirection );

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			float texelSize = 2.0 / float( sourceSize );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			// Pair opposite texels: only the one in N's hemisphere contributes.
			for ( int face = 0; face < 3; face ++ ) {

				for ( int y = 0; y < sourceSize; y ++ ) {

					for ( int x = 0; x < sourceSize; x ++ ) {

						vec2 uv = ( vec2( x, y ) + 0.5 ) * texelSize - 1.0;
						vec3 texelDirection = face == 0 ? vec3( 1.0, uv ) : ( face == 1 ? vec3( uv.x, 1.0, uv.y ) : vec3( uv, 1.0 ) );

						float invDistance = inversesqrt( 1.0 + dot( uv, uv ) );
						float NdotL = dot( N, texelDirection );
						texelDirection *= NdotL < 0.0 ? - 1.0 : 1.0;
						NdotL = abs( NdotL ) * invDistance;

						// With V = N, NdotH squared is ( 1 + NdotL ) / 2. Common factors
						// in the GGX distribution and texel solid angle cancel when normalized.
						float d = 1.0 + alpha2 + ( alpha2 - 1.0 ) * NdotL;
						float weight = NdotL * invDistance * invDistance * invDistance / ( d * d );

						prefilteredColor += textureLod( envMap, texelDirection, sourceLod ).rgb * weight;
						totalWeight += weight;

					}

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function k1(){return Eo("PMREMSphericalGaussianBlur",{envMap:{value:null},sigma:{value:0}},`

		#define SAMPLES ${P1}
		#define GOLDEN_ANGLE 2.39996322973

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float sigma;

		#include <common>

		void main() {

			vec3 outputDirection = normalize( vWorldDirection );

			vec3 up = abs( outputDirection.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, outputDirection ) );
			vec3 bitangent = cross( outputDirection, tangent );

			// Truncate the kernel at three standard deviations or at the antipode.
			float thetaMax = min( 3.0 * sigma, PI );
			float truncation = 1.0 - exp( - 0.5 * thetaMax * thetaMax / ( sigma * sigma ) );

			vec3 accumColor = vec3( 0.0 );
			float accumWeight = 0.0;

			for ( int i = 0; i < SAMPLES; i ++ ) {

				// Stratified inverse-CDF sampling of the Gaussian, placed on a golden-angle spiral.
				float stratum = ( float( i ) + 0.5 ) / float( SAMPLES );
				float theta = sigma * sqrt( - 2.0 * log( 1.0 - stratum * truncation ) );
				float phi = float( i ) * GOLDEN_ANGLE;

				vec3 offset = cos( phi ) * tangent + sin( phi ) * bitangent;
				vec3 sampleDirection = cos( theta ) * outputDirection + sin( theta ) * offset;

				// Correct the planar sample density to solid angle.
				float weight = sin( theta ) / theta;

				accumColor += weight * textureLod( envMap, sampleDirection, 0.0 ).rgb;
				accumWeight += weight;

			}

			gl_FragColor = vec4( accumColor / accumWeight, 1.0 );

		}
	`)}function ym(){return Eo("PMREMEquirectangularToCubemap",{envMap:{value:null}},`

		varying vec3 vWorldDirection;

		uniform sampler2D envMap;

		#include <common>

		void main() {

			// Average four subpixel samples to preserve small, bright features.
			vec3 direction = normalize( vWorldDirection );
			vec3 dx = dFdx( direction ) * 0.25;
			vec3 dy = dFdy( direction ) * 0.25;

			vec3 color = textureLod( envMap, equirectUv( normalize( direction - dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction - dx + dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx + dy ) ), 0.0 ).rgb;
			gl_FragColor = vec4( color * 0.25, 1.0 );

		}
	`)}function Mm(){return Eo("PMREMCubemapToCubemap",{envMap:{value:null},flipEnvMap:{value:-1}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float flipEnvMap;

		void main() {

			gl_FragColor = vec4( textureCube( envMap, vec3( flipEnvMap * vWorldDirection.x, vWorldDirection.yz ) ).rgb, 1.0 );

		}
	`)}function U1(s){let e=new WeakMap,t=new WeakMap,n=null;function i(d,f=!1){return d==null?null:f?a(d):r(d)}function r(d){if(d&&d.isTexture){let f=d.mapping;if(f===Kc||f===jc)if(e.has(d)){let p=e.get(d).texture;return o(p,d.mapping)}else{let p=d.image;if(p&&p.height>0){let v=new wo(p.height);return v.fromEquirectangularTexture(s,d),e.set(d,v),d.addEventListener("dispose",l),o(v.texture,d.mapping)}else return null}}return d}function a(d){if(d&&d.isTexture&&d.isPMREMTexture!==!0){let f=d.mapping,p=f===Kc||f===jc,v=f===rr||f===ea;if(p||v){let g=t.get(d),m=g!==void 0?g.texture.pmremVersion:0;if(d.isRenderTargetTexture&&d.pmremVersion!==m)return n===null&&(n=new Ps(s)),g=p?n.fromEquirectangular(d,g):n.fromCubemap(d,g),g.texture.pmremVersion=d.pmremVersion,t.set(d,g),g.texture;if(g!==void 0)return g.texture;{let _=d.image;return p&&_&&_.height>0||v&&_&&c(_)?(n===null&&(n=new Ps(s)),g=p?n.fromEquirectangular(d):n.fromCubemap(d),g.texture.pmremVersion=d.pmremVersion,t.set(d,g),d.addEventListener("dispose",u),g.texture):null}}}return d}function o(d,f){return f===Kc?d.mapping=rr:f===jc&&(d.mapping=ea),d}function c(d){let f=0,p=6;for(let v=0;v<p;v++)d[v]!==void 0&&f++;return f===p}function l(d){let f=d.target;f.removeEventListener("dispose",l);let p=e.get(f);p!==void 0&&(e.delete(f),p.dispose())}function u(d){let f=d.target;f.removeEventListener("dispose",u);let p=t.get(f);p!==void 0&&(t.delete(f),p.dispose())}function h(){e=new WeakMap,t=new WeakMap,n!==null&&(n.dispose(),n=null)}return{get:i,dispose:h}}function O1(s){let e={};function t(n){if(e[n]!==void 0)return e[n];let i=s.getExtension(n);return e[n]=i,i}return{has:function(n){return t(n)!==null},init:function(){t("EXT_color_buffer_float"),t("WEBGL_clip_cull_distance"),t("OES_texture_float_linear"),t("EXT_color_buffer_half_float"),t("WEBGL_multisampled_render_to_texture"),t("WEBGL_render_shared_exponent")},get:function(n){let i=t(n);return i===null&&Xs("WebGLRenderer: "+n+" extension not supported."),i}}}function B1(s,e,t,n){let i={},r=new WeakMap,a=new FinalizationRegistry(p=>delete i[p]);function o(p){c(p.target)}function c(p){p.index!==null&&e.remove(p.index);for(let g in p.attributes)e.remove(p.attributes[g]);p.removeEventListener("dispose",o),delete i[p.id],a.unregister(p);let v=r.get(p);v&&(e.remove(v),r.delete(p)),n.releaseStatesOfGeometry(p),p.isInstancedBufferGeometry===!0&&delete p._maxInstanceCount,t.memory.geometries--}function l(p,v){return i[v.id]!==void 0||(v.addEventListener("dispose",o),i[v.id]=new WeakRef(v),a.register(v,v.id,v),t.memory.geometries++),v}function u(p){let v=p.attributes;for(let g in v)e.update(v[g],s.ARRAY_BUFFER)}function h(p){let v=p.index,g=p.attributes.position,m=0;if(g===void 0)return;let _=v!==null?v.array.length:g.array.length/3-1,w=g.count>=65535?Zs:$s,M=new w(Math.ceil(_/3)*6,1),C=M.array;if(v!==null){let x=v.array;m=v.version;for(let y=0,E=0;y<_;y+=3){let b=x[y+0],A=x[y+1],D=x[y+2];C[E++]=b,C[E++]=A,C[E++]=A,C[E++]=D,C[E++]=D,C[E++]=b}}else{m=g.version;for(let x=0,y=0;x<_;x+=3){let E=x+0,b=x+1,A=x+2;C[y++]=E,C[y++]=b,C[y++]=b,C[y++]=A,C[y++]=A,C[y++]=E}}M.version=m;let S=r.get(p);S&&e.remove(S),r.set(p,M)}function d(p){let v=r.get(p);if(v){let g=p.index;g!==null&&v.version<g.version&&h(p)}else h(p);return r.get(p)}function f(){for(let p in i){let v=i[p].deref();v!==void 0&&c(v)}}return{get:l,update:u,getWireframeAttribute:d,dispose:f}}function z1(s,e,t){let n;function i(h){n=h}let r,a;function o(h){r=h.type,a=h.bytesPerElement}function c(h,d){s.drawElements(n,d,r,h*a),t.update(d,n,1)}function l(h,d,f){f!==0&&(s.drawElementsInstanced(n,d,r,h*a,f),t.update(d,n,f))}function u(h,d,f){if(f===0)return;e.get("WEBGL_multi_draw").multiDrawElementsWEBGL(n,d,0,r,h,0,f);let v=0;for(let g=0;g<f;g++)v+=d[g];t.update(v,n,1)}this.setMode=i,this.setIndex=o,this.render=c,this.renderInstances=l,this.renderMultiDraw=u}function G1(s){let e={geometries:0,textures:0},t={frame:0,calls:0,triangles:0,points:0,lines:0};function n(r,a,o){switch(t.calls++,a){case s.TRIANGLES:t.triangles+=o*(r/3);break;case s.LINES:t.lines+=o*(r/2);break;case s.LINE_STRIP:t.lines+=o*(r-1);break;case s.LINE_LOOP:t.lines+=o*r;break;case s.POINTS:t.points+=o*r;break;default:nt("WebGLInfo: Unknown draw mode:",a);break}}function i(){t.calls=0,t.triangles=0,t.points=0,t.lines=0}return{memory:e,render:t,programs:null,autoReset:!0,reset:i,update:n}}function H1(s,e,t){let n=new WeakMap,i=new tt;function r(a,o,c){let l=a.morphTargetInfluences,u=o.morphAttributes.position||o.morphAttributes.normal||o.morphAttributes.color,h=u!==void 0?u.length:0,d=n.get(o);if(d===void 0||d.count!==h){let E=function(){x.dispose(),n.delete(o),o.removeEventListener("dispose",E)};d!==void 0&&d.texture.dispose();let f=o.morphAttributes.position!==void 0,p=o.morphAttributes.normal!==void 0,v=o.morphAttributes.color!==void 0,g=o.morphAttributes.position||[],m=o.morphAttributes.normal||[],_=o.morphAttributes.color||[],w=0;f===!0&&(w=1),p===!0&&(w=2),v===!0&&(w=3);let M=o.attributes.position.count*w,C=1;M>e.maxTextureSize&&(C=Math.ceil(M/e.maxTextureSize),M=e.maxTextureSize);let S=new Float32Array(M*C*4*h),x=new Ba(S,M,C,h);x.type=jn,x.needsUpdate=!0;let y=w*4;for(let b=0;b<h;b++){let A=g[b],D=m[b],B=_[b],I=M*C*4*b;for(let z=0;z<A.count;z++){let V=z*y;f===!0&&(i.fromBufferAttribute(A,z),S[I+V+0]=i.x,S[I+V+1]=i.y,S[I+V+2]=i.z,S[I+V+3]=0),p===!0&&(i.fromBufferAttribute(D,z),S[I+V+4]=i.x,S[I+V+5]=i.y,S[I+V+6]=i.z,S[I+V+7]=0),v===!0&&(i.fromBufferAttribute(B,z),S[I+V+8]=i.x,S[I+V+9]=i.y,S[I+V+10]=i.z,S[I+V+11]=B.itemSize===4?i.w:1)}}d={count:h,texture:x,size:new _e(M,C)},n.set(o,d),o.addEventListener("dispose",E)}if(a.isInstancedMesh===!0&&a.morphTexture!==null)c.getUniforms().setValue(s,"morphTexture",a.morphTexture,t);else{let f=0;for(let v=0;v<l.length;v++)f+=l[v];let p=o.morphTargetsRelative?1:1-f;c.getUniforms().setValue(s,"morphTargetBaseInfluence",p),c.getUniforms().setValue(s,"morphTargetInfluences",l)}c.getUniforms().setValue(s,"morphTargetsTexture",d.texture,t),c.getUniforms().setValue(s,"morphTargetsTextureSize",d.size)}return{update:r}}function V1(s,e,t,n,i){let r=new WeakMap;function a(l){let u=i.render.frame,h=l.geometry,d=e.get(l,h);if(r.get(d)!==u&&(e.update(d),r.set(d,u)),l.isInstancedMesh&&(l.hasEventListener("dispose",c)===!1&&l.addEventListener("dispose",c),r.get(l)!==u&&(t.update(l.instanceMatrix,s.ARRAY_BUFFER),l.instanceColor!==null&&t.update(l.instanceColor,s.ARRAY_BUFFER),r.set(l,u))),l.isSkinnedMesh){let f=l.skeleton;r.get(f)!==u&&(f.update(),r.set(f,u))}return d}function o(){r=new WeakMap}function c(l){let u=l.target;u.removeEventListener("dispose",c),n.releaseStatesOfObject(u),t.remove(u.instanceMatrix),u.instanceColor!==null&&t.remove(u.instanceColor)}return{update:a,dispose:o}}var W1={[Sh]:"LINEAR_TONE_MAPPING",[wh]:"REINHARD_TONE_MAPPING",[Eh]:"CINEON_TONE_MAPPING",[Th]:"ACES_FILMIC_TONE_MAPPING",[Rh]:"AGX_TONE_MAPPING",[Ch]:"NEUTRAL_TONE_MAPPING",[Ah]:"CUSTOM_TONE_MAPPING"};function q1(s,e,t,n,i,r){let a=new qt(e,t,{type:s,depthBuffer:i,stencilBuffer:r,samples:n?4:0,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,resolveDepthBuffer:!1,resolveStencilBuffer:!1}),o=null,c=null,l=null,u=new Ft;u.setAttribute("position",new gt([-1,3,0,-1,-1,0,3,-1,0],3)),u.setAttribute("uv",new gt([0,2,0,0,2,0],2));let h=new kc({uniforms:{tDiffuse:{value:null}},vertexShader:`
			precision highp float;

			uniform mat4 modelViewMatrix;
			uniform mat4 projectionMatrix;

			attribute vec3 position;
			attribute vec2 uv;

			varying vec2 vUv;

			void main() {
				vUv = uv;
				gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
			}`,fragmentShader:`
			precision highp float;

			uniform sampler2D tDiffuse;

			varying vec2 vUv;

			#include <tonemapping_pars_fragment>
			#include <colorspace_pars_fragment>

			void main() {
				gl_FragColor = texture2D( tDiffuse, vUv );

				#ifdef LINEAR_TONE_MAPPING
					gl_FragColor.rgb = LinearToneMapping( gl_FragColor.rgb );
				#elif defined( REINHARD_TONE_MAPPING )
					gl_FragColor.rgb = ReinhardToneMapping( gl_FragColor.rgb );
				#elif defined( CINEON_TONE_MAPPING )
					gl_FragColor.rgb = CineonToneMapping( gl_FragColor.rgb );
				#elif defined( ACES_FILMIC_TONE_MAPPING )
					gl_FragColor.rgb = ACESFilmicToneMapping( gl_FragColor.rgb );
				#elif defined( AGX_TONE_MAPPING )
					gl_FragColor.rgb = AgXToneMapping( gl_FragColor.rgb );
				#elif defined( NEUTRAL_TONE_MAPPING )
					gl_FragColor.rgb = NeutralToneMapping( gl_FragColor.rgb );
				#elif defined( CUSTOM_TONE_MAPPING )
					gl_FragColor.rgb = CustomToneMapping( gl_FragColor.rgb );
				#endif

				#ifdef SRGB_TRANSFER
					gl_FragColor = sRGBTransferOETF( gl_FragColor );
				#endif
			}`,depthTest:!1,depthWrite:!1}),d=new bt(u,h),f=new ni(-1,1,1,-1,0,1),p=null,v=null,g=!1,m,_=null,w=[],M=!1;this.setSize=function(C,S){a.setSize(C,S),o!==null&&o.setSize(C,S),c!==null&&c.setSize(C,S);for(let x=0;x<w.length;x++){let y=w[x];y.setSize&&y.setSize(C,S)}},this.setEffects=function(C){w=C,M=w.length>0&&w[0].isRenderPass===!0;let S=a.width,x=a.height;w.length>0&&o===null&&(o=new qt(S,x,{type:Ln,depthBuffer:!1,stencilBuffer:!1}),c=new qt(S,x,{type:Ln,depthBuffer:!1,stencilBuffer:!1}));let y=i===!0&&w.some(E=>E.needsDepthTexture===!0);y!==(a.depthTexture!==null)&&(y===!0&&l===null&&(l=new xi(S,x),r===!0&&(l.format=yi,l.type=ss)),a.dispose(),a.depthTexture=y?l:null,a.resolveDepthBuffer=y,a.storeMultisampledDepthBuffer=y);for(let E=0;E<w.length;E++){let b=w[E];b.setSize&&b.setSize(S,x),y&&b.needsDepthTexture===!0&&b.setDepthTexture&&b.setDepthTexture(l)}},this.begin=function(C,S){if(g||C.toneMapping===ii&&w.length===0)return!1;if(_=S,S!==null){let x=S.width,y=S.height;(a.width!==x||a.height!==y)&&this.setSize(x,y)}return M===!1&&C.setRenderTarget(a),m=C.toneMapping,C.toneMapping=ii,!0},this.hasRenderPass=function(){return M},this.end=function(C,S){C.toneMapping=m,g=!0;let x=a,y=o;for(let E=0;E<w.length;E++){let b=w[E];b.enabled!==!1&&(b.render(C,y,x,S),b.needsSwap!==!1&&(x=y,y=y===o?c:o))}if(p!==C.outputColorSpace||v!==C.toneMapping){p=C.outputColorSpace,v=C.toneMapping,h.defines={},ht.getTransfer(p)===Tt&&(h.defines.SRGB_TRANSFER="");let E=W1[v];E&&(h.defines[E]=""),h.needsUpdate=!0}h.uniforms.tDiffuse.value=x.texture,C.setRenderTarget(_),C.render(d,f),_=null,g=!1},this.isCompositing=function(){return g},this.dispose=function(){a.dispose(),o!==null&&o.dispose(),c!==null&&c.dispose(),u.dispose(),h.dispose()}}var Wm=new hn,qm=new xi(1,1),Xm=new Xa(1),Km=new Ba,jm=new Js,Ym=new qa,Sm=[],wm=[],Em=new Float32Array(16),Tm=new Float32Array(9),Am=new Float32Array(4);function aa(s,e,t){let n=s[0];if(n<=0||n>0)return s;let i=e*t,r=Sm[i];if(r===void 0&&(r=new Float32Array(i),Sm[i]=r),e!==0){n.toArray(r,0);for(let a=1,o=0;a!==e;++a)o+=t,s[a].toArray(r,o)}return r}function nn(s,e){if(s.length!==e.length)return!1;for(let t=0,n=s.length;t<n;t++)if(s[t]!==e[t])return!1;return!0}function sn(s,e){for(let t=0,n=e.length;t<n;t++)s[t]=e[t]}function Vl(s,e){let t=wm[e];t===void 0&&(t=new Int32Array(e),wm[e]=t);for(let n=0;n!==e;++n)t[n]=s.allocateTextureUnit();return t}function X1(s,e){let t=this.cache;t[0]!==e&&(s.uniform1f(this.addr,e),t[0]=e)}function K1(s,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(s.uniform2f(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(nn(t,e))return;s.uniform2fv(this.addr,e),sn(t,e)}}function j1(s,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(s.uniform3f(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else if(e.r!==void 0)(t[0]!==e.r||t[1]!==e.g||t[2]!==e.b)&&(s.uniform3f(this.addr,e.r,e.g,e.b),t[0]=e.r,t[1]=e.g,t[2]=e.b);else{if(nn(t,e))return;s.uniform3fv(this.addr,e),sn(t,e)}}function Y1(s,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(s.uniform4f(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(nn(t,e))return;s.uniform4fv(this.addr,e),sn(t,e)}}function J1(s,e){let t=this.cache,n=e.elements;if(n===void 0){if(nn(t,e))return;s.uniformMatrix2fv(this.addr,!1,e),sn(t,e)}else{if(nn(t,n))return;Am.set(n),s.uniformMatrix2fv(this.addr,!1,Am),sn(t,n)}}function $1(s,e){let t=this.cache,n=e.elements;if(n===void 0){if(nn(t,e))return;s.uniformMatrix3fv(this.addr,!1,e),sn(t,e)}else{if(nn(t,n))return;Tm.set(n),s.uniformMatrix3fv(this.addr,!1,Tm),sn(t,n)}}function Z1(s,e){let t=this.cache,n=e.elements;if(n===void 0){if(nn(t,e))return;s.uniformMatrix4fv(this.addr,!1,e),sn(t,e)}else{if(nn(t,n))return;Em.set(n),s.uniformMatrix4fv(this.addr,!1,Em),sn(t,n)}}function Q1(s,e){let t=this.cache;t[0]!==e&&(s.uniform1i(this.addr,e),t[0]=e)}function e_(s,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(s.uniform2i(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(nn(t,e))return;s.uniform2iv(this.addr,e),sn(t,e)}}function t_(s,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(s.uniform3i(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(nn(t,e))return;s.uniform3iv(this.addr,e),sn(t,e)}}function n_(s,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(s.uniform4i(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(nn(t,e))return;s.uniform4iv(this.addr,e),sn(t,e)}}function i_(s,e){let t=this.cache;t[0]!==e&&(s.uniform1ui(this.addr,e),t[0]=e)}function s_(s,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(s.uniform2ui(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(nn(t,e))return;s.uniform2uiv(this.addr,e),sn(t,e)}}function r_(s,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(s.uniform3ui(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(nn(t,e))return;s.uniform3uiv(this.addr,e),sn(t,e)}}function a_(s,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(s.uniform4ui(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(nn(t,e))return;s.uniform4uiv(this.addr,e),sn(t,e)}}function Wl(s){return s.version===0&&(s.compareFunction=Vh,s.needsUpdate=!0),s}function o_(s,e,t){let n=this.cache,i=t.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i);let r;this.type===s.SAMPLER_2D_SHADOW?r=Wl(qm):r=Wm,t.setTexture2D(e||r,i)}function c_(s,e,t){let n=this.cache,i=t.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i),t.setTexture3D(e||jm,i)}function l_(s,e,t){let n=this.cache,i=t.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i);let r;this.type===s.SAMPLER_CUBE_SHADOW?r=Wl(Xm):r=Ym,t.setTextureCube(e||r,i)}function u_(s,e,t){let n=this.cache,i=t.allocateTextureUnit();n[0]!==i&&(s.uniform1i(this.addr,i),n[0]=i),t.setTexture2DArray(e||Km,i)}function h_(s){switch(s){case 5126:return X1;case 35664:return K1;case 35665:return j1;case 35666:return Y1;case 35674:return J1;case 35675:return $1;case 35676:return Z1;case 5124:case 35670:return Q1;case 35667:case 35671:return e_;case 35668:case 35672:return t_;case 35669:case 35673:return n_;case 5125:return i_;case 36294:return s_;case 36295:return r_;case 36296:return a_;case 35678:case 36198:case 36298:case 36306:case 35682:return o_;case 35679:case 36299:case 36307:return c_;case 35680:case 36300:case 36308:case 36293:return l_;case 36289:case 36303:case 36311:case 36292:return u_}}function d_(s,e){s.uniform1fv(this.addr,e)}function f_(s,e){let t=aa(e,this.size,2);s.uniform2fv(this.addr,t)}function p_(s,e){let t=aa(e,this.size,3);s.uniform3fv(this.addr,t)}function m_(s,e){let t=aa(e,this.size,4);s.uniform4fv(this.addr,t)}function g_(s,e){let t=aa(e,this.size,4);s.uniformMatrix2fv(this.addr,!1,t)}function b_(s,e){let t=aa(e,this.size,9);s.uniformMatrix3fv(this.addr,!1,t)}function x_(s,e){let t=aa(e,this.size,16);s.uniformMatrix4fv(this.addr,!1,t)}function v_(s,e){s.uniform1iv(this.addr,e)}function __(s,e){s.uniform2iv(this.addr,e)}function y_(s,e){s.uniform3iv(this.addr,e)}function M_(s,e){s.uniform4iv(this.addr,e)}function S_(s,e){s.uniform1uiv(this.addr,e)}function w_(s,e){s.uniform2uiv(this.addr,e)}function E_(s,e){s.uniform3uiv(this.addr,e)}function T_(s,e){s.uniform4uiv(this.addr,e)}function A_(s,e,t){let n=this.cache,i=e.length,r=Vl(t,i);nn(n,r)||(s.uniform1iv(this.addr,r),sn(n,r));let a;this.type===s.SAMPLER_2D_SHADOW?a=Wl(qm):a=Wm;for(let o=0;o!==i;++o)t.setTexture2D(e[o]||a,r[o])}function R_(s,e,t){let n=this.cache,i=e.length,r=Vl(t,i);nn(n,r)||(s.uniform1iv(this.addr,r),sn(n,r));for(let a=0;a!==i;++a)t.setTexture3D(e[a]||jm,r[a])}function C_(s,e,t){let n=this.cache,i=e.length,r=Vl(t,i);nn(n,r)||(s.uniform1iv(this.addr,r),sn(n,r));let a;this.type===s.SAMPLER_CUBE_SHADOW?a=Wl(Xm):a=Ym;for(let o=0;o!==i;++o)t.setTextureCube(e[o]||a,r[o])}function P_(s,e,t){let n=this.cache,i=e.length,r=Vl(t,i);nn(n,r)||(s.uniform1iv(this.addr,r),sn(n,r));for(let a=0;a!==i;++a)t.setTexture2DArray(e[a]||Km,r[a])}function L_(s){switch(s){case 5126:return d_;case 35664:return f_;case 35665:return p_;case 35666:return m_;case 35674:return g_;case 35675:return b_;case 35676:return x_;case 5124:case 35670:return v_;case 35667:case 35671:return __;case 35668:case 35672:return y_;case 35669:case 35673:return M_;case 5125:return S_;case 36294:return w_;case 36295:return E_;case 36296:return T_;case 35678:case 36198:case 36298:case 36306:case 35682:return A_;case 35679:case 36299:case 36307:return R_;case 35680:case 36300:case 36308:case 36293:return C_;case 36289:case 36303:case 36311:case 36292:return P_}}var id=class{constructor(e,t,n){this.id=e,this.addr=n,this.cache=[],this.type=t.type,this.setValue=h_(t.type)}},sd=class{constructor(e,t,n){this.id=e,this.addr=n,this.cache=[],this.type=t.type,this.size=t.size,this.setValue=L_(t.type)}},rd=class{constructor(e){this.id=e,this.seq=[],this.map={}}setValue(e,t,n){let i=this.seq;for(let r=0,a=i.length;r!==a;++r){let o=i[r];o.setValue(e,t[o.id],n)}}},td=/(\w+)(\])?(\[|\.)?/g;function Rm(s,e){s.seq.push(e),s.map[e.id]=e}function I_(s,e,t){let n=s.name,i=n.length;for(td.lastIndex=0;;){let r=td.exec(n),a=td.lastIndex,o=r[1],c=r[2]==="]",l=r[3];if(c&&(o=o|0),l===void 0||l==="["&&a+2===i){Rm(t,l===void 0?new id(o,s,e):new sd(o,s,e));break}else{let h=t.map[o];h===void 0&&(h=new rd(o),Rm(t,h)),t=h}}}var ra=class{constructor(e,t){this.seq=[],this.map={};let n=e.getProgramParameter(t,e.ACTIVE_UNIFORMS);for(let a=0;a<n;++a){let o=e.getActiveUniform(t,a),c=e.getUniformLocation(t,o.name);I_(o,c,this)}let i=[],r=[];for(let a of this.seq)a.type===e.SAMPLER_2D_SHADOW||a.type===e.SAMPLER_CUBE_SHADOW||a.type===e.SAMPLER_2D_ARRAY_SHADOW?i.push(a):r.push(a);i.length>0&&(this.seq=i.concat(r))}setValue(e,t,n,i){let r=this.map[t];r!==void 0&&r.setValue(e,n,i)}setOptional(e,t,n){let i=t[n];i!==void 0&&this.setValue(e,n,i)}static upload(e,t,n,i){for(let r=0,a=t.length;r!==a;++r){let o=t[r],c=n[o.id];c.needsUpdate!==!1&&o.setValue(e,c.value,i)}}static seqWithValue(e,t){let n=[];for(let i=0,r=e.length;i!==r;++i){let a=e[i];a.id in t&&n.push(a)}return n}};function Cm(s,e,t){let n=s.createShader(e);return s.shaderSource(n,t),s.compileShader(n),n}var D_=37297,F_=0;function N_(s,e){let t=s.split(`
`),n=[],i=Math.max(e-6,0),r=Math.min(e+6,t.length);for(let a=i;a<r;a++){let o=a+1;n.push(`${o===e?">":" "} ${o}: ${t[a]}`)}return n.join(`
`)}var Pm=new rt;function k_(s){ht._getMatrix(Pm,ht.workingColorSpace,s);let e=`mat3( ${Pm.elements.map(t=>t.toFixed(4))} )`;switch(ht.getTransfer(s)){case Ua:return[e,"LinearTransferOETF"];case Tt:return[e,"sRGBTransferOETF"];default:return Je("WebGLProgram: Unsupported color space: ",s),[e,"LinearTransferOETF"]}}function Lm(s,e,t){let n=s.getShaderParameter(e,s.COMPILE_STATUS),r=(s.getShaderInfoLog(e)||"").trim();if(n&&r==="")return"";let a=/ERROR: 0:(\d+)/.exec(r);if(a){let o=parseInt(a[1]);return t.toUpperCase()+`

`+r+`

`+N_(s.getShaderSource(e),o)}else return r}function U_(s,e){let t=k_(e);return[`vec4 ${s}( vec4 value ) {`,`	return ${t[1]}( vec4( ${t[0]} * value.rgb, value.a ) );`,"}"].join(`
`)}var O_={[Sh]:"Linear",[wh]:"Reinhard",[Eh]:"Cineon",[Th]:"ACESFilmic",[Rh]:"AgX",[Ch]:"Neutral",[Ah]:"Custom"};function B_(s,e){let t=O_[e];return t===void 0?(Je("WebGLProgram: Unsupported toneMapping:",e),"vec3 "+s+"( vec3 color ) { return LinearToneMapping( color ); }"):"vec3 "+s+"( vec3 color ) { return "+t+"ToneMapping( color ); }"}var Gl=new q;function z_(){ht.getLuminanceCoefficients(Gl);let s=Gl.x.toFixed(4),e=Gl.y.toFixed(4),t=Gl.z.toFixed(4);return["float luminance( const in vec3 rgb ) {",`	const vec3 weights = vec3( ${s}, ${e}, ${t} );`,"	return dot( weights, rgb );","}"].join(`
`)}function G_(s){return[s.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":"",s.extensionMultiDraw?"#extension GL_ANGLE_multi_draw : require":""].filter(So).join(`
`)}function H_(s){let e=[];for(let t in s){let n=s[t];n!==!1&&e.push("#define "+t+" "+n)}return e.join(`
`)}function V_(s,e){let t={},n=s.getProgramParameter(e,s.ACTIVE_ATTRIBUTES);for(let i=0;i<n;i++){let r=s.getActiveAttrib(e,i),a=r.name,o=1;r.type===s.FLOAT_MAT2&&(o=2),r.type===s.FLOAT_MAT3&&(o=3),r.type===s.FLOAT_MAT4&&(o=4),t[a]={type:r.type,location:s.getAttribLocation(e,a),locationSize:o}}return t}function So(s){return s!==""}function Im(s,e){let t=e.numSpotLightShadows+e.numSpotLightMaps-e.numSpotLightShadowsWithMaps;return s.replace(/NUM_SUN_LIGHTS/g,e.numSunLights).replace(/NUM_DIR_LIGHTS/g,e.numDirLights).replace(/NUM_SPOT_LIGHTS/g,e.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,e.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,t).replace(/NUM_RECT_AREA_LIGHTS/g,e.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,e.numPointLights).replace(/NUM_HEMI_LIGHTS/g,e.numHemiLights).replace(/NUM_SUN_LIGHT_SHADOWS/g,e.numSunLightShadows).replace(/NUM_DIR_LIGHT_SHADOWS/g,e.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,e.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,e.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,e.numPointLightShadows).replace(/NUM_LIGHT_PROBE_GRIDS/g,e.numLightProbeGrids)}function Dm(s,e){return s.replace(/NUM_CLIPPING_PLANES/g,e.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,e.numClippingPlanes-e.numClipIntersection)}var W_=/^[ \t]*#include +<([\w\d./]+)>/gm;function ad(s){return s.replace(W_,q_)}function q_(s,e){let t=ot[e];if(t===void 0)throw new Error("THREE.WebGLProgram: Can not resolve #include <"+e+">");return ad(t)}var X_=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function Fm(s){return s.replace(X_,K_)}function K_(s,e,t,n){let i="";for(let r=parseInt(e);r<parseInt(t);r++)i+=n.replace(/\[\s*i\s*\]/g,"[ "+r+" ]").replace(/UNROLLED_LOOP_INDEX/g,r);return i}function Nm(s){let e=`precision ${s.precision} float;
	precision ${s.precision} int;
	precision ${s.precision} sampler2D;
	precision ${s.precision} samplerCube;
	precision ${s.precision} sampler3D;
	precision ${s.precision} sampler2DArray;
	precision ${s.precision} sampler2DShadow;
	precision ${s.precision} samplerCubeShadow;
	precision ${s.precision} sampler2DArrayShadow;
	precision ${s.precision} isampler2D;
	precision ${s.precision} isampler3D;
	precision ${s.precision} isamplerCube;
	precision ${s.precision} isampler2DArray;
	precision ${s.precision} usampler2D;
	precision ${s.precision} usampler3D;
	precision ${s.precision} usamplerCube;
	precision ${s.precision} usampler2DArray;
	`;return s.precision==="highp"?e+=`
#define HIGH_PRECISION`:s.precision==="mediump"?e+=`
#define MEDIUM_PRECISION`:s.precision==="lowp"&&(e+=`
#define LOW_PRECISION`),e}var j_={[nr]:"SHADOWMAP_TYPE_PCF",[Zr]:"SHADOWMAP_TYPE_VSM"};function Y_(s){return j_[s.shadowMapType]||"SHADOWMAP_TYPE_BASIC"}var J_={[ea]:"ENVMAP_MODE_REFRACTION"};function $_(s){return s.envMap===!1?"ENVMAP_MODE_REFLECTION":J_[s.envMapMode]||"ENVMAP_MODE_REFLECTION"}var Z_={[Mh]:"ENVMAP_BLENDING_MULTIPLY",[Yp]:"ENVMAP_BLENDING_MIX",[Jp]:"ENVMAP_BLENDING_ADD"};function Q_(s){return s.envMap===!1?"ENVMAP_BLENDING_NONE":Z_[s.combine]||"ENVMAP_BLENDING_NONE"}function ey(s,e,t,n){let i=s.getContext(),r=t.defines,a=t.vertexShader,o=t.fragmentShader,c=Y_(t),l=t.envMapPMREM===!0?"ENVMAP_TYPE_PMREM":"ENVMAP_TYPE_CUBE",u=$_(t),h=Q_(t),d=G_(t),f=H_(r),p=i.createProgram(),v,g,m=t.glslVersion?"#version "+t.glslVersion+`
`:"";t.isRawShaderMaterial?(v=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f].filter(So).join(`
`),v.length>0&&(v+=`
`),g=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f].filter(So).join(`
`),g.length>0&&(g+=`
`)):(v=[Nm(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f,t.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",t.batching?"#define USE_BATCHING":"",t.batchingColor?"#define USE_BATCHING_COLOR":"",t.instancing?"#define USE_INSTANCING":"",t.instancingColor?"#define USE_INSTANCING_COLOR":"",t.instancingMorph?"#define USE_INSTANCING_MORPH":"",t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.map?"#define USE_MAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+u:"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.displacementMap?"#define USE_DISPLACEMENTMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.mapUv?"#define MAP_UV "+t.mapUv:"",t.alphaMapUv?"#define ALPHAMAP_UV "+t.alphaMapUv:"",t.lightMapUv?"#define LIGHTMAP_UV "+t.lightMapUv:"",t.aoMapUv?"#define AOMAP_UV "+t.aoMapUv:"",t.emissiveMapUv?"#define EMISSIVEMAP_UV "+t.emissiveMapUv:"",t.bumpMapUv?"#define BUMPMAP_UV "+t.bumpMapUv:"",t.normalMapUv?"#define NORMALMAP_UV "+t.normalMapUv:"",t.displacementMapUv?"#define DISPLACEMENTMAP_UV "+t.displacementMapUv:"",t.metalnessMapUv?"#define METALNESSMAP_UV "+t.metalnessMapUv:"",t.roughnessMapUv?"#define ROUGHNESSMAP_UV "+t.roughnessMapUv:"",t.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+t.anisotropyMapUv:"",t.clearcoatMapUv?"#define CLEARCOATMAP_UV "+t.clearcoatMapUv:"",t.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+t.clearcoatNormalMapUv:"",t.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+t.clearcoatRoughnessMapUv:"",t.diffuseRoughnessMapUv?"#define DIFFUSE_ROUGHNESSMAP_UV "+t.diffuseRoughnessMapUv:"",t.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+t.iridescenceMapUv:"",t.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+t.iridescenceThicknessMapUv:"",t.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+t.sheenColorMapUv:"",t.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+t.sheenRoughnessMapUv:"",t.specularMapUv?"#define SPECULARMAP_UV "+t.specularMapUv:"",t.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+t.specularColorMapUv:"",t.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+t.specularIntensityMapUv:"",t.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+t.transmissionMapUv:"",t.thicknessMapUv?"#define THICKNESSMAP_UV "+t.thicknessMapUv:"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexNormals?"#define HAS_NORMAL":"",t.vertexColors?"#define USE_COLOR":"",t.vertexAlphas?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.flatShading?"#define FLAT_SHADED":"",t.skinning?"#define USE_SKINNING":"",t.morphTargets?"#define USE_MORPHTARGETS":"",t.morphNormals&&t.flatShading===!1?"#define USE_MORPHNORMALS":"",t.morphColors?"#define USE_MORPHCOLORS":"",t.morphTargetsCount>0?"#define MORPHTARGETS_TEXTURE_STRIDE "+t.morphTextureStride:"",t.morphTargetsCount>0?"#define MORPHTARGETS_COUNT "+t.morphTargetsCount:"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+c:"",t.sizeAttenuation?"#define USE_SIZEATTENUATION":"",t.numLightProbes>0?"#define USE_LIGHT_PROBES":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","#ifdef USE_INSTANCING_MORPH","	uniform sampler2D morphTexture;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(So).join(`
`),g=[Nm(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f,t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.alphaToCoverage?"#define ALPHA_TO_COVERAGE":"",t.map?"#define USE_MAP":"",t.matcap?"#define USE_MATCAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+l:"",t.envMap?"#define "+u:"",t.envMap?"#define "+h:"",t.envMapPMREM?"#define ENVMAP_MAX_LOD "+t.envMapMaxLod+".0":"",t.envMapPMREM?"#define ENVMAP_SIZE "+t.envMapSize+".0":"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.packedNormalMap?"#define USE_PACKED_NORMALMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoat?"#define USE_CLEARCOAT":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughness?"#define USE_DIFFUSE_ROUGHNESS":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.dispersion?"#define USE_DISPERSION":"",t.retroreflection?"#define USE_RETROREFLECTION":"",t.iridescence?"#define USE_IRIDESCENCE":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaTest?"#define USE_ALPHATEST":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.sheen?"#define USE_SHEEN":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexColors||t.instancingColor?"#define USE_COLOR":"",t.vertexAlphas||t.batchingColor?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.gradientMap?"#define USE_GRADIENTMAP":"",t.flatShading?"#define FLAT_SHADED":"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+c:"",t.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",t.numLightProbes>0?"#define USE_LIGHT_PROBES":"",t.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",t.decodeVideoTextureEmissive?"#define DECODE_VIDEO_TEXTURE_EMISSIVE":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",t.toneMapping!==ii?"#define TONE_MAPPING":"",t.toneMapping!==ii?ot.tonemapping_pars_fragment:"",t.toneMapping!==ii?B_("toneMapping",t.toneMapping):"",t.dithering?"#define DITHERING":"",t.opaque?"#define OPAQUE":"",ot.colorspace_pars_fragment,U_("linearToOutputTexel",t.outputColorSpace),z_(),t.useDepthPacking?"#define DEPTH_PACKING "+t.depthPacking:"",`
`].filter(So).join(`
`)),a=ad(a),a=Im(a,t),a=Dm(a,t),o=ad(o),o=Im(o,t),o=Dm(o,t),a=Fm(a),o=Fm(o),t.isRawShaderMaterial!==!0&&(m=`#version 300 es
`,v=[d,"#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+v,g=["#define varying in",t.glslVersion===qh?"":"layout(location = 0) out highp vec4 pc_fragColor;",t.glslVersion===qh?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+g);let _=m+v+a,w=m+g+o,M=Cm(i,i.VERTEX_SHADER,_),C=Cm(i,i.FRAGMENT_SHADER,w);i.attachShader(p,M),i.attachShader(p,C),t.index0AttributeName!==void 0?i.bindAttribLocation(p,0,t.index0AttributeName):t.hasPositionAttribute===!0&&i.bindAttribLocation(p,0,"position"),i.linkProgram(p);function S(b){if(s.debug.checkShaderErrors){let A=i.getProgramInfoLog(p)||"",D=i.getShaderInfoLog(M)||"",B=i.getShaderInfoLog(C)||"",I=A.trim(),z=D.trim(),V=B.trim(),O=!0,Y=!0;if(i.getProgramParameter(p,i.LINK_STATUS)===!1)if(O=!1,typeof s.debug.onShaderError=="function")s.debug.onShaderError(i,p,M,C);else{let K=Lm(i,M,"vertex"),Z=Lm(i,C,"fragment");nt("WebGLProgram: Shader Error "+i.getError()+" - VALIDATE_STATUS "+i.getProgramParameter(p,i.VALIDATE_STATUS)+`

Material Name: `+b.name+`
Material Type: `+b.type+`

Program Info Log: `+I+`
`+K+`
`+Z)}else I!==""?Je("WebGLProgram: Program Info Log:",I):(z===""||V==="")&&(Y=!1);Y&&(b.diagnostics={runnable:O,programLog:I,vertexShader:{log:z,prefix:v},fragmentShader:{log:V,prefix:g}})}i.deleteShader(M),i.deleteShader(C),x=new ra(i,p),y=V_(i,p)}let x;this.getUniforms=function(){return x===void 0&&S(this),x};let y;this.getAttributes=function(){return y===void 0&&S(this),y};let E=t.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return E===!1&&(E=i.getProgramParameter(p,D_)),E},this.destroy=function(){n.releaseStatesOfProgram(this),i.deleteProgram(p),this.program=void 0},this.type=t.shaderType,this.name=t.shaderName,this.id=F_++,this.cacheKey=e,this.usedTimes=1,this.program=p,this.vertexShader=M,this.fragmentShader=C,this}var ty=0,od=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(e,t,n){let i=this._getShaderCacheForMaterial(e);return i.has(t)===!1&&(i.add(t),t.usedTimes++),i.has(n)===!1&&(i.add(n),n.usedTimes++),this}remove(e){let t=this.materialCache.get(e);for(let n of t)n.usedTimes--,n.usedTimes===0&&this.shaderCache.delete(n.code);return this.materialCache.delete(e),this}getVertexShaderStage(e){return this._getShaderStage(e.vertexShader)}getFragmentShaderStage(e){return this._getShaderStage(e.fragmentShader)}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(e){let t=this.materialCache,n=t.get(e);return n===void 0&&(n=new Set,t.set(e,n)),n}_getShaderStage(e){let t=this.shaderCache,n=t.get(e);return n===void 0&&(n=new cd(e),t.set(e,n)),n}},cd=class{constructor(e){this.id=ty++,this.code=e,this.usedTimes=0}};function ny(s){return s===Cs||s===xo||s===vo}function iy(s,e,t,n,i,r){let a=new Ur,o=new od,c=new Set,l=[],u=new Map,h=n.logarithmicDepthBuffer,d={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distance",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function f(x){return c.add(x),x===0?"uv":`uv${x}`}function p(x,y,E,b,A,D){let B=b.fog,I=A.geometry,z=x.isMeshStandardMaterial||x.isMeshLambertMaterial||x.isMeshPhongMaterial?b.environment:null,V=x.isMeshStandardMaterial||x.isMeshLambertMaterial&&!x.envMap||x.isMeshPhongMaterial&&!x.envMap,O=e.get(x.envMap||z,V),Y=d[x.type],K=n.precision;x.precision!==null&&(K=n.getMaxPrecision(x.precision),K!==x.precision&&Je("WebGLProgram.getParameters:",x.precision,"not supported, using",K,"instead."));let Z=I.morphAttributes.position||I.morphAttributes.normal||I.morphAttributes.color,Q=Z!==void 0?Z.length:0,fe=0;I.morphAttributes.position!==void 0&&(fe=1),I.morphAttributes.normal!==void 0&&(fe=2),I.morphAttributes.color!==void 0&&(fe=3);let Te,ne,me,Ee;if(Y){let Ne=Fi[Y];Te=Ne.vertexShader,ne=Ne.fragmentShader}else{Te=x.vertexShader,ne=x.fragmentShader;let Ne=o.getVertexShaderStage(x),Ct=o.getFragmentShaderStage(x);o.update(x,Ne,Ct),me=Ne.id,Ee=Ct.id}let ze=s.getRenderTarget(),ye=s.state.buffers.depth.getReversed(),Ie=A.isInstancedMesh===!0,yt=A.isBatchedMesh===!0,Ge=!!x.map,it=!!x.matcap,Re=!!O,ie=Re&&O.isPMREMTexture===!0,he=!!x.aoMap,ge=!!x.lightMap,Ce=!!x.bumpMap&&x.wireframe===!1,we=!!x.normalMap,Ze=!!x.displacementMap,Ue=!!x.emissiveMap,st=!!x.metalnessMap,P=!!x.roughnessMap,W=x.anisotropy>0,L=x.clearcoat>0,ue=x.diffuseRoughness>0,pe=x.dispersion>0,Me=x.retroreflectivity>0,oe=x.iridescence>0,He=x.sheen>0,xe=x.transmission>0,De=W&&!!x.anisotropyMap,U=L&&!!x.clearcoatMap,R=L&&!!x.clearcoatNormalMap,J=L&&!!x.clearcoatRoughnessMap,de=ue&&!!x.diffuseRoughnessMap,ce=oe&&!!x.iridescenceMap,Se=oe&&!!x.iridescenceThicknessMap,Ae=He&&!!x.sheenColorMap,re=He&&!!x.sheenRoughnessMap,N=!!x.specularMap,X=!!x.specularColorMap,k=!!x.specularIntensityMap,H=xe&&!!x.transmissionMap,G=xe&&!!x.thicknessMap,$=!!x.gradientMap,ae=!!x.alphaMap,le=x.alphaTest>0,Oe=!!x.alphaHash,ct=!!x.extensions,ve=ii;x.toneMapped&&(ze===null||ze.isXRRenderTarget===!0)&&(ve=s.toneMapping);let Ye=ie?O.isCompressedCubeTexture?O.image[0].mipmaps:O.mipmaps:null,ut={shaderID:Y,shaderType:x.type,shaderName:x.name,vertexShader:Te,fragmentShader:ne,defines:x.defines,customVertexShaderID:me,customFragmentShaderID:Ee,isRawShaderMaterial:x.isRawShaderMaterial===!0,glslVersion:x.glslVersion,precision:K,batching:yt,batchingColor:yt&&A._colorsTexture!==null,instancing:Ie,instancingColor:Ie&&A.instanceColor!==null,instancingMorph:Ie&&A.morphTexture!==null,outputColorSpace:ze===null?s.outputColorSpace:ze.isXRRenderTarget===!0?ze.texture.colorSpace:ht.workingColorSpace,alphaToCoverage:!!x.alphaToCoverage,map:Ge,matcap:it,envMap:Re,envMapMode:Re&&O.mapping,envMapPMREM:ie,envMapMaxLod:ie?Ye.length-1:null,envMapSize:ie?Ye[0].width:null,aoMap:he,lightMap:ge,bumpMap:Ce,normalMap:we,displacementMap:Ze,emissiveMap:Ue,normalMapObjectSpace:we&&x.normalMapType===tm,normalMapTangentSpace:we&&x.normalMapType===kl,packedNormalMap:we&&x.normalMapType===kl&&ny(x.normalMap.format),metalnessMap:st,roughnessMap:P,anisotropy:W,anisotropyMap:De,clearcoat:L,clearcoatMap:U,clearcoatNormalMap:R,clearcoatRoughnessMap:J,diffuseRoughness:ue,diffuseRoughnessMap:de,dispersion:pe,retroreflection:Me,iridescence:oe,iridescenceMap:ce,iridescenceThicknessMap:Se,sheen:He,sheenColorMap:Ae,sheenRoughnessMap:re,specularMap:N,specularColorMap:X,specularIntensityMap:k,transmission:xe,transmissionMap:H,thicknessMap:G,gradientMap:$,opaque:x.transparent===!1&&x.blending===Qr&&x.alphaToCoverage===!1,alphaMap:ae,alphaTest:le,alphaHash:Oe,combine:x.combine,mapUv:Ge&&f(x.map.channel),aoMapUv:he&&f(x.aoMap.channel),lightMapUv:ge&&f(x.lightMap.channel),bumpMapUv:Ce&&f(x.bumpMap.channel),normalMapUv:we&&f(x.normalMap.channel),displacementMapUv:Ze&&f(x.displacementMap.channel),emissiveMapUv:Ue&&f(x.emissiveMap.channel),metalnessMapUv:st&&f(x.metalnessMap.channel),roughnessMapUv:P&&f(x.roughnessMap.channel),anisotropyMapUv:De&&f(x.anisotropyMap.channel),clearcoatMapUv:U&&f(x.clearcoatMap.channel),clearcoatNormalMapUv:R&&f(x.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:J&&f(x.clearcoatRoughnessMap.channel),diffuseRoughnessMapUv:de&&f(x.diffuseRoughnessMap.channel),iridescenceMapUv:ce&&f(x.iridescenceMap.channel),iridescenceThicknessMapUv:Se&&f(x.iridescenceThicknessMap.channel),sheenColorMapUv:Ae&&f(x.sheenColorMap.channel),sheenRoughnessMapUv:re&&f(x.sheenRoughnessMap.channel),specularMapUv:N&&f(x.specularMap.channel),specularColorMapUv:X&&f(x.specularColorMap.channel),specularIntensityMapUv:k&&f(x.specularIntensityMap.channel),transmissionMapUv:H&&f(x.transmissionMap.channel),thicknessMapUv:G&&f(x.thicknessMap.channel),alphaMapUv:ae&&f(x.alphaMap.channel),vertexTangents:!!I.attributes.tangent&&(we||W),vertexNormals:!!I.attributes.normal,vertexColors:x.vertexColors,vertexAlphas:x.vertexColors===!0&&!!I.attributes.color&&I.attributes.color.itemSize===4,pointsUvs:A.isPoints===!0&&!!I.attributes.uv&&(Ge||ae),fog:!!B,useFog:x.fog===!0,fogExp2:!!B&&B.isFogExp2,flatShading:x.wireframe===!1&&(x.flatShading===!0||I.attributes.normal===void 0&&we===!1&&(x.isMeshLambertMaterial||x.isMeshPhongMaterial||x.isMeshStandardMaterial||x.isMeshPhysicalMaterial)),sizeAttenuation:x.sizeAttenuation===!0,logarithmicDepthBuffer:h,reversedDepthBuffer:ye,skinning:A.isSkinnedMesh===!0,hasPositionAttribute:I.attributes.position!==void 0,morphTargets:I.morphAttributes.position!==void 0,morphNormals:I.morphAttributes.normal!==void 0,morphColors:I.morphAttributes.color!==void 0,morphTargetsCount:Q,morphTextureStride:fe,numSunLights:y.sun.length,numDirLights:y.directional.length,numPointLights:y.point.length,numSpotLights:y.spot.length,numSpotLightMaps:y.spotLightMap.length,numRectAreaLights:y.rectArea.length,numHemiLights:y.hemi.length,numSunLightShadows:y.sunShadowMap.length,numDirLightShadows:y.directionalShadowMap.length,numPointLightShadows:y.pointShadowMap.length,numSpotLightShadows:y.spotShadowMap.length,numSpotLightShadowsWithMaps:y.numSpotLightShadowsWithMaps,numLightProbes:y.numLightProbes,numLightProbeGrids:D.filter(Ne=>Ne.texture!==null).length,numClippingPlanes:r.numPlanes,numClipIntersection:r.numIntersection,dithering:x.dithering,shadowMapEnabled:s.shadowMap.enabled&&E.length>0,shadowMapType:s.shadowMap.type,toneMapping:ve,decodeVideoTexture:Ge&&x.map.isVideoTexture===!0&&ht.getTransfer(x.map.colorSpace)===Tt,decodeVideoTextureEmissive:Ue&&x.emissiveMap.isVideoTexture===!0&&ht.getTransfer(x.emissiveMap.colorSpace)===Tt,premultipliedAlpha:x.premultipliedAlpha,doubleSided:x.side===en,flipSided:x.side===Qt,useDepthPacking:x.depthPacking>=0,depthPacking:x.depthPacking||0,index0AttributeName:x.index0AttributeName,extensionClipCullDistance:ct&&x.extensions.clipCullDistance===!0&&t.has("WEBGL_clip_cull_distance"),extensionMultiDraw:(ct&&x.extensions.multiDraw===!0||yt)&&t.has("WEBGL_multi_draw"),rendererExtensionParallelShaderCompile:t.has("KHR_parallel_shader_compile"),customProgramCacheKey:x.customProgramCacheKey()};return ut.vertexUv1s=c.has(1),ut.vertexUv2s=c.has(2),ut.vertexUv3s=c.has(3),c.clear(),ut}function v(x){let y=[];if(x.shaderID?y.push(x.shaderID):(y.push(x.customVertexShaderID),y.push(x.customFragmentShaderID)),x.defines!==void 0)for(let E in x.defines)y.push(E),y.push(x.defines[E]);return x.isRawShaderMaterial===!1&&(g(y,x),m(y,x),y.push(s.outputColorSpace)),y.push(x.customProgramCacheKey),y.join()}function g(x,y){x.push(y.precision),x.push(y.outputColorSpace),x.push(y.envMapMode),x.push(y.envMapPMREM),x.push(y.envMapMaxLod),x.push(y.envMapSize),x.push(y.mapUv),x.push(y.alphaMapUv),x.push(y.lightMapUv),x.push(y.aoMapUv),x.push(y.bumpMapUv),x.push(y.normalMapUv),x.push(y.displacementMapUv),x.push(y.emissiveMapUv),x.push(y.metalnessMapUv),x.push(y.roughnessMapUv),x.push(y.anisotropyMapUv),x.push(y.clearcoatMapUv),x.push(y.clearcoatNormalMapUv),x.push(y.clearcoatRoughnessMapUv),x.push(y.diffuseRoughnessMapUv),x.push(y.iridescenceMapUv),x.push(y.iridescenceThicknessMapUv),x.push(y.sheenColorMapUv),x.push(y.sheenRoughnessMapUv),x.push(y.specularMapUv),x.push(y.specularColorMapUv),x.push(y.specularIntensityMapUv),x.push(y.transmissionMapUv),x.push(y.thicknessMapUv),x.push(y.combine),x.push(y.fogExp2),x.push(y.sizeAttenuation),x.push(y.morphTargetsCount),x.push(y.numSunLights),x.push(y.numDirLights),x.push(y.numPointLights),x.push(y.numSpotLights),x.push(y.numSpotLightMaps),x.push(y.numHemiLights),x.push(y.numRectAreaLights),x.push(y.numSunLightShadows),x.push(y.numDirLightShadows),x.push(y.numPointLightShadows),x.push(y.numSpotLightShadows),x.push(y.numSpotLightShadowsWithMaps),x.push(y.numLightProbes),x.push(y.numLightProbeGrids),x.push(y.shadowMapType),x.push(y.toneMapping),x.push(y.numClippingPlanes),x.push(y.numClipIntersection),x.push(y.depthPacking)}function m(x,y){a.disableAll(),y.instancing&&a.enable(0),y.instancingColor&&a.enable(1),y.instancingMorph&&a.enable(2),y.matcap&&a.enable(3),y.envMap&&a.enable(4),y.normalMapObjectSpace&&a.enable(5),y.normalMapTangentSpace&&a.enable(6),y.clearcoat&&a.enable(7),y.iridescence&&a.enable(8),y.alphaTest&&a.enable(9),y.vertexColors&&a.enable(10),y.vertexAlphas&&a.enable(11),y.vertexUv1s&&a.enable(12),y.vertexUv2s&&a.enable(13),y.vertexUv3s&&a.enable(14),y.vertexTangents&&a.enable(15),y.anisotropy&&a.enable(16),y.alphaHash&&a.enable(17),y.batching&&a.enable(18),y.dispersion&&a.enable(19),y.retroreflection&&a.enable(24),y.diffuseRoughness&&a.enable(25),y.batchingColor&&a.enable(20),y.gradientMap&&a.enable(21),y.packedNormalMap&&a.enable(22),y.vertexNormals&&a.enable(23),x.push(a.mask),a.disableAll(),y.fog&&a.enable(0),y.useFog&&a.enable(1),y.flatShading&&a.enable(2),y.logarithmicDepthBuffer&&a.enable(3),y.reversedDepthBuffer&&a.enable(4),y.skinning&&a.enable(5),y.morphTargets&&a.enable(6),y.morphNormals&&a.enable(7),y.morphColors&&a.enable(8),y.premultipliedAlpha&&a.enable(9),y.shadowMapEnabled&&a.enable(10),y.doubleSided&&a.enable(11),y.flipSided&&a.enable(12),y.useDepthPacking&&a.enable(13),y.dithering&&a.enable(14),y.transmission&&a.enable(15),y.sheen&&a.enable(16),y.opaque&&a.enable(17),y.pointsUvs&&a.enable(18),y.decodeVideoTexture&&a.enable(19),y.decodeVideoTextureEmissive&&a.enable(20),y.alphaToCoverage&&a.enable(21),y.numLightProbeGrids>0&&a.enable(22),y.hasPositionAttribute&&a.enable(23),x.push(a.mask)}function _(x){let y=d[x.type],E;if(y){let b=Fi[y];E=gm.clone(b.uniforms)}else E=x.uniforms;return E}function w(x,y){let E=u.get(y);return E!==void 0?++E.usedTimes:(E=new ey(s,y,x,i),l.push(E),u.set(y,E)),E}function M(x){if(--x.usedTimes===0){let y=l.indexOf(x);l[y]=l[l.length-1],l.pop(),u.delete(x.cacheKey),x.destroy()}}function C(x){o.remove(x)}function S(){o.dispose()}return{getParameters:p,getProgramCacheKey:v,getUniforms:_,acquireProgram:w,releaseProgram:M,releaseShaderCache:C,programs:l,dispose:S}}function sy(){let s=new WeakMap;function e(a){return s.has(a)}function t(a){let o=s.get(a);return o===void 0&&(o={},s.set(a,o)),o}function n(a){s.delete(a)}function i(a,o,c){s.get(a)[o]=c}function r(){s=new WeakMap}return{has:e,get:t,remove:n,update:i,dispose:r}}function ry(s,e){return s.groupOrder!==e.groupOrder?s.groupOrder-e.groupOrder:s.renderOrder!==e.renderOrder?s.renderOrder-e.renderOrder:s.material.id!==e.material.id?s.material.id-e.material.id:s.materialVariant!==e.materialVariant?s.materialVariant-e.materialVariant:s.z!==e.z?s.z-e.z:s.id-e.id}function km(s,e){return s.groupOrder!==e.groupOrder?s.groupOrder-e.groupOrder:s.renderOrder!==e.renderOrder?s.renderOrder-e.renderOrder:s.z!==e.z?e.z-s.z:s.id-e.id}function Um(){let s=[],e=0,t=[],n=[],i=[];function r(){e=0,t.length=0,n.length=0,i.length=0}function a(d){let f=0;return d.isInstancedMesh&&(f+=2),d.isSkinnedMesh&&(f+=1),f}function o(d,f,p,v,g,m){let _=s[e];return _===void 0?(_={id:d.id,object:d,geometry:f,material:p,materialVariant:a(d),groupOrder:v,renderOrder:d.renderOrder,z:g,group:m},s[e]=_):(_.id=d.id,_.object=d,_.geometry=f,_.material=p,_.materialVariant=a(d),_.groupOrder=v,_.renderOrder=d.renderOrder,_.z=g,_.group=m),e++,_}function c(d,f,p,v,g,m,_){_.reversedDepth===!0&&(g=-g);let w=o(d,f,p,v,g,m);p.transmission>0?n.push(w):p.transparent===!0?i.push(w):t.push(w)}function l(d,f,p,v,g,m){let _=o(d,f,p,v,g,m);p.transmission>0?n.unshift(_):p.transparent===!0?i.unshift(_):t.unshift(_)}function u(d,f){t.length>1&&t.sort(d||ry),n.length>1&&n.sort(f||km),i.length>1&&i.sort(f||km)}function h(){for(let d=e,f=s.length;d<f;d++){let p=s[d];if(p.id===null)break;p.id=null,p.object=null,p.geometry=null,p.material=null,p.group=null}}return{opaque:t,transmissive:n,transparent:i,init:r,push:c,unshift:l,finish:h,sort:u}}function ay(){let s=new WeakMap;function e(n,i){let r=s.get(n),a;return r===void 0?(a=new Um,s.set(n,[a])):i>=r.length?(a=new Um,r.push(a)):a=r[i],a}function t(){s=new WeakMap}return{get:e,dispose:t}}function oy(){let s={};return{get:function(e){if(s[e.id]!==void 0)return s[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={direction:new q,color:new Ve};break;case"SpotLight":t={position:new q,direction:new q,color:new Ve,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":t={position:new q,color:new Ve,distance:0,decay:0};break;case"HemisphereLight":t={direction:new q,skyColor:new Ve,groundColor:new Ve};break;case"RectAreaLight":t={color:new Ve,position:new q,halfWidth:new q,halfHeight:new q};break}return s[e.id]=t,t}}}function cy(){let s={};return{get:function(e){if(s[e.id]!==void 0)return s[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new _e};break;case"SpotLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new _e};break;case"PointLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new _e,shadowCameraNear:1,shadowCameraFar:1e3};break}return s[e.id]=t,t}}}var ly=0;function uy(s,e){return(e.castShadow?2:0)-(s.castShadow?2:0)+(e.map?1:0)-(s.map?1:0)}function hy(s){let e=new oy,t=cy(),n={version:0,hash:{sunLength:-1,directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numSunShadows:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1,numLightProbes:-1},ambient:[0,0,0],probe:[],sun:[],sunShadow:[],sunShadowMap:[],sunShadowMatrix:[],sunShadowCascade:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0,numLightProbes:0};for(let l=0;l<9;l++)n.probe.push(new q);let i=new q,r=new $e,a=new $e;function o(l){let u=0,h=0,d=0;for(let D=0;D<9;D++)n.probe[D].set(0,0,0);let f=0,p=0,v=0,g=0,m=0,_=0,w=0,M=0,C=0,S=0,x=0,y=0,E=0,b=0;l.sort(uy);for(let D=0,B=l.length;D<B;D++){let I=l[D],z=I.color,V=I.intensity,O=I.distance,Y=null;if(I.shadow&&I.shadow.map&&(I.shadow.map.texture.format===Cs?Y=I.shadow.map.texture:Y=I.shadow.map.depthTexture||I.shadow.map.texture),I.isAmbientLight)u+=z.r*V,h+=z.g*V,d+=z.b*V;else if(I.isLightProbe){for(let K=0;K<9;K++)n.probe[K].addScaledVector(I.sh.coefficients[K],V);b++}else if(I.isSunLight){let K=e.get(I);if(K.color.copy(I.color).multiplyScalar(I.intensity),I.castShadow){let Z=I.shadow,Q=t.get(I);Q.shadowIntensity=Z.intensity,Q.shadowBias=Z.bias,Q.shadowNormalBias=Z.normalBias,Q.shadowRadius=Z.radius,Q.shadowMapSize.copy(Z.mapSize).multiply(Z.getFrameExtents()),n.sunShadow[p]=Q,n.sunShadowMap[p]=Y;let fe=Z.getViewportCount();for(let Te=0;Te<fe;Te++)n.sunShadowMatrix[v+Te]=Z.getMatrix(Te),n.sunShadowCascade[v+Te]=Z._cascadeData[Te];v+=fe,p++}n.sun[f]=K,f++}else if(I.isDirectionalLight){let K=e.get(I);if(K.color.copy(I.color).multiplyScalar(I.intensity),I.castShadow){let Z=I.shadow,Q=t.get(I);Q.shadowIntensity=Z.intensity,Q.shadowBias=Z.bias,Q.shadowNormalBias=Z.normalBias,Q.shadowRadius=Z.radius,Q.shadowMapSize=Z.mapSize,n.directionalShadow[g]=Q,n.directionalShadowMap[g]=Y,n.directionalShadowMatrix[g]=I.shadow.matrix,C++}n.directional[g]=K,g++}else if(I.isSpotLight){let K=e.get(I);K.position.setFromMatrixPosition(I.matrixWorld),K.color.copy(z).multiplyScalar(V),K.distance=O,K.coneCos=Math.cos(I.angle),K.penumbraCos=Math.cos(I.angle*(1-I.penumbra)),K.decay=I.decay,n.spot[_]=K;let Z=I.shadow;if(I.map&&(n.spotLightMap[y]=I.map,y++,Z.updateMatrices(I),I.castShadow&&E++),n.spotLightMatrix[_]=Z.matrix,I.castShadow){let Q=t.get(I);Q.shadowIntensity=Z.intensity,Q.shadowBias=Z.bias,Q.shadowNormalBias=Z.normalBias,Q.shadowRadius=Z.radius,Q.shadowMapSize=Z.mapSize,n.spotShadow[_]=Q,n.spotShadowMap[_]=Y,x++}_++}else if(I.isRectAreaLight){let K=e.get(I);K.color.copy(z).multiplyScalar(V),K.halfWidth.set(I.width*.5,0,0),K.halfHeight.set(0,I.height*.5,0),n.rectArea[w]=K,w++}else if(I.isPointLight){let K=e.get(I);if(K.color.copy(I.color).multiplyScalar(I.intensity),K.distance=I.distance,K.decay=I.decay,I.castShadow){let Z=I.shadow,Q=t.get(I);Q.shadowIntensity=Z.intensity,Q.shadowBias=Z.bias,Q.shadowNormalBias=Z.normalBias,Q.shadowRadius=Z.radius,Q.shadowMapSize=Z.mapSize,Q.shadowCameraNear=Z.camera.near,Q.shadowCameraFar=Z.camera.far,n.pointShadow[m]=Q,n.pointShadowMap[m]=Y,n.pointShadowMatrix[m]=I.shadow.matrix,S++}n.point[m]=K,m++}else if(I.isHemisphereLight){let K=e.get(I);K.skyColor.copy(I.color).multiplyScalar(V),K.groundColor.copy(I.groundColor).multiplyScalar(V),n.hemi[M]=K,M++}}w>0&&(s.has("OES_texture_float_linear")===!0?(n.rectAreaLTC1=ke.LTC_FLOAT_1,n.rectAreaLTC2=ke.LTC_FLOAT_2):(n.rectAreaLTC1=ke.LTC_HALF_1,n.rectAreaLTC2=ke.LTC_HALF_2)),n.ambient[0]=u,n.ambient[1]=h,n.ambient[2]=d;let A=n.hash;(A.sunLength!==f||A.directionalLength!==g||A.pointLength!==m||A.spotLength!==_||A.rectAreaLength!==w||A.hemiLength!==M||A.numSunShadows!==p||A.numDirectionalShadows!==C||A.numPointShadows!==S||A.numSpotShadows!==x||A.numSpotMaps!==y||A.numLightProbes!==b)&&(n.sun.length=f,n.directional.length=g,n.spot.length=_,n.rectArea.length=w,n.point.length=m,n.hemi.length=M,n.sunShadow.length=p,n.sunShadowMap.length=p,n.sunShadowMatrix.length=v,n.sunShadowCascade.length=v,n.directionalShadow.length=C,n.directionalShadowMap.length=C,n.directionalShadowMatrix.length=C,n.pointShadow.length=S,n.pointShadowMap.length=S,n.pointShadowMatrix.length=S,n.spotShadow.length=x,n.spotShadowMap.length=x,n.spotLightMatrix.length=x+y-E,n.spotLightMap.length=y,n.numSpotLightShadowsWithMaps=E,n.numLightProbes=b,A.sunLength=f,A.directionalLength=g,A.pointLength=m,A.spotLength=_,A.rectAreaLength=w,A.hemiLength=M,A.numSunShadows=p,A.numDirectionalShadows=C,A.numPointShadows=S,A.numSpotShadows=x,A.numSpotMaps=y,A.numLightProbes=b,n.version=ly++)}function c(l,u){let h=0,d=0,f=0,p=0,v=0,g=0,m=u.matrixWorldInverse;for(let _=0,w=l.length;_<w;_++){let M=l[_];if(M.isSunLight){let C=n.sun[h];C.direction.setFromMatrixPosition(M.matrixWorld),C.direction.transformDirection(m),h++}else if(M.isDirectionalLight){let C=n.directional[d];C.direction.setFromMatrixPosition(M.matrixWorld),i.setFromMatrixPosition(M.target.matrixWorld),C.direction.sub(i),C.direction.transformDirection(m),d++}else if(M.isSpotLight){let C=n.spot[p];C.position.setFromMatrixPosition(M.matrixWorld),C.position.applyMatrix4(m),C.direction.setFromMatrixPosition(M.matrixWorld),i.setFromMatrixPosition(M.target.matrixWorld),C.direction.sub(i),C.direction.transformDirection(m),p++}else if(M.isRectAreaLight){let C=n.rectArea[v];C.position.setFromMatrixPosition(M.matrixWorld),C.position.applyMatrix4(m),a.identity(),r.copy(M.matrixWorld),r.premultiply(m),a.extractRotation(r),C.halfWidth.set(M.width*.5,0,0),C.halfHeight.set(0,M.height*.5,0),C.halfWidth.applyMatrix4(a),C.halfHeight.applyMatrix4(a),v++}else if(M.isPointLight){let C=n.point[f];C.position.setFromMatrixPosition(M.matrixWorld),C.position.applyMatrix4(m),f++}else if(M.isHemisphereLight){let C=n.hemi[g];C.direction.setFromMatrixPosition(M.matrixWorld),C.direction.transformDirection(m),g++}}}return{setup:o,setupView:c,state:n}}function Om(s){let e=new hy(s),t=[],n=[],i=[];function r(h){u.camera=h,t.length=0,n.length=0,i.length=0}function a(h){h.isLightProbeGrid?i.push(h):t.push(h)}function o(h){n.push(h)}function c(){e.setup(t),i.sort((h,d)=>h.priority-d.priority||h.id-d.id)}function l(h){e.setupView(t,h)}let u={lightsArray:t,shadowsArray:n,lightProbeGridArray:i,camera:null,lights:e,transmissionRenderTarget:{},textureUnits:0};return{init:r,state:u,setupLights:c,setupLightsView:l,pushLight:a,pushShadow:o}}function dy(s){let e=new WeakMap;function t(i,r=0){let a=e.get(i),o;return a===void 0?(o=new Om(s),e.set(i,[o])):r>=a.length?(o=new Om(s),a.push(o)):o=a[r],o}function n(){e=new WeakMap}return{get:t,dispose:n}}var fy=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,py=`uniform sampler2D shadow_pass;
uniform vec2 resolution;
uniform float radius;
void main() {
	const float samples = float( VSM_SAMPLES );
	float mean = 0.0;
	float squared_mean = 0.0;
	float uvStride = samples <= 1.0 ? 0.0 : 2.0 / ( samples - 1.0 );
	float uvStart = samples <= 1.0 ? 0.0 : - 1.0;
	for ( float i = 0.0; i < samples; i ++ ) {
		float uvOffset = uvStart + i * uvStride;
		#ifdef HORIZONTAL_PASS
			vec2 distribution = texture2D( shadow_pass, ( gl_FragCoord.xy + vec2( uvOffset, 0.0 ) * radius ) / resolution ).rg;
			mean += distribution.x;
			squared_mean += distribution.y * distribution.y + distribution.x * distribution.x;
		#else
			float depth = texture2D( shadow_pass, ( gl_FragCoord.xy + vec2( 0.0, uvOffset ) * radius ) / resolution ).r;
			mean += depth;
			squared_mean += depth * depth;
		#endif
	}
	mean = mean / samples;
	squared_mean = squared_mean / samples;
	float std_dev = sqrt( max( 0.0, squared_mean - mean * mean ) );
	gl_FragColor = vec4( mean, std_dev, 0.0, 1.0 );
}`,my=[new q(1,0,0),new q(-1,0,0),new q(0,1,0),new q(0,-1,0),new q(0,0,1),new q(0,0,-1)],gy=[new q(0,-1,0),new q(0,-1,0),new q(0,0,1),new q(0,0,-1),new q(0,-1,0),new q(0,-1,0)],Bm=new $e,Mo=new q,nd=new q;function by(s,e,t){let n=new Pi,i=new _e,r=new _e,a=new tt,o=new Yr,c=new Uc,l={},u=t.maxTextureSize,h={[On]:Qt,[Qt]:On,[en]:en},d=new fn({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new _e},radius:{value:4}},vertexShader:fy,fragmentShader:py}),f=d.clone();f.defines.HORIZONTAL_PASS=1;let p=new Ft;p.setAttribute("position",new At(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let v=new bt(p,d),g=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=nr;let m=this.type;this.render=function(S,x,y){if(g.enabled===!1||g.autoUpdate===!1&&g.needsUpdate===!1||S.length===0)return;this.type===Pp&&(Je("WebGLShadowMap: PCFSoftShadowMap has been removed. Using PCFShadowMap instead."),this.type=nr);let E=s.getRenderTarget(),b=s.getActiveCubeFace(),A=s.getActiveMipmapLevel(),D=s.state;D.setBlending(ir),D.buffers.depth.getReversed()===!0?D.buffers.color.setClear(0,0,0,0):D.buffers.color.setClear(1,1,1,1),D.buffers.depth.setTest(!0),D.setScissorTest(!1);let B=m!==this.type;B&&x.traverse(function(I){I.material&&(Array.isArray(I.material)?I.material.forEach(z=>z.needsUpdate=!0):I.material.needsUpdate=!0)});for(let I=0,z=S.length;I<z;I++){let V=S[I],O=V.shadow;if(O===void 0){Je("WebGLShadowMap:",V,"has no shadow.");continue}if(O.autoUpdate===!1&&O.needsUpdate===!1)continue;i.copy(O.mapSize);let Y=O.getFrameExtents();i.multiply(Y),r.copy(O.mapSize),(i.x>u||i.y>u)&&(i.x>u&&(r.x=Math.floor(u/Y.x),i.x=r.x*Y.x,O.mapSize.x=r.x),i.y>u&&(r.y=Math.floor(u/Y.y),i.y=r.y*Y.y,O.mapSize.y=r.y));let K=s.state.buffers.depth.getReversed();if(O.camera._reversedDepth=K,O.map===null||B===!0){if(O.map!==null&&(O.map.depthTexture!==null&&(O.map.depthTexture.dispose(),O.map.depthTexture=null),O.map.dispose()),this.type===Zr){if(V.isPointLight){Je("WebGLShadowMap: VSM shadow maps are not supported for PointLights. Use PCF or BasicShadowMap instead.");continue}O.map=new qt(i.x,i.y,{format:Cs,type:Ln,minFilter:Ut,magFilter:Ut,generateMipmaps:!1}),O.map.texture.name=V.name+".shadowMap",O.map.depthTexture=new xi(i.x,i.y,jn),O.map.depthTexture.name=V.name+".shadowMapDepth",O.map.depthTexture.format=Yi,O.map.depthTexture.compareFunction=null,O.map.depthTexture.minFilter=It,O.map.depthTexture.magFilter=It}else V.isPointLight?(O.map=new wo(i.x),O.map.depthTexture=new Xa(i.x,_i)):(O.map=new qt(i.x,i.y),O.map.depthTexture=new xi(i.x,i.y,_i)),O.map.depthTexture.name=V.name+".shadowMap",O.map.depthTexture.format=Yi,this.type===nr?(O.map.depthTexture.compareFunction=K?Hh:Gh,O.map.depthTexture.minFilter=Ut,O.map.depthTexture.magFilter=Ut):(O.map.depthTexture.compareFunction=null,O.map.depthTexture.minFilter=It,O.map.depthTexture.magFilter=It);O.camera.updateProjectionMatrix()}O.map.isWebGLCubeRenderTarget!==!0&&(O.map.width!==i.x||O.map.height!==i.y)&&O.map.setSize(i.x,i.y);let Z=O.map.isWebGLCubeRenderTarget?6:O.getViewportCount();V.isPointLight!==!0&&O.updateMatrices(V,y);let Q=(O.camera.layers.mask&4294967294)!==0?O.camera.layers:y.layers;for(let fe=0;fe<Z;fe++){let Te=O.getCamera(fe);if(V.isPointLight){let ne=O.camera,me=O.matrix,Ee=V.distance||ne.far;Ee!==ne.far&&(ne.far=Ee,ne.updateProjectionMatrix()),Mo.setFromMatrixPosition(V.matrixWorld),ne.position.copy(Mo),nd.copy(ne.position),nd.add(my[fe]),ne.up.copy(gy[fe]),ne.lookAt(nd),ne.updateMatrixWorld(),me.makeTranslation(-Mo.x,-Mo.y,-Mo.z),Bm.multiplyMatrices(ne.projectionMatrix,ne.matrixWorldInverse),O._frustum.setFromProjectionMatrix(Bm,ne.coordinateSystem,ne.reversedDepth)}if(O.map.isWebGLCubeRenderTarget)s.setRenderTarget(O.map,fe),s.clear();else{fe===0&&(s.setRenderTarget(O.map),s.clear());let ne=O.getViewport(fe);a.set(r.x*ne.x,r.y*ne.y,r.x*ne.z,r.y*ne.w),D.viewport(a)}n=O.getFrustum(fe),M(x,y,Te,V,Q,this.type)}O.isPointLightShadow!==!0&&this.type===Zr&&_(O,y),O.needsUpdate=!1}m=this.type,g.needsUpdate=!1,s.setRenderTarget(E,b,A)};function _(S,x){let y=e.update(v);d.defines.VSM_SAMPLES!==S.blurSamples&&(d.defines.VSM_SAMPLES=S.blurSamples,f.defines.VSM_SAMPLES=S.blurSamples,d.needsUpdate=!0,f.needsUpdate=!0),S.mapPass===null?S.mapPass=new qt(i.x,i.y,{format:Cs,type:Ln}):(S.mapPass.width!==S.map.width||S.mapPass.height!==S.map.height)&&S.mapPass.setSize(S.map.width,S.map.height),d.uniforms.shadow_pass.value=S.map.depthTexture,d.uniforms.resolution.value.set(S.map.width,S.map.height),d.uniforms.radius.value=S.radius,s.setRenderTarget(S.mapPass),s.clear(),s.renderBufferDirect(x,null,y,d,v,null),f.uniforms.shadow_pass.value=S.mapPass.texture,f.uniforms.resolution.value.set(S.map.width,S.map.height),f.uniforms.radius.value=S.radius,s.setRenderTarget(S.map),s.clear(),s.renderBufferDirect(x,null,y,f,v,null)}function w(S,x,y,E){let b=null,A=y.isPointLight===!0?S.customDistanceMaterial:S.customDepthMaterial;if(A!==void 0)b=A;else if(b=y.isPointLight===!0?c:o,s.localClippingEnabled&&x.clipShadows===!0&&Array.isArray(x.clippingPlanes)&&x.clippingPlanes.length!==0||x.displacementMap&&x.displacementScale!==0||x.alphaMap&&x.alphaTest>0||x.map&&x.alphaTest>0||x.alphaToCoverage===!0){let D=b.uuid,B=x.uuid,I=l[D];I===void 0&&(I={},l[D]=I);let z=I[B];z===void 0&&(z=b.clone(),I[B]=z,x.addEventListener("dispose",C)),b=z}if(b.visible=x.visible,b.wireframe=x.wireframe,E===Zr?b.side=x.shadowSide!==null?x.shadowSide:x.side:b.side=x.shadowSide!==null?x.shadowSide:h[x.side],b.alphaMap=x.alphaMap,b.alphaTest=x.alphaToCoverage===!0?.5:x.alphaTest,b.map=x.map,b.clipShadows=x.clipShadows,b.clippingPlanes=x.clippingPlanes,b.clipIntersection=x.clipIntersection,b.displacementMap=x.displacementMap,b.displacementScale=x.displacementScale,b.displacementBias=x.displacementBias,b.wireframeLinewidth=x.wireframeLinewidth,b.linewidth=x.linewidth,y.isPointLight===!0&&b.isMeshDistanceMaterial===!0){let D=s.properties.get(b);D.light=y}return b}function M(S,x,y,E,b,A){if(S.visible===!1)return;if(S.layers.test(b)&&(S.isMesh||S.isLine||S.isPoints)&&(S.castShadow||S.receiveShadow&&A===Zr)&&(!S.frustumCulled||S.intersectsFrustum(n))){S.modelViewMatrix.multiplyMatrices(y.matrixWorldInverse,S.matrixWorld);let I=e.update(S),z=S.material;if(Array.isArray(z)){let V=I.groups;for(let O=0,Y=V.length;O<Y;O++){let K=V[O],Z=z[K.materialIndex];if(Z&&Z.visible){let Q=w(S,Z,E,A);S.onBeforeShadow(s,S,x,y,I,Q,K),s.renderBufferDirect(y,null,I,Q,S,K),S.onAfterShadow(s,S,x,y,I,Q,K)}}}else if(z.visible){let V=w(S,z,E,A);S.onBeforeShadow(s,S,x,y,I,V,null),s.renderBufferDirect(y,null,I,V,S,null),S.onAfterShadow(s,S,x,y,I,V,null)}}let B=S.children;for(let I=0,z=B.length;I<z;I++)M(B[I],x,y,E,b,A)}function C(S){S.target.removeEventListener("dispose",C);for(let y in l){let E=l[y],b=S.target.uuid;b in E&&(E[b].dispose(),delete E[b])}}}function xy(s,e){function t(){let k=!1,H=new tt,G=null,$=new tt(0,0,0,0);return{setMask:function(ae){G!==ae&&!k&&(s.colorMask(ae,ae,ae,ae),G=ae)},setLocked:function(ae){k=ae},setClear:function(ae,le,Oe,ct,ve){ve===!0&&(ae*=ct,le*=ct,Oe*=ct),H.set(ae,le,Oe,ct),$.equals(H)===!1&&(s.clearColor(ae,le,Oe,ct),$.copy(H))},reset:function(){k=!1,G=null,$.set(-1,0,0,0)}}}function n(){let k=!1,H=!1,G=null,$=null,ae=null;return{setReversed:function(le){if(H!==le){let Oe=e.get("EXT_clip_control");le?Oe.clipControlEXT(Oe.LOWER_LEFT_EXT,Oe.ZERO_TO_ONE_EXT):Oe.clipControlEXT(Oe.LOWER_LEFT_EXT,Oe.NEGATIVE_ONE_TO_ONE_EXT),H=le;let ct=ae;ae=null,this.setClear(ct)}},getReversed:function(){return H},setTest:function(le){le?ye(s.DEPTH_TEST):Ie(s.DEPTH_TEST)},setMask:function(le){G!==le&&!k&&(s.depthMask(le),G=le)},setFunc:function(le){if(H&&(le=um[le]),$!==le){switch(le){case xc:s.depthFunc(s.NEVER);break;case vc:s.depthFunc(s.ALWAYS);break;case _c:s.depthFunc(s.LESS);break;case Ir:s.depthFunc(s.LEQUAL);break;case yc:s.depthFunc(s.EQUAL);break;case Mc:s.depthFunc(s.GEQUAL);break;case Sc:s.depthFunc(s.GREATER);break;case wc:s.depthFunc(s.NOTEQUAL);break;default:s.depthFunc(s.LEQUAL)}$=le}},setLocked:function(le){k=le},setClear:function(le){ae!==le&&(ae=le,H&&(le=1-le),s.clearDepth(le))},reset:function(){k=!1,G=null,$=null,ae=null,H=!1}}}function i(){let k=!1,H=null,G=null,$=null,ae=null,le=null,Oe=null,ct=null,ve=null;return{setTest:function(Ye){k||(Ye?ye(s.STENCIL_TEST):Ie(s.STENCIL_TEST))},setMask:function(Ye){H!==Ye&&!k&&(s.stencilMask(Ye),H=Ye)},setFunc:function(Ye,ut,Ne){(G!==Ye||$!==ut||ae!==Ne)&&(s.stencilFunc(Ye,ut,Ne),G=Ye,$=ut,ae=Ne)},setOp:function(Ye,ut,Ne){(le!==Ye||Oe!==ut||ct!==Ne)&&(s.stencilOp(Ye,ut,Ne),le=Ye,Oe=ut,ct=Ne)},setLocked:function(Ye){k=Ye},setClear:function(Ye){ve!==Ye&&(s.clearStencil(Ye),ve=Ye)},reset:function(){k=!1,H=null,G=null,$=null,ae=null,le=null,Oe=null,ct=null,ve=null}}}let r=new t,a=new n,o=new i,c={},l=new WeakMap,u={},h={},d={},f=new WeakMap,p=[],v=null,g=!1,m=null,_=null,w=null,M=null,C=null,S=null,x=null,y=new Ve(0,0,0),E=0,b=!1,A=null,D=null,B=null,I=null,z=null,V=s.getParameter(s.MAX_COMBINED_TEXTURE_IMAGE_UNITS),O=!1,Y=0,K=s.getParameter(s.VERSION);K.indexOf("WebGL")!==-1?(Y=parseFloat(/^WebGL (\d)/.exec(K)[1]),O=Y>=1):K.indexOf("OpenGL ES")!==-1&&(Y=parseFloat(/^OpenGL ES (\d)/.exec(K)[1]),O=Y>=2);let Z=null,Q={},fe=s.getParameter(s.SCISSOR_BOX),Te=s.getParameter(s.VIEWPORT),ne=new tt().fromArray(fe),me=new tt().fromArray(Te);function Ee(k,H,G,$){let ae=new Uint8Array(4),le=s.createTexture();s.bindTexture(k,le),s.texParameteri(k,s.TEXTURE_MIN_FILTER,s.NEAREST),s.texParameteri(k,s.TEXTURE_MAG_FILTER,s.NEAREST);for(let Oe=0;Oe<G;Oe++)k===s.TEXTURE_3D||k===s.TEXTURE_2D_ARRAY?s.texImage3D(H,0,s.RGBA,1,1,$,0,s.RGBA,s.UNSIGNED_BYTE,ae):s.texImage2D(H+Oe,0,s.RGBA,1,1,0,s.RGBA,s.UNSIGNED_BYTE,ae);return le}let ze={};ze[s.TEXTURE_2D]=Ee(s.TEXTURE_2D,s.TEXTURE_2D,1),ze[s.TEXTURE_CUBE_MAP]=Ee(s.TEXTURE_CUBE_MAP,s.TEXTURE_CUBE_MAP_POSITIVE_X,6),ze[s.TEXTURE_2D_ARRAY]=Ee(s.TEXTURE_2D_ARRAY,s.TEXTURE_2D_ARRAY,1,1),ze[s.TEXTURE_3D]=Ee(s.TEXTURE_3D,s.TEXTURE_3D,1,1),r.setClear(0,0,0,1),a.setClear(1),o.setClear(0),ye(s.DEPTH_TEST),a.setFunc(Ir),Ce(!1),we(gh),ye(s.CULL_FACE),he(ir);function ye(k){u[k]!==!0&&(s.enable(k),u[k]=!0)}function Ie(k){u[k]!==!1&&(s.disable(k),u[k]=!1)}function yt(k,H){return d[k]!==H?(s.bindFramebuffer(k,H),d[k]=H,k===s.DRAW_FRAMEBUFFER&&(d[s.FRAMEBUFFER]=H),k===s.FRAMEBUFFER&&(d[s.DRAW_FRAMEBUFFER]=H),!0):!1}function Ge(k,H){let G=p,$=!1;if(k){G=f.get(H),G===void 0&&(G=[],f.set(H,G));let ae=k.textures;if(G.length!==ae.length||G[0]!==s.COLOR_ATTACHMENT0){for(let le=0,Oe=ae.length;le<Oe;le++)G[le]=s.COLOR_ATTACHMENT0+le;G.length=ae.length,$=!0}}else G[0]!==s.BACK&&(G[0]=s.BACK,$=!0);$&&s.drawBuffers(G)}function it(k){return v!==k?(s.useProgram(k),v=k,!0):!1}let Re={[sr]:s.FUNC_ADD,[Ip]:s.FUNC_SUBTRACT,[Dp]:s.FUNC_REVERSE_SUBTRACT};Re[Fp]=s.MIN,Re[Np]=s.MAX;let ie={[kp]:s.ZERO,[Up]:s.ONE,[Op]:s.SRC_COLOR,[_h]:s.SRC_ALPHA,[Wp]:s.SRC_ALPHA_SATURATE,[Hp]:s.DST_COLOR,[zp]:s.DST_ALPHA,[Bp]:s.ONE_MINUS_SRC_COLOR,[yh]:s.ONE_MINUS_SRC_ALPHA,[Vp]:s.ONE_MINUS_DST_COLOR,[Gp]:s.ONE_MINUS_DST_ALPHA,[qp]:s.CONSTANT_COLOR,[Xp]:s.ONE_MINUS_CONSTANT_COLOR,[Kp]:s.CONSTANT_ALPHA,[jp]:s.ONE_MINUS_CONSTANT_ALPHA};function he(k,H,G,$,ae,le,Oe,ct,ve,Ye){if(k===ir){g===!0&&(Ie(s.BLEND),g=!1);return}if(g===!1&&(ye(s.BLEND),g=!0),k!==Lp){if(k!==m||Ye!==b){if((_!==sr||C!==sr)&&(s.blendEquation(s.FUNC_ADD),_=sr,C=sr),Ye)switch(k){case Qr:s.blendFuncSeparate(s.ONE,s.ONE_MINUS_SRC_ALPHA,s.ONE,s.ONE_MINUS_SRC_ALPHA);break;case bh:s.blendFunc(s.ONE,s.ONE);break;case xh:s.blendFuncSeparate(s.ZERO,s.ONE_MINUS_SRC_COLOR,s.ZERO,s.ONE);break;case vh:s.blendFuncSeparate(s.DST_COLOR,s.ONE_MINUS_SRC_ALPHA,s.ZERO,s.ONE);break;default:nt("WebGLState: Invalid blending: ",k);break}else switch(k){case Qr:s.blendFuncSeparate(s.SRC_ALPHA,s.ONE_MINUS_SRC_ALPHA,s.ONE,s.ONE_MINUS_SRC_ALPHA);break;case bh:s.blendFuncSeparate(s.SRC_ALPHA,s.ONE,s.ONE,s.ONE);break;case xh:nt("WebGLState: SubtractiveBlending requires material.premultipliedAlpha = true");break;case vh:nt("WebGLState: MultiplyBlending requires material.premultipliedAlpha = true");break;default:nt("WebGLState: Invalid blending: ",k);break}w=null,M=null,S=null,x=null,y.set(0,0,0),E=0,m=k,b=Ye}return}ae=ae||H,le=le||G,Oe=Oe||$,(H!==_||ae!==C)&&(s.blendEquationSeparate(Re[H],Re[ae]),_=H,C=ae),(G!==w||$!==M||le!==S||Oe!==x)&&(s.blendFuncSeparate(ie[G],ie[$],ie[le],ie[Oe]),w=G,M=$,S=le,x=Oe),(ct.equals(y)===!1||ve!==E)&&(s.blendColor(ct.r,ct.g,ct.b,ve),y.copy(ct),E=ve),m=k,b=!1}function ge(k,H){k.side===en?Ie(s.CULL_FACE):ye(s.CULL_FACE);let G=k.side===Qt;H&&(G=!G),Ce(G),k.blending===Qr&&k.transparent===!1?he(ir):he(k.blending,k.blendEquation,k.blendSrc,k.blendDst,k.blendEquationAlpha,k.blendSrcAlpha,k.blendDstAlpha,k.blendColor,k.blendAlpha,k.premultipliedAlpha),a.setFunc(k.depthFunc),a.setTest(k.depthTest),a.setMask(k.depthWrite),r.setMask(k.colorWrite);let $=k.stencilWrite;o.setTest($),$&&(o.setMask(k.stencilWriteMask),o.setFunc(k.stencilFunc,k.stencilRef,k.stencilFuncMask),o.setOp(k.stencilFail,k.stencilZFail,k.stencilZPass)),Ue(k.polygonOffset,k.polygonOffsetFactor,k.polygonOffsetUnits),k.alphaToCoverage===!0?ye(s.SAMPLE_ALPHA_TO_COVERAGE):Ie(s.SAMPLE_ALPHA_TO_COVERAGE)}function Ce(k){A!==k&&(k?s.frontFace(s.CW):s.frontFace(s.CCW),A=k)}function we(k){k!==Rp?(ye(s.CULL_FACE),k!==D&&(k===gh?s.cullFace(s.BACK):k===Cp?s.cullFace(s.FRONT):s.cullFace(s.FRONT_AND_BACK))):Ie(s.CULL_FACE),D=k}function Ze(k){k!==B&&(O&&s.lineWidth(k),B=k)}function Ue(k,H,G){k?(ye(s.POLYGON_OFFSET_FILL),(I!==H||z!==G)&&(I=H,z=G,a.getReversed()&&(H=-H,G=-G),s.polygonOffset(H,G))):Ie(s.POLYGON_OFFSET_FILL)}function st(k){k?ye(s.SCISSOR_TEST):Ie(s.SCISSOR_TEST)}function P(k){k===void 0&&(k=s.TEXTURE0+V-1),Z!==k&&(s.activeTexture(k),Z=k)}function W(k,H,G){G===void 0&&(Z===null?G=s.TEXTURE0+V-1:G=Z);let $=Q[G];$===void 0&&($={type:void 0,texture:void 0},Q[G]=$),($.type!==k||$.texture!==H)&&(Z!==G&&(s.activeTexture(G),Z=G),s.bindTexture(k,H||ze[k]),$.type=k,$.texture=H)}function L(){let k=Q[Z];k!==void 0&&k.type!==void 0&&(s.bindTexture(k.type,null),k.type=void 0,k.texture=void 0)}function ue(){try{s.compressedTexImage2D(...arguments)}catch(k){nt("WebGLState:",k)}}function pe(){try{s.compressedTexImage3D(...arguments)}catch(k){nt("WebGLState:",k)}}function Me(){try{s.texSubImage2D(...arguments)}catch(k){nt("WebGLState:",k)}}function oe(){try{s.texSubImage3D(...arguments)}catch(k){nt("WebGLState:",k)}}function He(){try{s.compressedTexSubImage2D(...arguments)}catch(k){nt("WebGLState:",k)}}function xe(){try{s.compressedTexSubImage3D(...arguments)}catch(k){nt("WebGLState:",k)}}function De(){try{s.texStorage2D(...arguments)}catch(k){nt("WebGLState:",k)}}function U(){try{s.texStorage3D(...arguments)}catch(k){nt("WebGLState:",k)}}function R(){try{s.texImage2D(...arguments)}catch(k){nt("WebGLState:",k)}}function J(){try{s.texImage3D(...arguments)}catch(k){nt("WebGLState:",k)}}function de(k){return h[k]!==void 0?h[k]:s.getParameter(k)}function ce(k,H){h[k]!==H&&(s.pixelStorei(k,H),h[k]=H)}function Se(k){ne.equals(k)===!1&&(s.scissor(k.x,k.y,k.z,k.w),ne.copy(k))}function Ae(k){me.equals(k)===!1&&(s.viewport(k.x,k.y,k.z,k.w),me.copy(k))}function re(k,H){let G=l.get(H);G===void 0&&(G=new WeakMap,l.set(H,G));let $=G.get(k);$===void 0&&($=s.getUniformBlockIndex(H,k.name),s.uniformBlockBinding(H,$,$),G.set(k,$))}function N(k,H,G){let ae=l.get(H).get(k);c[ae]!==G&&(s.bindBufferBase(s.UNIFORM_BUFFER,ae,G),c[ae]=G)}function X(){s.disable(s.BLEND),s.disable(s.CULL_FACE),s.disable(s.DEPTH_TEST),s.disable(s.POLYGON_OFFSET_FILL),s.disable(s.SCISSOR_TEST),s.disable(s.STENCIL_TEST),s.disable(s.SAMPLE_ALPHA_TO_COVERAGE),s.blendEquation(s.FUNC_ADD),s.blendFunc(s.ONE,s.ZERO),s.blendFuncSeparate(s.ONE,s.ZERO,s.ONE,s.ZERO),s.blendColor(0,0,0,0),s.colorMask(!0,!0,!0,!0),s.clearColor(0,0,0,0),s.depthMask(!0),s.depthFunc(s.LESS),a.setReversed(!1),s.clearDepth(1),s.stencilMask(4294967295),s.stencilFunc(s.ALWAYS,0,4294967295),s.stencilOp(s.KEEP,s.KEEP,s.KEEP),s.clearStencil(0),s.cullFace(s.BACK),s.frontFace(s.CCW),s.polygonOffset(0,0),s.activeTexture(s.TEXTURE0),s.bindFramebuffer(s.FRAMEBUFFER,null),s.bindFramebuffer(s.DRAW_FRAMEBUFFER,null),s.bindFramebuffer(s.READ_FRAMEBUFFER,null),s.useProgram(null),s.lineWidth(1),s.scissor(0,0,s.canvas.width,s.canvas.height),s.viewport(0,0,s.canvas.width,s.canvas.height),s.pixelStorei(s.PACK_ALIGNMENT,4),s.pixelStorei(s.UNPACK_ALIGNMENT,4),s.pixelStorei(s.UNPACK_FLIP_Y_WEBGL,!1),s.pixelStorei(s.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!1),s.pixelStorei(s.UNPACK_COLORSPACE_CONVERSION_WEBGL,s.BROWSER_DEFAULT_WEBGL),s.pixelStorei(s.PACK_ROW_LENGTH,0),s.pixelStorei(s.PACK_SKIP_PIXELS,0),s.pixelStorei(s.PACK_SKIP_ROWS,0),s.pixelStorei(s.UNPACK_ROW_LENGTH,0),s.pixelStorei(s.UNPACK_IMAGE_HEIGHT,0),s.pixelStorei(s.UNPACK_SKIP_PIXELS,0),s.pixelStorei(s.UNPACK_SKIP_ROWS,0),s.pixelStorei(s.UNPACK_SKIP_IMAGES,0),u={},h={},Z=null,Q={},d={},c={},f=new WeakMap,p=[],v=null,g=!1,m=null,_=null,w=null,M=null,C=null,S=null,x=null,y=new Ve(0,0,0),E=0,b=!1,A=null,D=null,B=null,I=null,z=null,ne.set(0,0,s.canvas.width,s.canvas.height),me.set(0,0,s.canvas.width,s.canvas.height),r.reset(),a.reset(),o.reset()}return{buffers:{color:r,depth:a,stencil:o},enable:ye,disable:Ie,bindFramebuffer:yt,drawBuffers:Ge,useProgram:it,setBlending:he,setMaterial:ge,setFlipSided:Ce,setCullFace:we,setLineWidth:Ze,setPolygonOffset:Ue,setScissorTest:st,activeTexture:P,bindTexture:W,unbindTexture:L,compressedTexImage2D:ue,compressedTexImage3D:pe,texImage2D:R,texImage3D:J,pixelStorei:ce,getParameter:de,updateUBOMapping:re,uniformBlockBinding:N,texStorage2D:De,texStorage3D:U,texSubImage2D:Me,texSubImage3D:oe,compressedTexSubImage2D:He,compressedTexSubImage3D:xe,scissor:Se,viewport:Ae,reset:X}}function vy(s,e,t,n,i,r,a){let o=e.has("WEBGL_multisampled_render_to_texture")?e.get("WEBGL_multisampled_render_to_texture"):null,c=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),l=new _e,u=new WeakMap,h=new Set,d,f=new WeakMap,p=new Set,v=new FinalizationRegistry(U=>p.delete(U)),g=!1;try{g=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function m(U,R){return g?new OffscreenCanvas(U,R):Fr("canvas")}function _(U,R,J){let de=1,ce=De(U);if((ce.width>J||ce.height>J)&&(de=J/Math.max(ce.width,ce.height)),de<1)if(typeof HTMLImageElement<"u"&&U instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&U instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&U instanceof ImageBitmap||typeof VideoFrame<"u"&&U instanceof VideoFrame){let Se=Math.floor(de*ce.width),Ae=Math.floor(de*ce.height);d===void 0&&(d=m(Se,Ae));let re=R?m(Se,Ae):d;return re.width=Se,re.height=Ae,re.getContext("2d").drawImage(U,0,0,Se,Ae),Je("WebGLRenderer: Texture has been resized from ("+ce.width+"x"+ce.height+") to ("+Se+"x"+Ae+")."),re}else return"data"in U&&Je("WebGLRenderer: Image in DataTexture is too big ("+ce.width+"x"+ce.height+")."),U;return U}function w(U){return U.generateMipmaps}function M(U){s.generateMipmap(U)}function C(U){return U.isWebGLCubeRenderTarget?s.TEXTURE_CUBE_MAP:U.isWebGL3DRenderTarget?s.TEXTURE_3D:U.isWebGLArrayRenderTarget||U.isCompressedArrayTexture?s.TEXTURE_2D_ARRAY:s.TEXTURE_2D}function S(U,R,J,de,ce,Se=!1){if(U!==null){if(s[U]!==void 0)return s[U];Je("WebGLRenderer: Attempt to use non-existing WebGL internal format '"+U+"'")}let Ae;de&&(Ae=e.get("EXT_texture_norm16"),Ae||Je("WebGLRenderer: Unable to use normalized textures without EXT_texture_norm16 extension"));let re=R;if(R===s.RED&&(J===s.FLOAT&&(re=s.R32F),J===s.HALF_FLOAT&&(re=s.R16F),J===s.UNSIGNED_BYTE&&(re=s.R8),J===s.UNSIGNED_SHORT&&Ae&&(re=Ae.R16_EXT),J===s.SHORT&&Ae&&(re=Ae.R16_SNORM_EXT)),R===s.RED_INTEGER&&(J===s.UNSIGNED_BYTE&&(re=s.R8UI),J===s.UNSIGNED_SHORT&&(re=s.R16UI),J===s.UNSIGNED_INT&&(re=s.R32UI),J===s.BYTE&&(re=s.R8I),J===s.SHORT&&(re=s.R16I),J===s.INT&&(re=s.R32I)),R===s.RG&&(J===s.FLOAT&&(re=s.RG32F),J===s.HALF_FLOAT&&(re=s.RG16F),J===s.UNSIGNED_BYTE&&(re=s.RG8),J===s.UNSIGNED_SHORT&&Ae&&(re=Ae.RG16_EXT),J===s.SHORT&&Ae&&(re=Ae.RG16_SNORM_EXT)),R===s.RG_INTEGER&&(J===s.UNSIGNED_BYTE&&(re=s.RG8UI),J===s.UNSIGNED_SHORT&&(re=s.RG16UI),J===s.UNSIGNED_INT&&(re=s.RG32UI),J===s.BYTE&&(re=s.RG8I),J===s.SHORT&&(re=s.RG16I),J===s.INT&&(re=s.RG32I)),R===s.RGB_INTEGER&&(J===s.UNSIGNED_BYTE&&(re=s.RGB8UI),J===s.UNSIGNED_SHORT&&(re=s.RGB16UI),J===s.UNSIGNED_INT&&(re=s.RGB32UI),J===s.BYTE&&(re=s.RGB8I),J===s.SHORT&&(re=s.RGB16I),J===s.INT&&(re=s.RGB32I)),R===s.RGBA_INTEGER&&(J===s.UNSIGNED_BYTE&&(re=s.RGBA8UI),J===s.UNSIGNED_SHORT&&(re=s.RGBA16UI),J===s.UNSIGNED_INT&&(re=s.RGBA32UI),J===s.BYTE&&(re=s.RGBA8I),J===s.SHORT&&(re=s.RGBA16I),J===s.INT&&(re=s.RGBA32I)),R===s.RGB&&(J===s.UNSIGNED_SHORT&&Ae&&(re=Ae.RGB16_EXT),J===s.SHORT&&Ae&&(re=Ae.RGB16_SNORM_EXT),J===s.UNSIGNED_INT_5_9_9_9_REV&&(re=s.RGB9_E5),J===s.UNSIGNED_INT_10F_11F_11F_REV&&(re=s.R11F_G11F_B10F)),R===s.RGBA){let N=Se?Ua:ht.getTransfer(ce);J===s.FLOAT&&(re=s.RGBA32F),J===s.HALF_FLOAT&&(re=s.RGBA16F),J===s.UNSIGNED_BYTE&&(re=N===Tt?s.SRGB8_ALPHA8:s.RGBA8),J===s.UNSIGNED_SHORT&&Ae&&(re=Ae.RGBA16_EXT),J===s.SHORT&&Ae&&(re=Ae.RGBA16_SNORM_EXT),J===s.UNSIGNED_SHORT_4_4_4_4&&(re=s.RGBA4),J===s.UNSIGNED_SHORT_5_5_5_1&&(re=s.RGB5_A1)}return(re===s.R16F||re===s.R32F||re===s.RG16F||re===s.RG32F||re===s.RGBA16F||re===s.RGBA32F)&&e.get("EXT_color_buffer_float"),re}function x(U,R){let J;return U?R===null||R===_i||R===ss?J=s.DEPTH24_STENCIL8:R===jn?J=s.DEPTH32F_STENCIL8:R===na&&(J=s.DEPTH24_STENCIL8,Je("DepthTexture: 16 bit depth attachment is not supported with stencil. Using 24-bit attachment.")):R===null||R===_i||R===ss?J=s.DEPTH_COMPONENT24:R===jn?J=s.DEPTH_COMPONENT32F:R===na&&(J=s.DEPTH_COMPONENT16),J}function y(U,R){return w(U)===!0||U.isFramebufferTexture&&U.minFilter!==It&&U.minFilter!==Ut?Math.log2(Math.max(R.width,R.height))+1:U.mipmaps.length>0?U.mipmaps.length:U.isCompressedTexture&&Array.isArray(U.image)?R.mipmaps.length:1}function E(U){let R=new WeakRef(U);n.get(U).__ref=R,p.add(R),v.register(U,R,R)}function b(U){let R=n.get(U).__ref;R!==void 0&&(p.delete(R),v.unregister(R))}function A(U){B(U.target)}function D(U){I(U.target)}function B(U){U.removeEventListener("dispose",A),b(U),V(U),U.isVideoTexture&&u.delete(U),U.isHTMLTexture&&h.delete(U)}function I(U){U.removeEventListener("dispose",D),b(U),Y(U)}function z(){for(let U of p){let R=U.deref();R!==void 0&&(R.isRenderTarget===!0?I(R):B(R))}p.clear(),h.clear()}function V(U){let R=n.get(U);if(R.__webglInit===void 0)return;let J=U.source,de=f.get(J);if(de){let ce=de[R.__cacheKey];ce.usedTimes--,ce.usedTimes===0&&O(U),Object.keys(de).length===0&&f.delete(J)}n.remove(U)}function O(U){let R=n.get(U);s.deleteTexture(R.__webglTexture);let J=U.source,de=f.get(J);delete de[R.__cacheKey],a.memory.textures--}function Y(U){let R=n.get(U);R.__depthDisposeCallback&&R.__depthDisposeCallback();let J=U.depthTexture;if(J&&J.renderTarget===U&&B(J),U.isWebGLCubeRenderTarget)for(let ce=0;ce<6;ce++){if(Array.isArray(R.__webglFramebuffer[ce]))for(let Se=0;Se<R.__webglFramebuffer[ce].length;Se++)s.deleteFramebuffer(R.__webglFramebuffer[ce][Se]);else s.deleteFramebuffer(R.__webglFramebuffer[ce]);R.__webglDepthbuffer&&s.deleteRenderbuffer(R.__webglDepthbuffer[ce])}else{if(Array.isArray(R.__webglFramebuffer))for(let ce=0;ce<R.__webglFramebuffer.length;ce++)s.deleteFramebuffer(R.__webglFramebuffer[ce]);else s.deleteFramebuffer(R.__webglFramebuffer);if(R.__webglDepthbuffer&&s.deleteRenderbuffer(R.__webglDepthbuffer),R.__webglMultisampledFramebuffer&&s.deleteFramebuffer(R.__webglMultisampledFramebuffer),R.__webglColorRenderbuffer)for(let ce=0;ce<R.__webglColorRenderbuffer.length;ce++)R.__webglColorRenderbuffer[ce]&&s.deleteRenderbuffer(R.__webglColorRenderbuffer[ce]);R.__webglDepthRenderbuffer&&s.deleteRenderbuffer(R.__webglDepthRenderbuffer)}let de=U.textures;for(let ce=0,Se=de.length;ce<Se;ce++){let Ae=n.get(de[ce]);Ae.__webglTexture&&(s.deleteTexture(Ae.__webglTexture),a.memory.textures--),n.remove(de[ce])}n.remove(U)}let K=0;function Z(){K=0}function Q(){return K}function fe(U){K=U}function Te(){let U=K;return U>=i.maxTextures&&Je("WebGLTextures: Trying to use "+(U+1)+" texture units while this GPU supports only "+i.maxTextures),K+=1,U}function ne(U){let R=[];return R.push(U.wrapS),R.push(U.wrapT),R.push(U.wrapR||0),R.push(U.magFilter),R.push(U.minFilter),R.push(U.anisotropy),R.push(U.internalFormat),R.push(U.format),R.push(U.type),R.push(U.generateMipmaps),R.push(U.mipmapsAutoUpdate),R.push(U.premultiplyAlpha),R.push(U.flipY),R.push(U.unpackAlignment),R.push(U.colorSpace),R.join()}function me(U,R){let J=n.get(U);if(U.isVideoTexture&&He(U),U.isRenderTargetTexture===!1&&U.isExternalTexture!==!0&&U.version>0&&J.__version!==U.version){let de=U.image;if(de===null)Je("WebGLRenderer: Texture marked for update but no image data found.");else if(de.complete===!1)Je("WebGLRenderer: Texture marked for update but image is incomplete");else{ge(J,U,R);return}}else U.isExternalTexture&&(J.__webglTexture=U.sourceTexture?U.sourceTexture:null);t.bindTexture(s.TEXTURE_2D,J.__webglTexture,s.TEXTURE0+R)}function Ee(U,R){let J=n.get(U);if(U.isRenderTargetTexture===!1&&U.version>0&&J.__version!==U.version){ge(J,U,R);return}else U.isExternalTexture&&(J.__webglTexture=U.sourceTexture?U.sourceTexture:null);t.bindTexture(s.TEXTURE_2D_ARRAY,J.__webglTexture,s.TEXTURE0+R)}function ze(U,R){let J=n.get(U);if(U.isRenderTargetTexture===!1&&U.version>0&&J.__version!==U.version){ge(J,U,R);return}t.bindTexture(s.TEXTURE_3D,J.__webglTexture,s.TEXTURE0+R)}function ye(U,R){let J=n.get(U);if(U.version>0&&J.__version!==U.version){Ce(J,U,R);return}t.bindTexture(s.TEXTURE_CUBE_MAP,J.__webglTexture,s.TEXTURE0+R)}let Ie={[Rn]:s.REPEAT,[$n]:s.CLAMP_TO_EDGE,[Dr]:s.MIRRORED_REPEAT},yt={[It]:s.NEAREST,[Yc]:s.NEAREST_MIPMAP_NEAREST,[ar]:s.NEAREST_MIPMAP_LINEAR,[Ut]:s.LINEAR,[ta]:s.LINEAR_MIPMAP_NEAREST,[Mn]:s.LINEAR_MIPMAP_LINEAR},Ge={[nm]:s.NEVER,[Vh]:s.ALWAYS,[im]:s.LESS,[Gh]:s.LEQUAL,[sm]:s.EQUAL,[Hh]:s.GEQUAL,[rm]:s.GREATER,[am]:s.NOTEQUAL};function it(U,R){if(R.type===jn&&e.has("OES_texture_float_linear")===!1&&(R.magFilter===Ut||R.magFilter===ta||R.magFilter===ar||R.magFilter===Mn||R.minFilter===Ut||R.minFilter===ta||R.minFilter===ar||R.minFilter===Mn)&&Je("WebGLRenderer: Unable to use linear filtering with floating point textures. OES_texture_float_linear not supported on this device."),s.texParameteri(U,s.TEXTURE_WRAP_S,Ie[R.wrapS]),s.texParameteri(U,s.TEXTURE_WRAP_T,Ie[R.wrapT]),(U===s.TEXTURE_3D||U===s.TEXTURE_2D_ARRAY)&&s.texParameteri(U,s.TEXTURE_WRAP_R,Ie[R.wrapR]),s.texParameteri(U,s.TEXTURE_MAG_FILTER,yt[R.magFilter]),s.texParameteri(U,s.TEXTURE_MIN_FILTER,yt[R.minFilter]),R.compareFunction&&(s.texParameteri(U,s.TEXTURE_COMPARE_MODE,s.COMPARE_REF_TO_TEXTURE),s.texParameteri(U,s.TEXTURE_COMPARE_FUNC,Ge[R.compareFunction])),e.has("EXT_texture_filter_anisotropic")===!0){if(R.magFilter===It||R.minFilter!==ar&&R.minFilter!==Mn||R.type===jn&&e.has("OES_texture_float_linear")===!1)return;if(R.anisotropy>1||n.get(R).__currentAnisotropy){let J=e.get("EXT_texture_filter_anisotropic");s.texParameterf(U,J.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(R.anisotropy,i.getMaxAnisotropy())),n.get(R).__currentAnisotropy=R.anisotropy}}}function Re(U,R){let J=!1;U.__webglInit===void 0&&(U.__webglInit=!0,R.addEventListener("dispose",A),E(R));let de=R.source,ce=f.get(de);ce===void 0&&(ce={},f.set(de,ce));let Se=ne(R);if(Se!==U.__cacheKey){ce[Se]===void 0&&(ce[Se]={texture:s.createTexture(),usedTimes:0},a.memory.textures++,J=!0),ce[Se].usedTimes++;let Ae=ce[U.__cacheKey];Ae!==void 0&&(ce[U.__cacheKey].usedTimes--,Ae.usedTimes===0&&O(R)),U.__cacheKey=Se,U.__webglTexture=ce[Se].texture}return J}function ie(U,R,J){return Math.floor(Math.floor(U/J)/R)}function he(U,R,J,de){let Se=U.updateRanges;if(Se.length===0)t.texSubImage2D(s.TEXTURE_2D,0,0,0,R.width,R.height,J,de,R.data);else{Se.sort((k,H)=>k.start-H.start);let Ae=0;for(let k=1;k<Se.length;k++){let H=Se[Ae],G=Se[k],$=H.start+H.count,ae=ie(G.start,R.width,4),le=ie(H.start,R.width,4);G.start<=$+1&&ae===le&&ie(G.start+G.count-1,R.width,4)===ae?H.count=Math.max(H.count,G.start+G.count-H.start):(++Ae,Se[Ae]=G)}Se.length=Ae+1;let re=t.getParameter(s.UNPACK_ROW_LENGTH),N=t.getParameter(s.UNPACK_SKIP_PIXELS),X=t.getParameter(s.UNPACK_SKIP_ROWS);t.pixelStorei(s.UNPACK_ROW_LENGTH,R.width);for(let k=0,H=Se.length;k<H;k++){let G=Se[k],$=Math.floor(G.start/4),ae=Math.ceil(G.count/4),le=$%R.width,Oe=Math.floor($/R.width),ct=ae,ve=1;t.pixelStorei(s.UNPACK_SKIP_PIXELS,le),t.pixelStorei(s.UNPACK_SKIP_ROWS,Oe),t.texSubImage2D(s.TEXTURE_2D,0,le,Oe,ct,ve,J,de,R.data)}U.clearUpdateRanges(),t.pixelStorei(s.UNPACK_ROW_LENGTH,re),t.pixelStorei(s.UNPACK_SKIP_PIXELS,N),t.pixelStorei(s.UNPACK_SKIP_ROWS,X)}}function ge(U,R,J){let de=s.TEXTURE_2D;(R.isDataArrayTexture||R.isCompressedArrayTexture)&&(de=s.TEXTURE_2D_ARRAY),R.isData3DTexture&&(de=s.TEXTURE_3D);let ce=Re(U,R),Se=R.source;t.bindTexture(de,U.__webglTexture,s.TEXTURE0+J);let Ae=n.get(Se);if(Se.version!==Ae.__version||ce===!0){if(t.activeTexture(s.TEXTURE0+J),(typeof ImageBitmap<"u"&&R.image instanceof ImageBitmap)===!1){let ve=ht.getPrimaries(ht.workingColorSpace),Ye=R.colorSpace===Mi?null:ht.getPrimaries(R.colorSpace),ut=R.colorSpace===Mi||ve===Ye?s.NONE:s.BROWSER_DEFAULT_WEBGL;t.pixelStorei(s.UNPACK_FLIP_Y_WEBGL,R.flipY),t.pixelStorei(s.UNPACK_PREMULTIPLY_ALPHA_WEBGL,R.premultiplyAlpha),t.pixelStorei(s.UNPACK_COLORSPACE_CONVERSION_WEBGL,ut)}t.pixelStorei(s.UNPACK_ALIGNMENT,R.unpackAlignment);let N=_(R.image,!1,i.maxTextureSize);N=xe(R,N);let X=r.convert(R.format,R.colorSpace),k=r.convert(R.type),H=S(R.internalFormat,X,k,R.normalized,R.colorSpace,R.isVideoTexture);it(de,R);let G,$=R.mipmaps,ae=R.isVideoTexture!==!0,le=Ae.__version===void 0||ce===!0,Oe=Se.dataReady,ct=y(R,N);if(R.isDepthTexture)H=x(R.format===yi,R.type),le&&(ae?t.texStorage2D(s.TEXTURE_2D,1,H,N.width,N.height):t.texImage2D(s.TEXTURE_2D,0,H,N.width,N.height,0,X,k,null));else if(R.isDataTexture)if($.length>0){ae&&le&&t.texStorage2D(s.TEXTURE_2D,ct,H,$[0].width,$[0].height);for(let ve=0,Ye=$.length;ve<Ye;ve++)G=$[ve],ae?Oe&&t.texSubImage2D(s.TEXTURE_2D,ve,0,0,G.width,G.height,X,k,G.data):t.texImage2D(s.TEXTURE_2D,ve,H,G.width,G.height,0,X,k,G.data);R.generateMipmaps=!1}else ae?(le&&t.texStorage2D(s.TEXTURE_2D,ct,H,N.width,N.height),Oe&&he(R,N,X,k)):t.texImage2D(s.TEXTURE_2D,0,H,N.width,N.height,0,X,k,N.data);else if(R.isCompressedTexture)if(R.isCompressedArrayTexture){ae&&le&&t.texStorage3D(s.TEXTURE_2D_ARRAY,ct,H,$[0].width,$[0].height,N.depth);for(let ve=0,Ye=$.length;ve<Ye;ve++)if(G=$[ve],R.format!==bn)if(X!==null)if(ae){if(Oe)if(R.layerUpdates.size>0){let ut=ed(G.width,G.height,R.format,R.type);for(let Ne of R.layerUpdates){let Ct=G.data.subarray(Ne*ut/G.data.BYTES_PER_ELEMENT,(Ne+1)*ut/G.data.BYTES_PER_ELEMENT);t.compressedTexSubImage3D(s.TEXTURE_2D_ARRAY,ve,0,0,Ne,G.width,G.height,1,X,Ct)}}else t.compressedTexSubImage3D(s.TEXTURE_2D_ARRAY,ve,0,0,0,G.width,G.height,N.depth,X,G.data)}else t.compressedTexImage3D(s.TEXTURE_2D_ARRAY,ve,H,G.width,G.height,N.depth,0,G.data,0,0);else Je("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()");else ae?Oe&&t.texSubImage3D(s.TEXTURE_2D_ARRAY,ve,0,0,0,G.width,G.height,N.depth,X,k,G.data):t.texImage3D(s.TEXTURE_2D_ARRAY,ve,H,G.width,G.height,N.depth,0,X,k,G.data);R.layerUpdates.size>0&&R.clearLayerUpdates()}else{ae&&le&&t.texStorage2D(s.TEXTURE_2D,ct,H,$[0].width,$[0].height);for(let ve=0,Ye=$.length;ve<Ye;ve++)G=$[ve],R.format!==bn?X!==null?ae?Oe&&t.compressedTexSubImage2D(s.TEXTURE_2D,ve,0,0,G.width,G.height,X,G.data):t.compressedTexImage2D(s.TEXTURE_2D,ve,H,G.width,G.height,0,G.data):Je("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):ae?Oe&&t.texSubImage2D(s.TEXTURE_2D,ve,0,0,G.width,G.height,X,k,G.data):t.texImage2D(s.TEXTURE_2D,ve,H,G.width,G.height,0,X,k,G.data)}else if(R.isDataArrayTexture)if(ae){if(le&&t.texStorage3D(s.TEXTURE_2D_ARRAY,ct,H,N.width,N.height,N.depth),Oe)if(R.layerUpdates.size>0){let ve=ed(N.width,N.height,R.format,R.type);for(let Ye of R.layerUpdates){let ut=N.data.subarray(Ye*ve/N.data.BYTES_PER_ELEMENT,(Ye+1)*ve/N.data.BYTES_PER_ELEMENT);t.texSubImage3D(s.TEXTURE_2D_ARRAY,0,0,0,Ye,N.width,N.height,1,X,k,ut)}R.clearLayerUpdates()}else t.texSubImage3D(s.TEXTURE_2D_ARRAY,0,0,0,0,N.width,N.height,N.depth,X,k,N.data)}else t.texImage3D(s.TEXTURE_2D_ARRAY,0,H,N.width,N.height,N.depth,0,X,k,N.data);else if(R.isData3DTexture)ae?(le&&t.texStorage3D(s.TEXTURE_3D,ct,H,N.width,N.height,N.depth),Oe&&t.texSubImage3D(s.TEXTURE_3D,0,0,0,0,N.width,N.height,N.depth,X,k,N.data)):t.texImage3D(s.TEXTURE_3D,0,H,N.width,N.height,N.depth,0,X,k,N.data);else if(R.isFramebufferTexture){if(le)if(ae)t.texStorage2D(s.TEXTURE_2D,ct,H,N.width,N.height);else{let ve=N.width,Ye=N.height;for(let ut=0;ut<ct;ut++)t.texImage2D(s.TEXTURE_2D,ut,H,ve,Ye,0,X,k,null),ve>>=1,Ye>>=1}}else if(R.isHTMLTexture){if("texElementImage2D"in s){let ve=s.canvas;if(ve.hasAttribute("layoutsubtree")||ve.setAttribute("layoutsubtree","true"),N.parentNode!==ve){ve.appendChild(N),h.add(R),ve.onpaint=Ye=>{let ut=Ye.changedElements;for(let Ne of h)ut.includes(Ne.image)&&(Ne.needsUpdate=!0)},ve.requestPaint();return}if(s.texElementImage2D.length===3)s.texElementImage2D(s.TEXTURE_2D,s.RGBA8,N);else{let ut=s.RGBA,Ne=s.RGBA,Ct=s.UNSIGNED_BYTE;s.texElementImage2D(s.TEXTURE_2D,0,ut,Ne,Ct,N)}s.texParameteri(s.TEXTURE_2D,s.TEXTURE_MIN_FILTER,s.LINEAR),s.texParameteri(s.TEXTURE_2D,s.TEXTURE_WRAP_S,s.CLAMP_TO_EDGE),s.texParameteri(s.TEXTURE_2D,s.TEXTURE_WRAP_T,s.CLAMP_TO_EDGE)}}else if($.length>0){if(ae&&le){let ve=De($[0]);t.texStorage2D(s.TEXTURE_2D,ct,H,ve.width,ve.height)}for(let ve=0,Ye=$.length;ve<Ye;ve++)G=$[ve],ae?Oe&&t.texSubImage2D(s.TEXTURE_2D,ve,0,0,X,k,G):t.texImage2D(s.TEXTURE_2D,ve,H,X,k,G);R.generateMipmaps=!1}else if(ae){if(le){let ve=De(N);t.texStorage2D(s.TEXTURE_2D,ct,H,ve.width,ve.height)}Oe&&t.texSubImage2D(s.TEXTURE_2D,0,0,0,X,k,N)}else t.texImage2D(s.TEXTURE_2D,0,H,X,k,N);w(R)&&R.mipmapsAutoUpdate===!0&&M(de),Ae.__version=Se.version,R.onUpdate&&R.onUpdate(R)}U.__version=R.version}function Ce(U,R,J){if(R.image.length!==6)return;let de=Re(U,R),ce=R.source;t.bindTexture(s.TEXTURE_CUBE_MAP,U.__webglTexture,s.TEXTURE0+J);let Se=n.get(ce);if(ce.version!==Se.__version||de===!0){t.activeTexture(s.TEXTURE0+J);let Ae=ht.getPrimaries(ht.workingColorSpace),re=R.colorSpace===Mi?null:ht.getPrimaries(R.colorSpace),N=R.colorSpace===Mi||Ae===re?s.NONE:s.BROWSER_DEFAULT_WEBGL;t.pixelStorei(s.UNPACK_FLIP_Y_WEBGL,R.flipY),t.pixelStorei(s.UNPACK_PREMULTIPLY_ALPHA_WEBGL,R.premultiplyAlpha),t.pixelStorei(s.UNPACK_ALIGNMENT,R.unpackAlignment),t.pixelStorei(s.UNPACK_COLORSPACE_CONVERSION_WEBGL,N);let X=R.isCompressedTexture||R.image[0].isCompressedTexture,k=R.image[0]&&R.image[0].isDataTexture,H=[];for(let Ne=0;Ne<6;Ne++)!X&&!k?H[Ne]=_(R.image[Ne],!0,i.maxCubemapSize):H[Ne]=k?R.image[Ne].image:R.image[Ne],H[Ne]=xe(R,H[Ne]);let G=H[0],$=r.convert(R.format,R.colorSpace),ae=r.convert(R.type),le=S(R.internalFormat,$,ae,R.normalized,R.colorSpace),Oe=R.isVideoTexture!==!0,ct=Se.__version===void 0||de===!0,ve=ce.dataReady,Ye=y(R,G);it(s.TEXTURE_CUBE_MAP,R);let ut;if(R.isDepthTexture){if(le=x(R.format===yi,R.type),ct)if(Oe)t.texStorage2D(s.TEXTURE_CUBE_MAP,1,le,G.width,G.height);else for(let Ne=0;Ne<6;Ne++)t.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Ne,0,le,G.width,G.height,0,$,ae,null)}else if(X){Oe&&ct&&t.texStorage2D(s.TEXTURE_CUBE_MAP,Ye,le,G.width,G.height);for(let Ne=0;Ne<6;Ne++){ut=H[Ne].mipmaps;for(let Ct=0;Ct<ut.length;Ct++){let on=ut[Ct];R.format!==bn?$!==null?Oe?ve&&t.compressedTexSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Ne,Ct,0,0,on.width,on.height,$,on.data):t.compressedTexImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Ne,Ct,le,on.width,on.height,0,on.data):Je("WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):Oe?ve&&t.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Ne,Ct,0,0,on.width,on.height,$,ae,on.data):t.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Ne,Ct,le,on.width,on.height,0,$,ae,on.data)}}}else{if(ut=R.mipmaps,Oe&&ct){ut.length>0&&Ye++;let Ne=De(H[0]);t.texStorage2D(s.TEXTURE_CUBE_MAP,Ye,le,Ne.width,Ne.height)}for(let Ne=0;Ne<6;Ne++)if(k){Oe?ve&&t.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Ne,0,0,0,H[Ne].width,H[Ne].height,$,ae,H[Ne].data):t.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Ne,0,le,H[Ne].width,H[Ne].height,0,$,ae,H[Ne].data);for(let Ct=0;Ct<ut.length;Ct++){let ms=ut[Ct].image[Ne].image;Oe?ve&&t.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Ne,Ct+1,0,0,ms.width,ms.height,$,ae,ms.data):t.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Ne,Ct+1,le,ms.width,ms.height,0,$,ae,ms.data)}}else{Oe?ve&&t.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Ne,0,0,0,$,ae,H[Ne]):t.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Ne,0,le,$,ae,H[Ne]);for(let Ct=0;Ct<ut.length;Ct++){let on=ut[Ct];Oe?ve&&t.texSubImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Ne,Ct+1,0,0,$,ae,on.image[Ne]):t.texImage2D(s.TEXTURE_CUBE_MAP_POSITIVE_X+Ne,Ct+1,le,$,ae,on.image[Ne])}}}w(R)&&R.mipmapsAutoUpdate===!0&&M(s.TEXTURE_CUBE_MAP),Se.__version=ce.version,R.onUpdate&&R.onUpdate(R)}U.__version=R.version}function we(U,R,J,de,ce,Se){let Ae=r.convert(J.format,J.colorSpace),re=r.convert(J.type),N=S(J.internalFormat,Ae,re,J.normalized,J.colorSpace),X=n.get(R),k=n.get(J);if(k.__renderTarget=R,!X.__hasExternalTextures){let H=Math.max(1,R.width>>Se),G=Math.max(1,R.height>>Se);ce===s.TEXTURE_3D||ce===s.TEXTURE_2D_ARRAY?t.texImage3D(ce,Se,N,H,G,R.depth,0,Ae,re,null):t.texImage2D(ce,Se,N,H,G,0,Ae,re,null)}t.bindFramebuffer(s.FRAMEBUFFER,U),oe(R)?o.framebufferTexture2DMultisampleEXT(s.FRAMEBUFFER,de,ce,k.__webglTexture,0,Me(R)):(ce===s.TEXTURE_2D||ce>=s.TEXTURE_CUBE_MAP_POSITIVE_X&&ce<=s.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&s.framebufferTexture2D(s.FRAMEBUFFER,de,ce,k.__webglTexture,Se),t.bindFramebuffer(s.FRAMEBUFFER,null)}function Ze(U,R,J){if(s.bindRenderbuffer(s.RENDERBUFFER,U),R.depthBuffer){let de=R.depthTexture,ce=de&&de.isDepthTexture?de.type:null,Se=x(R.stencilBuffer,ce),Ae=R.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT;oe(R)?o.renderbufferStorageMultisampleEXT(s.RENDERBUFFER,Me(R),Se,R.width,R.height):J?s.renderbufferStorageMultisample(s.RENDERBUFFER,Me(R),Se,R.width,R.height):s.renderbufferStorage(s.RENDERBUFFER,Se,R.width,R.height),s.framebufferRenderbuffer(s.FRAMEBUFFER,Ae,s.RENDERBUFFER,U)}else{let de=R.textures;for(let ce=0;ce<de.length;ce++){let Se=de[ce],Ae=r.convert(Se.format,Se.colorSpace),re=r.convert(Se.type),N=S(Se.internalFormat,Ae,re,Se.normalized,Se.colorSpace);oe(R)?o.renderbufferStorageMultisampleEXT(s.RENDERBUFFER,Me(R),N,R.width,R.height):J?s.renderbufferStorageMultisample(s.RENDERBUFFER,Me(R),N,R.width,R.height):s.renderbufferStorage(s.RENDERBUFFER,N,R.width,R.height)}}s.bindRenderbuffer(s.RENDERBUFFER,null)}function Ue(U,R,J){let de=R.isWebGLCubeRenderTarget===!0;if(t.bindFramebuffer(s.FRAMEBUFFER,U),!(R.depthTexture&&R.depthTexture.isDepthTexture))throw new Error("THREE.WebGLTextures: renderTarget.depthTexture must be an instance of THREE.DepthTexture.");let ce=n.get(R.depthTexture);ce.__renderTarget=R;let Se=de?R.depthTexture.image[0]:R.depthTexture.image;(!ce.__webglTexture||Se.width!==R.width||Se.height!==R.height)&&(Se.width=R.width,Se.height=R.height,R.depthTexture.needsUpdate=!0),de?ye(R.depthTexture,0):me(R.depthTexture,0);let Ae=ce.__webglTexture,re=Me(R),N=de?s.TEXTURE_CUBE_MAP_POSITIVE_X+J:s.TEXTURE_2D,X=R.depthTexture.format===yi?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT;if(R.depthTexture.format===Yi)oe(R)?o.framebufferTexture2DMultisampleEXT(s.FRAMEBUFFER,X,N,Ae,0,re):s.framebufferTexture2D(s.FRAMEBUFFER,X,N,Ae,0);else if(R.depthTexture.format===yi)oe(R)?o.framebufferTexture2DMultisampleEXT(s.FRAMEBUFFER,X,N,Ae,0,re):s.framebufferTexture2D(s.FRAMEBUFFER,X,N,Ae,0);else throw new Error("THREE.WebGLTextures: Unknown depthTexture format.")}function st(U){let R=n.get(U),J=U.isWebGLCubeRenderTarget===!0;if(R.__boundDepthTexture!==U.depthTexture){let de=U.depthTexture;if(R.__depthDisposeCallback&&R.__depthDisposeCallback(),de){let ce=()=>{delete R.__boundDepthTexture,delete R.__depthDisposeCallback,de.removeEventListener("dispose",ce)};de.addEventListener("dispose",ce),R.__depthDisposeCallback=ce}R.__boundDepthTexture=de}if(U.depthTexture&&!R.__autoAllocateDepthBuffer)if(J)for(let de=0;de<6;de++)Ue(R.__webglFramebuffer[de],U,de);else U.texture.mipmaps.length>0?Ue(R.__webglFramebuffer[0],U,0):Ue(R.__webglFramebuffer,U,0);else if(J){R.__webglDepthbuffer=[];for(let de=0;de<6;de++)if(t.bindFramebuffer(s.FRAMEBUFFER,R.__webglFramebuffer[de]),R.__webglDepthbuffer[de]===void 0)R.__webglDepthbuffer[de]=s.createRenderbuffer(),Ze(R.__webglDepthbuffer[de],U,!1);else{let ce=U.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT,Se=R.__webglDepthbuffer[de];s.bindRenderbuffer(s.RENDERBUFFER,Se),s.framebufferRenderbuffer(s.FRAMEBUFFER,ce,s.RENDERBUFFER,Se)}}else if(U.texture.mipmaps.length>0?t.bindFramebuffer(s.FRAMEBUFFER,R.__webglFramebuffer[0]):t.bindFramebuffer(s.FRAMEBUFFER,R.__webglFramebuffer),R.__webglDepthbuffer===void 0)R.__webglDepthbuffer=s.createRenderbuffer(),Ze(R.__webglDepthbuffer,U,!1);else{let ce=U.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT,Se=R.__webglDepthbuffer;s.bindRenderbuffer(s.RENDERBUFFER,Se),s.framebufferRenderbuffer(s.FRAMEBUFFER,ce,s.RENDERBUFFER,Se)}t.bindFramebuffer(s.FRAMEBUFFER,null)}function P(U,R,J){let de=n.get(U);R!==void 0&&we(de.__webglFramebuffer,U,U.texture,s.COLOR_ATTACHMENT0,s.TEXTURE_2D,0),J!==void 0&&st(U)}function W(U){let R=U.texture,J=n.get(U),de=n.get(R);U.addEventListener("dispose",D),E(U);let ce=U.textures,Se=U.isWebGLCubeRenderTarget===!0,Ae=ce.length>1;if(Ae||(de.__webglTexture===void 0&&(de.__webglTexture=s.createTexture()),de.__version=R.version,a.memory.textures++),Se){J.__webglFramebuffer=[];for(let re=0;re<6;re++)if(R.mipmaps.length>0){J.__webglFramebuffer[re]=[];for(let N=0;N<R.mipmaps.length;N++)J.__webglFramebuffer[re][N]=s.createFramebuffer()}else J.__webglFramebuffer[re]=s.createFramebuffer()}else{if(R.mipmaps.length>0){J.__webglFramebuffer=[];for(let re=0;re<R.mipmaps.length;re++)J.__webglFramebuffer[re]=s.createFramebuffer()}else J.__webglFramebuffer=s.createFramebuffer();if(Ae)for(let re=0,N=ce.length;re<N;re++){let X=n.get(ce[re]);X.__webglTexture===void 0&&(X.__webglTexture=s.createTexture(),a.memory.textures++)}if(U.samples>0&&oe(U)===!1){J.__webglMultisampledFramebuffer=s.createFramebuffer(),J.__webglColorRenderbuffer=[],t.bindFramebuffer(s.FRAMEBUFFER,J.__webglMultisampledFramebuffer);for(let re=0;re<ce.length;re++){let N=ce[re];J.__webglColorRenderbuffer[re]=s.createRenderbuffer(),s.bindRenderbuffer(s.RENDERBUFFER,J.__webglColorRenderbuffer[re]);let X=r.convert(N.format,N.colorSpace),k=r.convert(N.type),H=S(N.internalFormat,X,k,N.normalized,N.colorSpace,U.isXRRenderTarget===!0),G=Me(U);s.renderbufferStorageMultisample(s.RENDERBUFFER,G,H,U.width,U.height),s.framebufferRenderbuffer(s.FRAMEBUFFER,s.COLOR_ATTACHMENT0+re,s.RENDERBUFFER,J.__webglColorRenderbuffer[re])}s.bindRenderbuffer(s.RENDERBUFFER,null),U.depthBuffer&&(J.__webglDepthRenderbuffer=s.createRenderbuffer(),Ze(J.__webglDepthRenderbuffer,U,!0)),t.bindFramebuffer(s.FRAMEBUFFER,null)}}if(Se){t.bindTexture(s.TEXTURE_CUBE_MAP,de.__webglTexture),it(s.TEXTURE_CUBE_MAP,R);for(let re=0;re<6;re++)if(R.mipmaps.length>0)for(let N=0;N<R.mipmaps.length;N++)we(J.__webglFramebuffer[re][N],U,R,s.COLOR_ATTACHMENT0,s.TEXTURE_CUBE_MAP_POSITIVE_X+re,N);else we(J.__webglFramebuffer[re],U,R,s.COLOR_ATTACHMENT0,s.TEXTURE_CUBE_MAP_POSITIVE_X+re,0);w(R)?M(s.TEXTURE_CUBE_MAP):R.mipmaps.length>0&&s.texParameteri(s.TEXTURE_CUBE_MAP,s.TEXTURE_MAX_LEVEL,R.mipmaps.length-1),t.unbindTexture()}else if(Ae){for(let re=0,N=ce.length;re<N;re++){let X=ce[re],k=n.get(X),H=s.TEXTURE_2D;(U.isWebGL3DRenderTarget||U.isWebGLArrayRenderTarget)&&(H=U.isWebGL3DRenderTarget?s.TEXTURE_3D:s.TEXTURE_2D_ARRAY),t.bindTexture(H,k.__webglTexture),it(H,X),we(J.__webglFramebuffer,U,X,s.COLOR_ATTACHMENT0+re,H,0),w(X)&&M(H)}t.unbindTexture()}else{let re=s.TEXTURE_2D;if((U.isWebGL3DRenderTarget||U.isWebGLArrayRenderTarget)&&(re=U.isWebGL3DRenderTarget?s.TEXTURE_3D:s.TEXTURE_2D_ARRAY),t.bindTexture(re,de.__webglTexture),it(re,R),R.mipmaps.length>0)for(let N=0;N<R.mipmaps.length;N++)we(J.__webglFramebuffer[N],U,R,s.COLOR_ATTACHMENT0,re,N);else we(J.__webglFramebuffer,U,R,s.COLOR_ATTACHMENT0,re,0);w(R)?M(re):R.mipmaps.length>0&&s.texParameteri(re,s.TEXTURE_MAX_LEVEL,R.mipmaps.length-1),t.unbindTexture()}U.depthBuffer&&st(U)}function L(U){let R=U.textures;for(let J=0,de=R.length;J<de;J++){let ce=R[J];if(w(ce)&&ce.mipmapsAutoUpdate===!0){let Se=C(U),Ae=n.get(ce).__webglTexture;t.bindTexture(Se,Ae),M(Se),t.unbindTexture()}}}let ue=[];function pe(U){if(U.samples>0){if(oe(U)===!1){let R=U.textures,J=U.width,de=U.height,ce=s.COLOR_BUFFER_BIT,Se=U.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT,Ae=n.get(U),re=R.length>1;if(re)for(let X=0;X<R.length;X++)t.bindFramebuffer(s.FRAMEBUFFER,Ae.__webglMultisampledFramebuffer),s.framebufferRenderbuffer(s.FRAMEBUFFER,s.COLOR_ATTACHMENT0+X,s.RENDERBUFFER,null),t.bindFramebuffer(s.FRAMEBUFFER,Ae.__webglFramebuffer),s.framebufferTexture2D(s.DRAW_FRAMEBUFFER,s.COLOR_ATTACHMENT0+X,s.TEXTURE_2D,null,0);t.bindFramebuffer(s.READ_FRAMEBUFFER,Ae.__webglMultisampledFramebuffer),U.texture.mipmaps.length>0?t.bindFramebuffer(s.DRAW_FRAMEBUFFER,Ae.__webglFramebuffer[0]):t.bindFramebuffer(s.DRAW_FRAMEBUFFER,Ae.__webglFramebuffer);for(let X=0;X<R.length;X++){if(U.resolveDepthBuffer&&(U.depthBuffer&&(ce|=s.DEPTH_BUFFER_BIT),U.stencilBuffer&&U.resolveStencilBuffer&&(ce|=s.STENCIL_BUFFER_BIT)),re){s.framebufferRenderbuffer(s.READ_FRAMEBUFFER,s.COLOR_ATTACHMENT0,s.RENDERBUFFER,Ae.__webglColorRenderbuffer[X]);let k=n.get(R[X]).__webglTexture;s.framebufferTexture2D(s.DRAW_FRAMEBUFFER,s.COLOR_ATTACHMENT0,s.TEXTURE_2D,k,0)}s.blitFramebuffer(0,0,J,de,0,0,J,de,ce,s.NEAREST),c===!0&&(ue.length=0,ue.push(s.COLOR_ATTACHMENT0+X),U.depthBuffer&&U.storeMultisampledDepthBuffer===!1&&ue.push(Se),s.invalidateFramebuffer(s.READ_FRAMEBUFFER,ue))}if(t.bindFramebuffer(s.READ_FRAMEBUFFER,null),t.bindFramebuffer(s.DRAW_FRAMEBUFFER,null),re)for(let X=0;X<R.length;X++){t.bindFramebuffer(s.FRAMEBUFFER,Ae.__webglMultisampledFramebuffer),s.framebufferRenderbuffer(s.FRAMEBUFFER,s.COLOR_ATTACHMENT0+X,s.RENDERBUFFER,Ae.__webglColorRenderbuffer[X]);let k=n.get(R[X]).__webglTexture;t.bindFramebuffer(s.FRAMEBUFFER,Ae.__webglFramebuffer),s.framebufferTexture2D(s.DRAW_FRAMEBUFFER,s.COLOR_ATTACHMENT0+X,s.TEXTURE_2D,k,0)}t.bindFramebuffer(s.DRAW_FRAMEBUFFER,Ae.__webglMultisampledFramebuffer)}else if(U.depthBuffer&&U.storeMultisampledDepthBuffer===!1&&c){let R=U.stencilBuffer?s.DEPTH_STENCIL_ATTACHMENT:s.DEPTH_ATTACHMENT;s.invalidateFramebuffer(s.DRAW_FRAMEBUFFER,[R])}}}function Me(U){return Math.min(i.maxSamples,U.samples)}function oe(U){let R=n.get(U);return U.samples>0&&e.has("WEBGL_multisampled_render_to_texture")===!0&&R.__useRenderToTexture!==!1}function He(U){let R=a.render.frame;u.get(U)!==R&&(u.set(U,R),U.update())}function xe(U,R){let J=U.colorSpace,de=U.format,ce=U.type;return U.isCompressedTexture===!0||U.isVideoTexture===!0||J!==Cn&&J!==Mi&&(ht.getTransfer(J)===Tt?(de!==bn||ce!==gn)&&Je("WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):nt("WebGLTextures: Unsupported texture color space:",J)),R}function De(U){return typeof HTMLImageElement<"u"&&U instanceof HTMLImageElement?(l.width=U.naturalWidth||U.width,l.height=U.naturalHeight||U.height):typeof VideoFrame<"u"&&U instanceof VideoFrame?(l.width=U.displayWidth,l.height=U.displayHeight):(l.width=U.width,l.height=U.height),l}this.allocateTextureUnit=Te,this.resetTextureUnits=Z,this.getTextureUnits=Q,this.setTextureUnits=fe,this.setTexture2D=me,this.setTexture2DArray=Ee,this.setTexture3D=ze,this.setTextureCube=ye,this.rebindTextures=P,this.setupRenderTarget=W,this.updateRenderTargetMipmap=L,this.updateMultisampleRenderTarget=pe,this.setupDepthRenderbuffer=st,this.setupFrameBufferTexture=we,this.useMultisampledRTT=oe,this.dispose=z}function _y(s,e){function t(n,i=Mi){let r,a=ht.getTransfer(i);if(n===gn)return s.UNSIGNED_BYTE;if(n===$c)return s.UNSIGNED_SHORT_4_4_4_4;if(n===Zc)return s.UNSIGNED_SHORT_5_5_5_1;if(n===Dh)return s.UNSIGNED_INT_5_9_9_9_REV;if(n===Fh)return s.UNSIGNED_INT_10F_11F_11F_REV;if(n===Lh)return s.BYTE;if(n===Ih)return s.SHORT;if(n===na)return s.UNSIGNED_SHORT;if(n===Jc)return s.INT;if(n===_i)return s.UNSIGNED_INT;if(n===jn)return s.FLOAT;if(n===Ln)return s.HALF_FLOAT;if(n===Nh)return s.ALPHA;if(n===kh)return s.RGB;if(n===bn)return s.RGBA;if(n===Yi)return s.DEPTH_COMPONENT;if(n===yi)return s.DEPTH_STENCIL;if(n===Qc)return s.RED;if(n===el)return s.RED_INTEGER;if(n===Cs)return s.RG;if(n===tl)return s.RG_INTEGER;if(n===nl)return s.RGBA_INTEGER;if(n===po||n===mo||n===go||n===bo)if(a===Tt)if(r=e.get("WEBGL_compressed_texture_s3tc_srgb"),r!==null){if(n===po)return r.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(n===mo)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(n===go)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(n===bo)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(r=e.get("WEBGL_compressed_texture_s3tc"),r!==null){if(n===po)return r.COMPRESSED_RGB_S3TC_DXT1_EXT;if(n===mo)return r.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(n===go)return r.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(n===bo)return r.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(n===il||n===sl||n===rl||n===al)if(r=e.get("WEBGL_compressed_texture_pvrtc"),r!==null){if(n===il)return r.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(n===sl)return r.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(n===rl)return r.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(n===al)return r.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(n===ol||n===cl||n===ll||n===ul||n===hl||n===xo||n===dl)if(r=e.get("WEBGL_compressed_texture_etc"),r!==null){if(n===ol||n===cl)return a===Tt?r.COMPRESSED_SRGB8_ETC2:r.COMPRESSED_RGB8_ETC2;if(n===ll)return a===Tt?r.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:r.COMPRESSED_RGBA8_ETC2_EAC;if(n===ul)return r.COMPRESSED_R11_EAC;if(n===hl)return r.COMPRESSED_SIGNED_R11_EAC;if(n===xo)return r.COMPRESSED_RG11_EAC;if(n===dl)return r.COMPRESSED_SIGNED_RG11_EAC}else return null;if(n===fl||n===pl||n===ml||n===gl||n===bl||n===xl||n===vl||n===_l||n===yl||n===Ml||n===Sl||n===wl||n===El||n===Tl)if(r=e.get("WEBGL_compressed_texture_astc"),r!==null){if(n===fl)return a===Tt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:r.COMPRESSED_RGBA_ASTC_4x4_KHR;if(n===pl)return a===Tt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:r.COMPRESSED_RGBA_ASTC_5x4_KHR;if(n===ml)return a===Tt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:r.COMPRESSED_RGBA_ASTC_5x5_KHR;if(n===gl)return a===Tt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:r.COMPRESSED_RGBA_ASTC_6x5_KHR;if(n===bl)return a===Tt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:r.COMPRESSED_RGBA_ASTC_6x6_KHR;if(n===xl)return a===Tt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:r.COMPRESSED_RGBA_ASTC_8x5_KHR;if(n===vl)return a===Tt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:r.COMPRESSED_RGBA_ASTC_8x6_KHR;if(n===_l)return a===Tt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:r.COMPRESSED_RGBA_ASTC_8x8_KHR;if(n===yl)return a===Tt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:r.COMPRESSED_RGBA_ASTC_10x5_KHR;if(n===Ml)return a===Tt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:r.COMPRESSED_RGBA_ASTC_10x6_KHR;if(n===Sl)return a===Tt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:r.COMPRESSED_RGBA_ASTC_10x8_KHR;if(n===wl)return a===Tt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:r.COMPRESSED_RGBA_ASTC_10x10_KHR;if(n===El)return a===Tt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:r.COMPRESSED_RGBA_ASTC_12x10_KHR;if(n===Tl)return a===Tt?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:r.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(n===Al||n===Rl||n===Cl)if(r=e.get("EXT_texture_compression_bptc"),r!==null){if(n===Al)return a===Tt?r.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:r.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(n===Rl)return r.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(n===Cl)return r.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(n===Pl||n===Ll||n===vo||n===Il)if(r=e.get("EXT_texture_compression_rgtc"),r!==null){if(n===Pl)return r.COMPRESSED_RED_RGTC1_EXT;if(n===Ll)return r.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(n===vo)return r.COMPRESSED_RED_GREEN_RGTC2_EXT;if(n===Il)return r.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return n===ss?s.UNSIGNED_INT_24_8:s[n]!==void 0?s[n]:null}return{convert:t}}var yy=`
void main() {

	gl_Position = vec4( position, 1.0 );

}`,My=`
uniform sampler2DArray depthColor;
uniform float depthWidth;
uniform float depthHeight;

void main() {

	vec2 coord = vec2( gl_FragCoord.x / depthWidth, gl_FragCoord.y / depthHeight );

	if ( coord.x >= 1.0 ) {

		gl_FragDepth = texture( depthColor, vec3( coord.x - 1.0, coord.y, 1 ) ).r;

	} else {

		gl_FragDepth = texture( depthColor, vec3( coord.x, coord.y, 0 ) ).r;

	}

}`,ld=class{constructor(){this.texture=null,this.mesh=null,this.depthNear=0,this.depthFar=0}init(e,t){if(this.texture===null){let n=new Ka(e.texture);(e.depthNear!==t.depthNear||e.depthFar!==t.depthFar)&&(this.depthNear=e.depthNear,this.depthFar=e.depthFar),this.texture=n}}getMesh(e){if(this.texture!==null&&this.mesh===null){let t=e.cameras[0].viewport,n=new fn({vertexShader:yy,fragmentShader:My,uniforms:{depthColor:{value:this.texture},depthWidth:{value:t.z},depthHeight:{value:t.w}}});this.mesh=new bt(new vi(20,20),n)}return this.mesh}reset(){this.texture=null,this.mesh=null}getDepthTexture(){return this.texture}},ud=class extends mi{constructor(e,t){super();let n=this,i=null,r=1,a=null,o="local-floor",c=1,l=null,u=null,h=null,d=null,f=null,p=null,v=typeof XRWebGLBinding<"u",g=new ld,m={},_=t.getContextAttributes(),w=null,M=null,C=[],S=[],x=new _e,y=null,E=null,b=new Zt;b.viewport=new tt;let A=new Zt;A.viewport=new tt;let D=[b,A],B=new Wc,I=null,z=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(ne){let me=C[ne];return me===void 0&&(me=new Or,C[ne]=me),me.getTargetRaySpace()},this.getControllerGrip=function(ne){let me=C[ne];return me===void 0&&(me=new Or,C[ne]=me),me.getGripSpace()},this.getHand=function(ne){let me=C[ne];return me===void 0&&(me=new Or,C[ne]=me),me.getHandSpace()};function V(ne){let me=S.indexOf(ne.inputSource);if(me===-1)return;let Ee=C[me];Ee!==void 0&&(Ee.update(ne.inputSource,ne.frame,l||a),Ee.dispatchEvent({type:ne.type,data:ne.inputSource}))}function O(){i.removeEventListener("select",V),i.removeEventListener("selectstart",V),i.removeEventListener("selectend",V),i.removeEventListener("squeeze",V),i.removeEventListener("squeezestart",V),i.removeEventListener("squeezeend",V),i.removeEventListener("end",O),i.removeEventListener("inputsourceschange",Y);for(let ne=0;ne<C.length;ne++){let me=S[ne];me!==null&&(S[ne]=null,C[ne].disconnect(me))}I=null,z=null,g.reset();for(let ne in m)delete m[ne];if(e.setRenderTarget(w),f=null,d=null,h=null,i=null,M=null,Te.stop(),n.isPresenting=!1,e.setPixelRatio(y),e.setSize(x.width,x.height,!1),E!==null){let ne=E.camera;ne.fov=E.fov,ne.zoom=E.zoom,ne.updateProjectionMatrix(),E=null}n.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(ne){r=ne,n.isPresenting===!0&&Je("WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(ne){o=ne,n.isPresenting===!0&&Je("WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return l||a},this.setReferenceSpace=function(ne){l=ne},this.getBaseLayer=function(){return d!==null?d:f},this.getBinding=function(){return h===null&&v&&(h=new XRWebGLBinding(i,t)),h},this.getFrame=function(){return p},this.getSession=function(){return i},this.setSession=async function(ne){if(i=ne,i!==null){if(w=e.getRenderTarget(),i.addEventListener("select",V),i.addEventListener("selectstart",V),i.addEventListener("selectend",V),i.addEventListener("squeeze",V),i.addEventListener("squeezestart",V),i.addEventListener("squeezeend",V),i.addEventListener("end",O),i.addEventListener("inputsourceschange",Y),_.xrCompatible!==!0&&await t.makeXRCompatible(),y=e.getPixelRatio(),e.getSize(x),v&&"createProjectionLayer"in XRWebGLBinding.prototype){let Ee=null,ze=null,ye=null;_.depth&&(ye=_.stencil?t.DEPTH24_STENCIL8:t.DEPTH_COMPONENT24,Ee=_.stencil?yi:Yi,ze=_.stencil?ss:_i);let Ie={colorFormat:t.RGBA8,depthFormat:ye,scaleFactor:r};h=this.getBinding(),d=h.createProjectionLayer(Ie),i.updateRenderState({layers:[d]}),e.setPixelRatio(1),e.setSize(d.textureWidth,d.textureHeight,!1),M=new qt(d.textureWidth,d.textureHeight,{format:bn,type:gn,depthTexture:new xi(d.textureWidth,d.textureHeight,ze,void 0,void 0,void 0,void 0,void 0,void 0,Ee),stencilBuffer:_.stencil,colorSpace:e.outputColorSpace,samples:_.antialias?4:0,resolveDepthBuffer:d.ignoreDepthValues===!1,resolveStencilBuffer:d.ignoreDepthValues===!1,storeMultisampledDepthBuffer:d.ignoreDepthValues===!1,storeMultisampledStencilBuffer:d.ignoreDepthValues===!1})}else{let Ee={antialias:_.antialias,alpha:!0,depth:_.depth,stencil:_.stencil,framebufferScaleFactor:r};f=new XRWebGLLayer(i,t,Ee),i.updateRenderState({baseLayer:f}),e.setPixelRatio(1),e.setSize(f.framebufferWidth,f.framebufferHeight,!1),M=new qt(f.framebufferWidth,f.framebufferHeight,{format:bn,type:gn,colorSpace:e.outputColorSpace,stencilBuffer:_.stencil,resolveDepthBuffer:f.ignoreDepthValues===!1,resolveStencilBuffer:f.ignoreDepthValues===!1,storeMultisampledDepthBuffer:f.ignoreDepthValues===!1,storeMultisampledStencilBuffer:f.ignoreDepthValues===!1})}M.isXRRenderTarget=!0,this.setFoveation(c),l=null,a=await i.requestReferenceSpace(o),Te.setContext(i),Te.start(),n.isPresenting=!0,n.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(i!==null)return i.environmentBlendMode},this.getDepthTexture=function(){return g.getDepthTexture()};function Y(ne){for(let me=0;me<ne.removed.length;me++){let Ee=ne.removed[me],ze=S.indexOf(Ee);ze>=0&&(S[ze]=null,C[ze].disconnect(Ee))}for(let me=0;me<ne.added.length;me++){let Ee=ne.added[me],ze=S.indexOf(Ee);if(ze===-1){for(let Ie=0;Ie<C.length;Ie++)if(Ie>=S.length){S.push(Ee),ze=Ie;break}else if(S[Ie]===null){S[Ie]=Ee,ze=Ie;break}if(ze===-1)break}let ye=C[ze];ye&&ye.connect(Ee)}}function K(ne,me){me===null?ne.matrixWorld.copy(ne.matrix):ne.matrixWorld.multiplyMatrices(me.matrixWorld,ne.matrix),ne.matrixWorldInverse.copy(ne.matrixWorld).invert()}this.updateCamera=function(ne){if(i===null)return;let me=ne.near,Ee=ne.far;g.texture!==null&&(g.depthNear>0&&(me=g.depthNear),g.depthFar>0&&(Ee=g.depthFar)),B.near=A.near=b.near=me,B.far=A.far=b.far=Ee,(I!==B.near||z!==B.far)&&(i.updateRenderState({depthNear:B.near,depthFar:B.far}),I=B.near,z=B.far),B.layers.mask=ne.layers.mask|6,b.layers.mask=B.layers.mask&-5,A.layers.mask=B.layers.mask&-3;let ze=ne.parent,ye=B.cameras;K(B,ze);for(let Ie=0;Ie<ye.length;Ie++)K(ye[Ie],ze);B.projectionMatrix.copy(b.projectionMatrix),B.projectionMatrixInverse.copy(b.projectionMatrixInverse),E===null&&ne.isPerspectiveCamera&&(E={camera:ne,fov:ne.fov,zoom:ne.zoom}),Z(ne,B,ze)};function Z(ne,me,Ee){Ee===null?ne.matrix.copy(me.matrixWorld):(ne.matrix.copy(Ee.matrixWorld),ne.matrix.invert(),ne.matrix.multiply(me.matrixWorld)),ne.matrix.decompose(ne.position,ne.quaternion,ne.scale),ne.updateMatrixWorld(!0),ne.projectionMatrix.copy(me.projectionMatrix),ne.projectionMatrixInverse.copy(me.projectionMatrixInverse),ne.isPerspectiveCamera&&(ne.fov=Ys*2*Math.atan(1/ne.projectionMatrix.elements[5]),ne.zoom=1)}this.getCamera=function(){return B},this.getFoveation=function(){if(!(d===null&&f===null))return c},this.setFoveation=function(ne){c=ne,d!==null&&(d.fixedFoveation=ne),f!==null&&f.fixedFoveation!==void 0&&(f.fixedFoveation=ne)},this.hasDepthSensing=function(){return g.texture!==null},this.getDepthSensingMesh=function(){return g.getMesh(B)},this.getCameraTexture=function(ne){return m[ne]};let Q=null;function fe(ne,me){if(u=me.getViewerPose(l||a),p=me,u!==null){let Ee=u.views;f!==null&&(e.setRenderTargetFramebuffer(M,f.framebuffer),e.setRenderTarget(M));let ze=!1;Ee.length!==B.cameras.length&&(B.cameras.length=0,ze=!0);for(let Ge=0;Ge<Ee.length;Ge++){let it=Ee[Ge],Re=null;if(f!==null)Re=f.getViewport(it);else{let he=h.getViewSubImage(d,it);Re=he.viewport,Ge===0&&(e.setRenderTargetTextures(M,he.colorTexture,he.depthStencilTexture),e.setRenderTarget(M))}let ie=D[Ge];ie===void 0&&(ie=new Zt,ie.layers.enable(Ge),ie.viewport=new tt,D[Ge]=ie),ie.matrix.fromArray(it.transform.matrix),ie.matrix.decompose(ie.position,ie.quaternion,ie.scale),ie.projectionMatrix.fromArray(it.projectionMatrix),ie.projectionMatrixInverse.copy(ie.projectionMatrix).invert(),ie.viewport.set(Re.x,Re.y,Re.width,Re.height),Ge===0&&(B.matrix.copy(ie.matrix),B.matrix.decompose(B.position,B.quaternion,B.scale)),ze===!0&&B.cameras.push(ie)}let ye=i.enabledFeatures;if(ye&&ye.includes("depth-sensing")&&i.depthUsage=="gpu-optimized"&&v){h=n.getBinding();let Ge=h.getDepthInformation(Ee[0]);Ge&&Ge.isValid&&Ge.texture&&g.init(Ge,i.renderState)}if(ye&&ye.includes("camera-access")&&v){e.state.unbindTexture(),h=n.getBinding();for(let Ge=0;Ge<Ee.length;Ge++){let it=Ee[Ge].camera;if(it){let Re=m[it];Re||(Re=new Ka,m[it]=Re);let ie=h.getCameraImage(it);Re.sourceTexture=ie}}}}for(let Ee=0;Ee<C.length;Ee++){let ze=S[Ee],ye=C[Ee];ze!==null&&ye!==void 0&&ye.update(ze,me,l||a)}Q&&Q(ne,me),me.detectedPlanes&&n.dispatchEvent({type:"planesdetected",data:me}),p=null}let Te=new zm;Te.setAnimationLoop(fe),this.setAnimationLoop=function(ne){Q=ne},this.dispose=function(){}}},Sy=new $e,Jm=new rt;Jm.set(-1,0,0,0,1,0,0,0,1);function wy(s,e){function t(g,m){g.matrixAutoUpdate===!0&&g.updateMatrix(),m.value.copy(g.matrix)}function n(g,m){m.color.getRGB(g.fogColor.value,$h(s)),m.isFog?(g.fogNear.value=m.near,g.fogFar.value=m.far):m.isFogExp2&&(g.fogDensity.value=m.density)}function i(g,m,_,w,M){m.isNodeMaterial?m.uniformsNeedUpdate=!1:m.isMeshBasicMaterial?r(g,m):m.isMeshLambertMaterial?(r(g,m),m.envMap&&(g.envMapIntensity.value=m.envMapIntensity)):m.isMeshToonMaterial?(r(g,m),h(g,m)):m.isMeshPhongMaterial?(r(g,m),u(g,m),m.envMap&&(g.envMapIntensity.value=m.envMapIntensity)):m.isMeshStandardMaterial?(r(g,m),d(g,m),m.isMeshPhysicalMaterial&&f(g,m,M)):m.isMeshMatcapMaterial?(r(g,m),p(g,m)):m.isMeshDepthMaterial?r(g,m):m.isMeshDistanceMaterial?(r(g,m),v(g,m)):m.isMeshNormalMaterial?r(g,m):m.isLineBasicMaterial?(a(g,m),m.isLineDashedMaterial&&o(g,m)):m.isPointsMaterial?c(g,m,_,w):m.isSpriteMaterial?l(g,m):m.isShadowMaterial?(g.color.value.copy(m.color),g.opacity.value=m.opacity):m.isShaderMaterial&&(m.uniformsNeedUpdate=!1)}function r(g,m){g.opacity.value=m.opacity,m.color&&g.diffuse.value.copy(m.color),m.emissive&&g.emissive.value.copy(m.emissive).multiplyScalar(m.emissiveIntensity),m.map&&(g.map.value=m.map,t(m.map,g.mapTransform)),m.alphaMap&&(g.alphaMap.value=m.alphaMap,t(m.alphaMap,g.alphaMapTransform)),m.bumpMap&&(g.bumpMap.value=m.bumpMap,t(m.bumpMap,g.bumpMapTransform),g.bumpScale.value=m.bumpScale,m.side===Qt&&(g.bumpScale.value*=-1)),m.normalMap&&(g.normalMap.value=m.normalMap,t(m.normalMap,g.normalMapTransform),g.normalScale.value.copy(m.normalScale),m.side===Qt&&g.normalScale.value.negate()),m.displacementMap&&(g.displacementMap.value=m.displacementMap,t(m.displacementMap,g.displacementMapTransform),g.displacementScale.value=m.displacementScale,g.displacementBias.value=m.displacementBias),m.emissiveMap&&(g.emissiveMap.value=m.emissiveMap,t(m.emissiveMap,g.emissiveMapTransform)),m.specularMap&&(g.specularMap.value=m.specularMap,t(m.specularMap,g.specularMapTransform)),m.alphaTest>0&&(g.alphaTest.value=m.alphaTest);let _=e.get(m),w=_.envMap,M=_.envMapRotation;w&&(g.envMap.value=w,g.envMapRotation.value.setFromMatrix4(Sy.makeRotationFromEuler(M)).transpose(),w.isCubeTexture&&w.isRenderTargetTexture===!1&&g.envMapRotation.value.premultiply(Jm),g.reflectivity.value=m.reflectivity,g.ior.value=m.ior,g.refractionRatio.value=m.refractionRatio),m.lightMap&&(g.lightMap.value=m.lightMap,g.lightMapIntensity.value=m.lightMapIntensity,t(m.lightMap,g.lightMapTransform)),m.aoMap&&(g.aoMap.value=m.aoMap,g.aoMapIntensity.value=m.aoMapIntensity,t(m.aoMap,g.aoMapTransform))}function a(g,m){g.diffuse.value.copy(m.color),g.opacity.value=m.opacity,m.map&&(g.map.value=m.map,t(m.map,g.mapTransform))}function o(g,m){g.dashSize.value=m.dashSize,g.totalSize.value=m.dashSize+m.gapSize,g.scale.value=m.scale}function c(g,m,_,w){g.diffuse.value.copy(m.color),g.opacity.value=m.opacity,g.size.value=m.size*_,g.scale.value=w*.5,m.map&&(g.map.value=m.map,t(m.map,g.uvTransform)),m.alphaMap&&(g.alphaMap.value=m.alphaMap,t(m.alphaMap,g.alphaMapTransform)),m.alphaTest>0&&(g.alphaTest.value=m.alphaTest)}function l(g,m){g.diffuse.value.copy(m.color),g.opacity.value=m.opacity,g.rotation.value=m.rotation,m.map&&(g.map.value=m.map,t(m.map,g.mapTransform)),m.alphaMap&&(g.alphaMap.value=m.alphaMap,t(m.alphaMap,g.alphaMapTransform)),m.alphaTest>0&&(g.alphaTest.value=m.alphaTest)}function u(g,m){g.specular.value.copy(m.specular),g.shininess.value=Math.max(m.shininess,1e-4)}function h(g,m){m.gradientMap&&(g.gradientMap.value=m.gradientMap)}function d(g,m){g.metalness.value=m.metalness,m.metalnessMap&&(g.metalnessMap.value=m.metalnessMap,t(m.metalnessMap,g.metalnessMapTransform)),g.roughness.value=m.roughness,m.roughnessMap&&(g.roughnessMap.value=m.roughnessMap,t(m.roughnessMap,g.roughnessMapTransform)),m.envMap&&(g.envMapIntensity.value=m.envMapIntensity)}function f(g,m,_){g.ior.value=m.ior,m.diffuseRoughness>0&&(g.diffuseRoughness.value=m.diffuseRoughness,m.diffuseRoughnessMap&&(g.diffuseRoughnessMap.value=m.diffuseRoughnessMap,t(m.diffuseRoughnessMap,g.diffuseRoughnessMapTransform))),m.sheen>0&&(g.sheenColor.value.copy(m.sheenColor).multiplyScalar(m.sheen),g.sheenRoughness.value=m.sheenRoughness,m.sheenColorMap&&(g.sheenColorMap.value=m.sheenColorMap,t(m.sheenColorMap,g.sheenColorMapTransform)),m.sheenRoughnessMap&&(g.sheenRoughnessMap.value=m.sheenRoughnessMap,t(m.sheenRoughnessMap,g.sheenRoughnessMapTransform))),m.clearcoat>0&&(g.clearcoat.value=m.clearcoat,g.clearcoatRoughness.value=m.clearcoatRoughness,m.clearcoatMap&&(g.clearcoatMap.value=m.clearcoatMap,t(m.clearcoatMap,g.clearcoatMapTransform)),m.clearcoatRoughnessMap&&(g.clearcoatRoughnessMap.value=m.clearcoatRoughnessMap,t(m.clearcoatRoughnessMap,g.clearcoatRoughnessMapTransform)),m.clearcoatNormalMap&&(g.clearcoatNormalMap.value=m.clearcoatNormalMap,t(m.clearcoatNormalMap,g.clearcoatNormalMapTransform),g.clearcoatNormalScale.value.copy(m.clearcoatNormalScale),m.side===Qt&&g.clearcoatNormalScale.value.negate())),m.dispersion>0&&(g.dispersion.value=m.dispersion),m.retroreflectivity>0&&(g.retroreflectivity.value=m.retroreflectivity),m.iridescence>0&&(g.iridescence.value=m.iridescence,g.iridescenceIOR.value=m.iridescenceIOR,g.iridescenceThicknessMinimum.value=m.iridescenceThicknessMinimum,g.iridescenceThicknessMaximum.value=m.iridescenceThicknessMaximum,m.iridescenceMap&&(g.iridescenceMap.value=m.iridescenceMap,t(m.iridescenceMap,g.iridescenceMapTransform)),m.iridescenceThicknessMap&&(g.iridescenceThicknessMap.value=m.iridescenceThicknessMap,t(m.iridescenceThicknessMap,g.iridescenceThicknessMapTransform))),m.transmission>0&&(g.transmission.value=m.transmission,g.transmissionSamplerMap.value=_.texture,g.transmissionSamplerSize.value.set(_.width,_.height),m.transmissionMap&&(g.transmissionMap.value=m.transmissionMap,t(m.transmissionMap,g.transmissionMapTransform)),g.thickness.value=m.thickness,m.thicknessMap&&(g.thicknessMap.value=m.thicknessMap,t(m.thicknessMap,g.thicknessMapTransform)),g.attenuationDistance.value=m.attenuationDistance,g.attenuationColor.value.copy(m.attenuationColor)),m.anisotropy>0&&(g.anisotropyVector.value.set(m.anisotropy*Math.cos(m.anisotropyRotation),m.anisotropy*Math.sin(m.anisotropyRotation)),m.anisotropyMap&&(g.anisotropyMap.value=m.anisotropyMap,t(m.anisotropyMap,g.anisotropyMapTransform))),g.specularIntensity.value=m.specularIntensity,g.specularColor.value.copy(m.specularColor),m.specularColorMap&&(g.specularColorMap.value=m.specularColorMap,t(m.specularColorMap,g.specularColorMapTransform)),m.specularIntensityMap&&(g.specularIntensityMap.value=m.specularIntensityMap,t(m.specularIntensityMap,g.specularIntensityMapTransform))}function p(g,m){m.matcap&&(g.matcap.value=m.matcap)}function v(g,m){let _=e.get(m).light;g.referencePosition.value.setFromMatrixPosition(_.matrixWorld),g.nearDistance.value=_.shadow.camera.near,g.farDistance.value=_.shadow.camera.far}return{refreshFogUniforms:n,refreshMaterialUniforms:i}}function Ey(s,e,t,n){let i={},r={};function a(_,w){let M=w.program;n.uniformBlockBinding(_,M,i[_.id])}function o(_,w){let M=i[_.id];M===void 0&&(p(_),M=c(_),i[_.id]=M,_.addEventListener("dispose",g));let C=w.program;n.updateUBOMapping(_,C);let S=e.render.frame;r[_.id]!==S&&(l(_),r[_.id]=S)}function c(_){let w=s.createBuffer(),M=_.__size,C=_.usage;return s.bindBuffer(s.UNIFORM_BUFFER,w),s.bufferData(s.UNIFORM_BUFFER,M,C),s.bindBuffer(s.UNIFORM_BUFFER,null),w}function l(_){let w=i[_.id],M=_.uniforms,C=_.__cache;s.bindBuffer(s.UNIFORM_BUFFER,w);for(let S=0,x=M.length;S<x;S++){let y=M[S];if(Array.isArray(y))for(let E=0,b=y.length;E<b;E++)u(y[E],S,E,C);else u(y,S,0,C)}s.bindBuffer(s.UNIFORM_BUFFER,null)}function u(_,w,M,C){if(d(_,w,M,C)===!0){let S=_.__offset,x=_.value;if(Array.isArray(x)){let y=0;for(let E=0;E<x.length;E++){let b=x[E],A=v(b,!0);h(b,_.__data,y),y+=A.storage/Float32Array.BYTES_PER_ELEMENT}}else h(x,_.__data,0);s.bufferSubData(s.UNIFORM_BUFFER,S,_.__data)}}function h(_,w,M){typeof _=="number"||typeof _=="boolean"?w[M]=_:_.isMatrix3?(w[M]=_.elements[0],w[M+1]=_.elements[1],w[M+2]=_.elements[2],w[M+3]=0,w[M+4]=_.elements[3],w[M+5]=_.elements[4],w[M+6]=_.elements[5],w[M+7]=0,w[M+8]=_.elements[6],w[M+9]=_.elements[7],w[M+10]=_.elements[8],w[M+11]=0):ArrayBuffer.isView(_)?w.set(_.subarray(0,w.length-M),M):_.toArray(w,M)}function d(_,w,M,C){let S=_.value,x=w+"_"+M;if(Array.isArray(S)){C[x]===void 0&&(C[x]=[]);let y=C[x],E=!1;for(let b=0;b<S.length;b++)f(S[b],y,b)===!0&&(E=!0);return E}return f(S,C,x)}function f(_,w,M){if(w[M]===void 0)return typeof _=="number"||typeof _=="boolean"?w[M]=_:ArrayBuffer.isView(_)?w[M]=_.slice():w[M]=_.clone(),!0;{let C=w[M];if(typeof _=="number"||typeof _=="boolean"){if(C!==_)return w[M]=_,!0}else{if(ArrayBuffer.isView(_))return!0;if(C.equals(_)===!1)return C.copy(_),!0}}return!1}function p(_){let w=_.uniforms,M=0,C=16;for(let x=0,y=w.length;x<y;x++){let E=Array.isArray(w[x])?w[x]:[w[x]];for(let b=0,A=E.length;b<A;b++){let D=E[b],B=Array.isArray(D.value)?D.value:[D.value],I=Array.isArray(w[x])||Array.isArray(D.value),z=M;for(let O=0,Y=B.length;O<Y;O++){let K=B[O],Z=v(K,I),Q=M%C,fe=Q%Z.boundary,Te=Q+fe;M+=fe,Te!==0&&C-Te<Z.storage&&(M+=C-Te),O===0&&(z=M),M+=Z.storage}let V=D.type==="int"?Int32Array:D.type==="uint"?Uint32Array:Float32Array;D.__data=new V((M-z)/Float32Array.BYTES_PER_ELEMENT),D.__offset=z}}let S=M%C;return S>0&&(M+=C-S),_.__size=M,_.__cache={},this}function v(_,w){let M={boundary:0,storage:0};return typeof _=="number"||typeof _=="boolean"?(M.boundary=4,M.storage=4):_.isVector2?(M.boundary=8,M.storage=8):_.isVector3||_.isColor?(M.boundary=16,M.storage=12):_.isVector4?(M.boundary=16,M.storage=16):_.isMatrix3?(M.boundary=16,M.storage=48):_.isMatrix4?(M.boundary=16,M.storage=64):_.isTexture?Je("WebGLRenderer: Texture samplers can not be part of an uniforms group."):ArrayBuffer.isView(_)?(M.boundary=16,M.storage=_.byteLength):Je("WebGLRenderer: Unsupported uniform value type.",_),w===!0&&(M.boundary=16,M.storage=Math.ceil(M.storage/16)*16),M}function g(_){let w=_.target;w.removeEventListener("dispose",g),s.deleteBuffer(i[w.id]),delete i[w.id],delete r[w.id]}function m(){for(let _ in i)s.deleteBuffer(i[_]);i={},r={}}return{bind:a,update:o,dispose:m}}var Ty=new Uint16Array([12469,15057,12620,14925,13266,14620,13807,14376,14323,13990,14545,13625,14713,13328,14840,12882,14931,12528,14996,12233,15039,11829,15066,11525,15080,11295,15085,10976,15082,10705,15073,10495,13880,14564,13898,14542,13977,14430,14158,14124,14393,13732,14556,13410,14702,12996,14814,12596,14891,12291,14937,11834,14957,11489,14958,11194,14943,10803,14921,10506,14893,10278,14858,9960,14484,14039,14487,14025,14499,13941,14524,13740,14574,13468,14654,13106,14743,12678,14818,12344,14867,11893,14889,11509,14893,11180,14881,10751,14852,10428,14812,10128,14765,9754,14712,9466,14764,13480,14764,13475,14766,13440,14766,13347,14769,13070,14786,12713,14816,12387,14844,11957,14860,11549,14868,11215,14855,10751,14825,10403,14782,10044,14729,9651,14666,9352,14599,9029,14967,12835,14966,12831,14963,12804,14954,12723,14936,12564,14917,12347,14900,11958,14886,11569,14878,11247,14859,10765,14828,10401,14784,10011,14727,9600,14660,9289,14586,8893,14508,8533,15111,12234,15110,12234,15104,12216,15092,12156,15067,12010,15028,11776,14981,11500,14942,11205,14902,10752,14861,10393,14812,9991,14752,9570,14682,9252,14603,8808,14519,8445,14431,8145,15209,11449,15208,11451,15202,11451,15190,11438,15163,11384,15117,11274,15055,10979,14994,10648,14932,10343,14871,9936,14803,9532,14729,9218,14645,8742,14556,8381,14461,8020,14365,7603,15273,10603,15272,10607,15267,10619,15256,10631,15231,10614,15182,10535,15118,10389,15042,10167,14963,9787,14883,9447,14800,9115,14710,8665,14615,8318,14514,7911,14411,7507,14279,7198,15314,9675,15313,9683,15309,9712,15298,9759,15277,9797,15229,9773,15166,9668,15084,9487,14995,9274,14898,8910,14800,8539,14697,8234,14590,7790,14479,7409,14367,7067,14178,6621,15337,8619,15337,8631,15333,8677,15325,8769,15305,8871,15264,8940,15202,8909,15119,8775,15022,8565,14916,8328,14804,8009,14688,7614,14569,7287,14448,6888,14321,6483,14088,6171,15350,7402,15350,7419,15347,7480,15340,7613,15322,7804,15287,7973,15229,8057,15148,8012,15046,7846,14933,7611,14810,7357,14682,7069,14552,6656,14421,6316,14251,5948,14007,5528,15356,5942,15356,5977,15353,6119,15348,6294,15332,6551,15302,6824,15249,7044,15171,7122,15070,7050,14949,6861,14818,6611,14679,6349,14538,6067,14398,5651,14189,5311,13935,4958,15359,4123,15359,4153,15356,4296,15353,4646,15338,5160,15311,5508,15263,5829,15188,6042,15088,6094,14966,6001,14826,5796,14678,5543,14527,5287,14377,4985,14133,4586,13869,4257,15360,1563,15360,1642,15358,2076,15354,2636,15341,3350,15317,4019,15273,4429,15203,4732,15105,4911,14981,4932,14836,4818,14679,4621,14517,4386,14359,4156,14083,3795,13808,3437,15360,122,15360,137,15358,285,15355,636,15344,1274,15322,2177,15281,2765,15215,3223,15120,3451,14995,3569,14846,3567,14681,3466,14511,3305,14344,3121,14037,2800,13753,2467,15360,0,15360,1,15359,21,15355,89,15346,253,15325,479,15287,796,15225,1148,15133,1492,15008,1749,14856,1882,14685,1886,14506,1783,14324,1608,13996,1398,13702,1183]),Di=null;function Ay(){return Di===null&&(Di=new gi(Ty,16,16,Cs,Ln),Di.name="DFG_LUT",Di.minFilter=Ut,Di.magFilter=Ut,Di.wrapS=$n,Di.wrapT=$n,Di.generateMipmaps=!1,Di.needsUpdate=!0),Di}var Hl=class{constructor(e={}){let{canvas:t=om(),context:n=null,depth:i=!0,stencil:r=!1,alpha:a=!1,antialias:o=!1,premultipliedAlpha:c=!0,preserveDrawingBuffer:l=!1,powerPreference:u="default",failIfMajorPerformanceCaveat:h=!1,reversedDepthBuffer:d=!1,outputBufferType:f=gn}=e;this.isWebGLRenderer=!0;let p;if(n!==null){if(typeof WebGLRenderingContext<"u"&&n instanceof WebGLRenderingContext)throw new Error("THREE.WebGLRenderer: WebGL 1 is not supported since r163.");p=n.getContextAttributes().alpha}else p=a;let v=f,g=new Set([nl,tl,el]),m=new Set([gn,_i,na,ss,$c,Zc]),_=new Uint32Array(4),w=new Int32Array(4),M={textures:[],min:[],max:[],resolution:[]},C=null,S=null,x=[],y=[],E=null;this.domElement=t,this.debug={checkShaderErrors:!0,diagnostics:{keywords:!1},onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this.toneMapping=ii,this.toneMappingExposure=1,this.transmissionResolutionScale=1;let b=this,A=!1,D=null,B=null,I=null,z=null;this._outputColorSpace=jt;let V=0,O=0,Y=null,K=-1,Z=null,Q=new tt,fe=new tt,Te=null,ne=new Ve(0),me=0,Ee=t.width,ze=t.height,ye=1,Ie=null,yt=null,Ge=new tt(0,0,Ee,ze),it=new tt(0,0,Ee,ze),Re=!1,ie=new Pi,he=new Ac,ge=!1,Ce=!1,we=new $e,Ze=new q,Ue=new tt,st={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0},P=!1;function W(){return Y===null?ye:1}let L=n;function ue(F,j){return t.getContext(F,j)}let pe,Me,oe,He,xe,De,U,R,J,de,ce,Se,Ae,re,N,X,k,H,G,$,ae,le,Oe;try{let F={alpha:!0,depth:i,stencil:r,antialias:o,premultipliedAlpha:c,preserveDrawingBuffer:l,powerPreference:u,failIfMajorPerformanceCaveat:h};if("setAttribute"in t&&t.setAttribute("data-engine",`three.js r${"187"}`),t.addEventListener("webglcontextlost",Ye,!1),t.addEventListener("webglcontextrestored",ut,!1),t.addEventListener("webglcontextcreationerror",Ne,!1),L===null){let j="webgl2";if(L=ue(j,F),L===null)throw ue(j)?new Error("THREE.WebGLRenderer: Error creating WebGL context with your selected attributes."):new Error("THREE.WebGLRenderer: Error creating WebGL context.")}ct()}catch(F){throw t.removeEventListener("webglcontextlost",Ye,!1),t.removeEventListener("webglcontextrestored",ut,!1),t.removeEventListener("webglcontextcreationerror",Ne,!1),nt("WebGLRenderer: "+F.message),F}function ct(){pe=new O1(L),pe.init(),ae=new _y(L,pe),Me=new A1(L,pe,e,ae),oe=new xy(L,pe),Me.reversedDepthBuffer&&d&&oe.buffers.depth.setReversed(!0),B=L.createFramebuffer(),I=L.createFramebuffer(),z=L.createFramebuffer(),He=new G1(L),xe=new sy,De=new vy(L,pe,oe,xe,Me,ae,He),U=new U1(b),R=new Vb(L),le=new E1(L,R),J=new B1(L,R,He,le),de=new V1(L,J,R,le,He),H=new H1(L,Me,De),N=new R1(xe),ce=new iy(b,U,pe,Me,le,N),Se=new wy(b,xe),Ae=new ay,re=new dy(pe),k=new w1(b,U,oe,de,p,c),X=new by(b,de,Me),Oe=new Ey(L,He,Me,oe),G=new T1(L,pe,He),$=new z1(L,pe,He),He.programs=ce.programs,b.capabilities=Me,b.extensions=pe,b.properties=xe,b.renderLists=Ae,b.shadowMap=X,b.state=oe,b.info=He}v!==gn&&(E=new q1(v,t.width,t.height,o,i,r));let ve=new ud(b,L);this.xr=ve,this.getContext=function(){return L},this.getContextAttributes=function(){return L.getContextAttributes()},this.forceContextLoss=function(){let F=pe.get("WEBGL_lose_context");F&&F.loseContext()},this.forceContextRestore=function(){let F=pe.get("WEBGL_lose_context");F&&F.restoreContext()},this.getPixelRatio=function(){return ye},this.setPixelRatio=function(F){F!==void 0&&(ye=F,this.setSize(Ee,ze,!1))},this.getSize=function(F){return F.set(Ee,ze)},this.setSize=function(F,j,se=!0){if(ve.isPresenting){Je("WebGLRenderer: Can't change size while VR device is presenting.");return}Ee=F,ze=j,t.width=Math.floor(F*ye),t.height=Math.floor(j*ye),se===!0&&(t.style.width=F+"px",t.style.height=j+"px"),E!==null&&E.setSize(t.width,t.height),this.setViewport(0,0,F,j)},this.getDrawingBufferSize=function(F){return F.set(Ee*ye,ze*ye).floor()},this.setDrawingBufferSize=function(F,j,se){Ee=F,ze=j,ye=se,t.width=Math.floor(F*se),t.height=Math.floor(j*se),this.setViewport(0,0,F,j)},this.setEffects=function(F){if(v===gn){nt("WebGLRenderer: setEffects() requires outputBufferType set to HalfFloatType or FloatType.");return}if(F){for(let j=0;j<F.length;j++)if(F[j].isOutputPass===!0){Je("WebGLRenderer: OutputPass is not needed in setEffects(). Tone mapping and color space conversion are applied automatically.");break}}E.setEffects(F||[])},this.getCurrentViewport=function(F){return F.copy(Q)},this.getViewport=function(F){return F.copy(Ge)},this.setViewport=function(F,j,se,ee){F.isVector4?Ge.set(F.x,F.y,F.z,F.w):Ge.set(F,j,se,ee),oe.viewport(Q.copy(Ge).multiplyScalar(W()).round())},this.getScissor=function(F){return F.copy(it)},this.setScissor=function(F,j,se,ee){F.isVector4?it.set(F.x,F.y,F.z,F.w):it.set(F,j,se,ee),oe.scissor(fe.copy(it).multiplyScalar(W()).round())},this.getScissorTest=function(){return Re},this.setScissorTest=function(F){oe.setScissorTest(Re=F)},this.setOpaqueSort=function(F){Ie=F},this.setTransparentSort=function(F){yt=F},this.getClearColor=function(F){return F.copy(k.getClearColor())},this.setClearColor=function(){k.setClearColor(...arguments)},this.getClearAlpha=function(){return k.getClearAlpha()},this.setClearAlpha=function(){k.setClearAlpha(...arguments)},this.clear=function(F=!0,j=!0,se=!0){let ee=0;if(F){let te=!1;if(Y!==null){let Le=Y.texture.format;te=g.has(Le)}if(te){let Le=Y.texture.type,We=m.has(Le),Pe=k.getClearColor(),Be=k.getClearAlpha(),Ke=Pe.r,at=Pe.g,xt=Pe.b;We?(_[0]=Ke,_[1]=at,_[2]=xt,_[3]=Be,L.clearBufferuiv(L.COLOR,0,_)):(w[0]=Ke,w[1]=at,w[2]=xt,w[3]=Be,L.clearBufferiv(L.COLOR,0,w))}else ee|=L.COLOR_BUFFER_BIT}j&&(ee|=L.DEPTH_BUFFER_BIT,this.state.buffers.depth.setMask(!0)),se&&(ee|=L.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),ee!==0&&L.clear(ee)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.setNodesHandler=function(F){F.setRenderer(this),D=F},this.dispose=function(){t.removeEventListener("webglcontextlost",Ye,!1),t.removeEventListener("webglcontextrestored",ut,!1),t.removeEventListener("webglcontextcreationerror",Ne,!1),k.dispose(),Ae.dispose(),re.dispose(),De.dispose(),xe.dispose(),U.dispose(),de.dispose(),J.dispose(),le.dispose(),Oe.dispose(),ce.dispose(),ve.dispose(),ve.removeEventListener("sessionstart",wf),ve.removeEventListener("sessionend",Ef),Us.stop()};function Ye(F){F.preventDefault(),Oa("WebGLRenderer: Context Lost."),A=!0}function ut(){Oa("WebGLRenderer: Context Restored."),A=!1;let F=He.autoReset,j=X.enabled,se=X.autoUpdate,ee=X.needsUpdate,te=X.type;ct(),He.autoReset=F,X.enabled=j,X.autoUpdate=se,X.needsUpdate=ee,X.type=te}function Ne(F){nt("WebGLRenderer: A WebGL context could not be created. Reason: ",F.statusMessage)}function Ct(F){let j=F.target;j.removeEventListener("dispose",Ct),on(j)}function on(F){ms(F),xe.remove(F)}function ms(F){let j=xe.get(F).programs;j!==void 0&&(j.forEach(function(se){ce.releaseProgram(se)}),F.isShaderMaterial&&ce.releaseShaderCache(F))}this.renderBufferDirect=function(F,j,se,ee,te,Le){j===null&&(j=st);let We=te.isMesh&&te.matrixWorld.determinantAffine()<0,Pe=c0(F,j,se,ee,te);oe.setMaterial(ee,We);let Be=se.index,Ke=1;if(ee.wireframe===!0){if(Be=J.getWireframeAttribute(se),Be===void 0)return;Ke=2}let at=se.drawRange,xt=se.attributes.position,qe=at.start*Ke,vt=(at.start+at.count)*Ke;Le!==null&&(qe=Math.max(qe,Le.start*Ke),vt=Math.min(vt,(Le.start+Le.count)*Ke)),Be!==null?(qe=Math.max(qe,0),vt=Math.min(vt,Be.count)):xt!=null&&(qe=Math.max(qe,0),vt=Math.min(vt,xt.count));let Jt=vt-qe;if(Jt<0||Jt===1/0)return;le.setup(te,ee,Pe,se,Be);let Nt,Dt=G;if(Be!==null&&(Nt=R.get(Be),Dt=$,Dt.setIndex(Nt)),te.isMesh)ee.wireframe===!0?(oe.setLineWidth(ee.wireframeLinewidth*W()),Dt.setMode(L.LINES)):Dt.setMode(L.TRIANGLES);else if(te.isLine){let xn=ee.linewidth;xn===void 0&&(xn=1),oe.setLineWidth(xn*W()),te.isLineSegments?Dt.setMode(L.LINES):te.isLineLoop?Dt.setMode(L.LINE_LOOP):Dt.setMode(L.LINE_STRIP)}else te.isPoints?Dt.setMode(L.POINTS):te.isSprite&&Dt.setMode(L.TRIANGLES);if(te.isBatchedMesh)if(pe.get("WEBGL_multi_draw"))Dt.renderMultiDraw(te._multiDrawStarts,te._multiDrawCounts,te._multiDrawCount);else{let xn=te._multiDrawStarts,Xe=te._multiDrawCounts,Tn=te._multiDrawCount,Et=Be?R.get(Be).bytesPerElement:1,Os=xe.get(ee).currentProgram.getUniforms();for(let vn=0;vn<Tn;vn++)Os.setValue(L,"_gl_DrawID",vn),Dt.render(xn[vn]/Et,Xe[vn])}else if(te.isInstancedMesh)Dt.renderInstances(qe,Jt,te.count);else if(se.isInstancedBufferGeometry){let xn=se._maxInstanceCount!==void 0?se._maxInstanceCount:1/0,Xe=Math.min(se.instanceCount,xn);Dt.renderInstances(qe,Jt,Xe)}else Dt.render(qe,Jt)};function Sf(F,j,se,ee){D!==null&&F.isNodeMaterial&&D.setObject(ee,F),ge===!0&&N.setState(F,se,!1),F.transparent===!0&&F.side===en&&F.forceSinglePass===!1?(F.side=Qt,F.needsUpdate=!0,ya(F,j,ee),F.side=On,F.needsUpdate=!0,ya(F,j,ee),F.side=en):ya(F,j,ee)}this.compile=function(F,j,se=null){se===null&&(se=F),D!==null&&D.renderStart(F,j,se),S=re.get(se),S.init(j),y.push(S),se.traverseVisible(function(te){te.isLight&&te.layers.test(j.layers)&&(S.pushLight(te),te.castShadow&&S.pushShadow(te))}),F!==se&&F.traverseVisible(function(te){te.isLight&&te.layers.test(j.layers)&&(S.pushLight(te),te.castShadow&&S.pushShadow(te))}),S.setupLights(),D!==null&&D.updateLights(S.state.lightsArray),Ce=this.localClippingEnabled,ge=N.init(this.clippingPlanes,Ce),ge===!0&&N.setGlobalState(this.clippingPlanes,j),D!==null&&X.render(S.state.shadowsArray,se,j);let ee=new Set;return F.traverse(function(te){if(!(te.isMesh||te.isPoints||te.isLine||te.isSprite))return;let Le=te.material;if(Le)if(Array.isArray(Le))for(let We=0;We<Le.length;We++){let Pe=Le[We];Sf(Pe,se,j,te),ee.add(Pe)}else Sf(Le,se,j,te),ee.add(Le)}),S=y.pop(),D!==null&&D.renderEnd(),ee},this.compileAsync=function(F,j,se=null){let ee=this.compile(F,j,se);return new Promise(te=>{function Le(){if(ee.forEach(function(We){let Be=xe.get(We).currentProgram;(Be===void 0||Be.isReady())&&ee.delete(We)}),ee.size===0){te(F);return}setTimeout(Le,10)}pe.get("KHR_parallel_shader_compile")!==null?Le():setTimeout(Le,10)})};let Au=null;function a0(F){Au&&Au(F)}function wf(){Us.stop()}function Ef(){Us.start()}let Us=new zm;Us.setAnimationLoop(a0),typeof self<"u"&&Us.setContext(self),this.setAnimationLoop=function(F){Au=F,ve.setAnimationLoop(F),F===null?Us.stop():Us.start()},ve.addEventListener("sessionstart",wf),ve.addEventListener("sessionend",Ef),this.render=function(F,j){if(j!==void 0&&j.isCamera!==!0){nt("WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(A===!0)return;D!==null&&D.renderStart(F,j);let se=ve.enabled===!0&&ve.isPresenting===!0,ee=E!==null&&(Y===null||se)&&E.begin(b,Y);if(F.matrixWorldAutoUpdate===!0&&F.updateMatrixWorld(),j.parent===null&&j.matrixWorldAutoUpdate===!0&&j.updateMatrixWorld(),ve.enabled===!0&&ve.isPresenting===!0&&(E===null||E.isCompositing()===!1)&&(ve.cameraAutoUpdate===!0&&ve.updateCamera(j),j=ve.getCamera()),F.isScene===!0&&F.onBeforeRender(b,F,j,Y),S=re.get(F,y.length),S.init(j),S.state.textureUnits=De.getTextureUnits(),y.push(S),we.multiplyMatrices(j.projectionMatrix,j.matrixWorldInverse),j.isArrayCamera?he.setFromArrayCamera(j):ie.setFromProjectionMatrix(we,Zn,j.reversedDepth),Ce=this.localClippingEnabled,ge=N.init(this.clippingPlanes,Ce),C=Ae.get(F,x.length),C.init(),x.push(C),this.info.render.frame++,ve.enabled===!0&&ve.isPresenting===!0){let We=b.xr.getDepthSensingMesh();We!==null&&Ru(We,j,-1/0,b.sortObjects)}Ru(F,j,0,b.sortObjects),C.finish(),D!==null&&D.updateLights(S.state.lightsArray),b.sortObjects===!0&&C.sort(Ie,yt),P=ve.enabled===!1||ve.isPresenting===!1||ve.hasDepthSensing()===!1,P&&k.addToRenderList(C,F),this.info.autoReset===!0&&this.info.reset(),ge===!0&&N.beginShadows();let te=S.state.shadowsArray;if(X.render(te,F,j),ge===!0&&N.endShadows(),(ee&&E.hasRenderPass())===!1){let We=C.opaque,Pe=C.transmissive;if(S.setupLights(),j.isArrayCamera){let Be=j.cameras;if(Pe.length>0)for(let Ke=0,at=Be.length;Ke<at;Ke++){let xt=Be[Ke];Af(We,Pe,F,xt)}P&&k.render(F);for(let Ke=0,at=Be.length;Ke<at;Ke++){let xt=Be[Ke];Tf(C,F,xt,xt.viewport)}}else Pe.length>0&&Af(We,Pe,F,j),P&&k.render(F),Tf(C,F,j)}Y!==null&&O===0&&(De.updateMultisampleRenderTarget(Y),De.updateRenderTargetMipmap(Y)),ee&&E.end(b),F.isScene===!0&&F.onAfterRender(b,F,j),le.resetDefaultState(),K=-1,Z=null,y.pop(),y.length>0?(S=y[y.length-1],De.setTextureUnits(S.state.textureUnits),ge===!0&&N.setGlobalState(b.clippingPlanes,S.state.camera)):S=null,x.pop(),x.length>0?C=x[x.length-1]:C=null,D!==null&&D.renderEnd()};function Ru(F,j,se,ee){if(F.visible===!1)return;if(F.layers.test(j.layers)){if(F.isGroup)se=F.renderOrder;else if(F.isLOD)F.autoUpdate===!0&&F.update(j);else if(F.isLight)S.pushLight(F),F.castShadow&&S.pushShadow(F);else if(F.isSprite){let We=j.isArrayCamera?he:ie;if(!F.frustumCulled||F.intersectsFrustum(We)){ee&&Ue.setFromMatrixPosition(F.matrixWorld).applyMatrix4(we);let Pe=de.update(F),Be=F.material;Be.visible&&C.push(F,Pe,Be,se,Ue.z,null,j)}}else if(F.isMesh||F.isLine||F.isPoints){let We=j.isArrayCamera?he:ie;if(!F.frustumCulled||F.intersectsFrustum(We)){let Pe=de.update(F),Be=F.material;if(ee&&(F.boundingSphere!==void 0?(F.boundingSphere===null&&F.computeBoundingSphere(),Ue.copy(F.boundingSphere.center)):(Pe.boundingSphere===null&&Pe.computeBoundingSphere(),Ue.copy(Pe.boundingSphere.center)),Ue.applyMatrix4(F.matrixWorld).applyMatrix4(we)),Array.isArray(Be)){let Ke=Pe.groups;for(let at=0,xt=Ke.length;at<xt;at++){let qe=Ke[at],vt=Be[qe.materialIndex];vt&&vt.visible&&C.push(F,Pe,vt,se,Ue.z,qe,j)}}else Be.visible&&C.push(F,Pe,Be,se,Ue.z,null,j)}}}let Le=F.children;for(let We=0,Pe=Le.length;We<Pe;We++)Ru(Le[We],j,se,ee)}function Tf(F,j,se,ee){let{opaque:te,transmissive:Le,transparent:We}=F;S.setupLightsView(se),ge===!0&&N.setGlobalState(b.clippingPlanes,se),ee&&oe.viewport(Q.copy(ee)),te.length>0&&Go(te,j,se),Le.length>0&&Go(Le,j,se),We.length>0&&Go(We,j,se),oe.buffers.depth.setTest(!0),oe.buffers.depth.setMask(!0),oe.buffers.color.setMask(!0),oe.setPolygonOffset(!1)}function Af(F,j,se,ee){if((se.isScene===!0?se.overrideMaterial:null)!==null)return;if(S.state.transmissionRenderTarget[ee.id]===void 0){let qe=pe.has("EXT_color_buffer_half_float")||pe.has("EXT_color_buffer_float");S.state.transmissionRenderTarget[ee.id]=new qt(1,1,{generateMipmaps:!0,type:qe?Ln:gn,minFilter:Mn,samples:Math.max(4,Me.samples),stencilBuffer:r,resolveDepthBuffer:!1,resolveStencilBuffer:!1,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,colorSpace:ht.workingColorSpace})}let Le=S.state.transmissionRenderTarget[ee.id],We=ee.viewport||Q;Le.setSize(We.z*b.transmissionResolutionScale,We.w*b.transmissionResolutionScale);let Pe=b.getRenderTarget(),Be=b.getActiveCubeFace(),Ke=b.getActiveMipmapLevel();b.setRenderTarget(Le),b.getClearColor(ne),me=b.getClearAlpha(),me<1&&b.setClearColor(16777215,.5),b.clear(),P&&k.render(se);let at=b.toneMapping;b.toneMapping=ii;let xt=ee.viewport;if(ee.viewport!==void 0&&(ee.viewport=void 0),S.setupLightsView(ee),ge===!0&&N.setGlobalState(b.clippingPlanes,ee),Go(F,se,ee),De.updateMultisampleRenderTarget(Le),De.updateRenderTargetMipmap(Le),pe.has("WEBGL_multisampled_render_to_texture")===!1){let qe=!1;for(let vt=0,Jt=j.length;vt<Jt;vt++){let Nt=j[vt],{object:Dt,geometry:xn,material:Xe,group:Tn}=Nt;if(Xe.side===en&&Dt.layers.test(ee.layers)){let Et=Xe.side;Xe.side=Qt,Xe.needsUpdate=!0,Rf(Dt,se,ee,xn,Xe,Tn),Xe.side=Et,Xe.needsUpdate=!0,qe=!0}}qe===!0&&(De.updateMultisampleRenderTarget(Le),De.updateRenderTargetMipmap(Le))}b.setRenderTarget(Pe,Be,Ke),b.setClearColor(ne,me),xt!==void 0&&(ee.viewport=xt),b.toneMapping=at}function Go(F,j,se){let ee=j.isScene===!0?j.overrideMaterial:null;for(let te=0,Le=F.length;te<Le;te++){let We=F[te],{object:Pe,geometry:Be,group:Ke}=We,at=We.material;at.allowOverride===!0&&ee!==null&&(at=ee),Pe.layers.test(se.layers)&&Rf(Pe,j,se,Be,at,Ke)}}function Rf(F,j,se,ee,te,Le){D!==null&&te.isNodeMaterial&&D.setObject(F,te),F.onBeforeRender(b,j,se,ee,te,Le),F.modelViewMatrix.multiplyMatrices(se.matrixWorldInverse,F.matrixWorld),F.normalMatrix.getNormalMatrix(F.modelViewMatrix),te.onBeforeRender(b,j,se,ee,F,Le),te.transparent===!0&&te.side===en&&te.forceSinglePass===!1?(te.side=Qt,te.needsUpdate=!0,b.renderBufferDirect(se,j,ee,te,F,Le),te.side=On,te.needsUpdate=!0,b.renderBufferDirect(se,j,ee,te,F,Le),te.side=en):b.renderBufferDirect(se,j,ee,te,F,Le),F.onAfterRender(b,j,se,ee,te,Le)}function Cf(F){let j=0;for(let se of F)se.texture!==null&&j++;return j}function ya(F,j,se){j.isScene!==!0&&(j=st);let ee=xe.get(F),te=S.state.lights,Le=S.state.shadowsArray,We=te.state.version,Pe=ce.getParameters(F,te.state,Le,j,se,S.state.lightProbeGridArray),Be=ce.getProgramCacheKey(Pe),Ke=ee.programs;ee.environment=F.isMeshStandardMaterial||F.isMeshLambertMaterial||F.isMeshPhongMaterial?j.environment:null,ee.fog=j.fog;let at=F.isMeshStandardMaterial||F.isMeshLambertMaterial&&!F.envMap||F.isMeshPhongMaterial&&!F.envMap;ee.envMap=U.get(F.envMap||ee.environment,at),ee.envMapRotation=ee.environment!==null&&F.envMap===null?j.environmentRotation:F.envMapRotation,Ke===void 0&&(F.addEventListener("dispose",Ct),Ke=new Map,ee.programs=Ke,ee.programVariants=new Map);let xt=Ke.get(Be);if(xt!==void 0){if(ee.currentProgram===xt&&ee.lightsStateVersion===We)return Lf(F,Pe),xt}else Pe.uniforms=ce.getUniforms(F),D!==null&&F.isNodeMaterial&&D.build(F,se,Pe),F.onBeforeCompile(Pe,b),xt=ce.acquireProgram(Pe,Be),Ke.set(Be,xt),ee.uniforms=Pe.uniforms;let qe=ee.uniforms;return(!F.isShaderMaterial&&!F.isRawShaderMaterial||F.clipping===!0)&&(qe.clippingPlanes=N.uniform),Lf(F,Pe),ee.needsLights=u0(F),ee.lightsStateVersion=We,ee.needsLights&&(qe.ambientLightColor.value=te.state.ambient,qe.lightProbe.value=te.state.probe,qe.sunLights.value=te.state.sun,qe.sunLightShadows.value=te.state.sunShadow,qe.directionalLights.value=te.state.directional,qe.directionalLightShadows.value=te.state.directionalShadow,qe.spotLights.value=te.state.spot,qe.spotLightShadows.value=te.state.spotShadow,qe.rectAreaLights.value=te.state.rectArea,qe.ltc_1.value=te.state.rectAreaLTC1,qe.ltc_2.value=te.state.rectAreaLTC2,qe.pointLights.value=te.state.point,qe.pointLightShadows.value=te.state.pointShadow,qe.hemisphereLights.value=te.state.hemi,qe.sunShadowMatrix.value=te.state.sunShadowMatrix,qe.sunShadowCascade.value=te.state.sunShadowCascade,qe.directionalShadowMatrix.value=te.state.directionalShadowMatrix,qe.spotLightMatrix.value=te.state.spotLightMatrix,qe.spotLightMap.value=te.state.spotLightMap,qe.pointShadowMatrix.value=te.state.pointShadowMatrix),ee.numLightProbeGrids=Cf(S.state.lightProbeGridArray),ee.currentProgram=xt,ee.uniformsList=null,xt}function o0(F,j,se,ee,te){let Le=xe.get(F),We=Le.currentProgram.id+","+ee+","+te,Pe=Le.programVariants.get(We);return Pe===void 0?(Pe=ya(F,j,se),Le.programVariants.set(We,Pe)):(Le.currentProgram=Pe,Le.uniformsList=null,Le.outputColorSpace=ee,Le.toneMapping=te),Pe}function Pf(F){if(F.uniformsList===null){let j=F.currentProgram.getUniforms();F.uniformsList=ra.seqWithValue(j.seq,F.uniforms)}return F.uniformsList}function Lf(F,j){let se=xe.get(F);se.outputColorSpace=j.outputColorSpace,se.batching=j.batching,se.batchingColor=j.batchingColor,se.instancing=j.instancing,se.instancingColor=j.instancingColor,se.instancingMorph=j.instancingMorph,se.skinning=j.skinning,se.morphTargets=j.morphTargets,se.morphNormals=j.morphNormals,se.morphColors=j.morphColors,se.morphTargetsCount=j.morphTargetsCount,se.numClippingPlanes=j.numClippingPlanes,se.numIntersection=j.numClipIntersection,se.vertexAlphas=j.vertexAlphas,se.vertexTangents=j.vertexTangents,se.toneMapping=j.toneMapping}function c0(F,j,se,ee,te){j.isScene!==!0&&(j=st),De.resetTextureUnits();let Le=j.fog,We=ee.isMeshStandardMaterial||ee.isMeshLambertMaterial||ee.isMeshPhongMaterial?j.environment:null,Pe=Y===null?b.outputColorSpace:Y.isXRRenderTarget===!0?Y.texture.colorSpace:ht.workingColorSpace,Be=ee.isMeshStandardMaterial||ee.isMeshLambertMaterial&&!ee.envMap||ee.isMeshPhongMaterial&&!ee.envMap,Ke=U.get(ee.envMap||We,Be),at=ee.vertexColors===!0&&!!se.attributes.color&&se.attributes.color.itemSize===4,xt=!!se.attributes.tangent&&(!!ee.normalMap||ee.anisotropy>0),qe=!!se.morphAttributes.position,vt=!!se.morphAttributes.normal,Jt=!!se.morphAttributes.color,Nt=ii;ee.toneMapped&&(Y===null||Y.isXRRenderTarget===!0)&&(Nt=b.toneMapping);let Dt=se.morphAttributes.position||se.morphAttributes.normal||se.morphAttributes.color,xn=Dt!==void 0?Dt.length:0,Xe=xe.get(ee),Tn=S.state.lights;if(ge===!0&&(Ce===!0||F!==Z)){let Gt=F===Z&&ee.id===K;N.setState(ee,F,Gt)}let Et=!1,Os=!1;ee.version===Xe.__version?Xe.needsLights&&Xe.lightsStateVersion!==Tn.state.version||te.isBatchedMesh&&Xe.batching===!1||!te.isBatchedMesh&&Xe.batching===!0||te.isBatchedMesh&&Xe.batchingColor===!0&&te._colorsTexture===null||te.isBatchedMesh&&Xe.batchingColor===!1&&te._colorsTexture!==null||te.isInstancedMesh&&Xe.instancing===!1||!te.isInstancedMesh&&Xe.instancing===!0||te.isSkinnedMesh&&Xe.skinning===!1||!te.isSkinnedMesh&&Xe.skinning===!0||te.isInstancedMesh&&Xe.instancingColor===!0&&te.instanceColor===null||te.isInstancedMesh&&Xe.instancingColor===!1&&te.instanceColor!==null||te.isInstancedMesh&&Xe.instancingMorph===!0&&te.morphTexture===null||te.isInstancedMesh&&Xe.instancingMorph===!1&&te.morphTexture!==null||Xe.envMap!==Ke||ee.fog===!0&&Xe.fog!==Le||Xe.numClippingPlanes!==void 0&&(Xe.numClippingPlanes!==N.numPlanes||Xe.numIntersection!==N.numIntersection)||Xe.vertexAlphas!==at||Xe.vertexTangents!==xt||Xe.morphTargets!==qe||Xe.morphNormals!==vt||Xe.morphColors!==Jt||Xe.morphTargetsCount!==xn||Xe.numLightProbeGrids!==Cf(S.state.lightProbeGridArray)?Et=!0:(Xe.outputColorSpace!==Pe||Xe.toneMapping!==Nt)&&(Os=!0):(Et=!0,Xe.__version=ee.version);let vn=Xe.currentProgram;(Et===!0||Os===!0)&&(vn=Os===!0?o0(ee,j,te,Pe,Nt):ya(ee,j,te),D&&ee.isNodeMaterial&&D.onUpdateProgram(ee,vn,Xe));let Ho=!1,gs=!1,Bs=!1,wt=vn.getUniforms(),dn=Xe.uniforms;if(oe.useProgram(vn.program)&&(Ho=!0,gs=!0,Bs=!0),ee.id!==K&&(K=ee.id,gs=!0),Ho||Z!==F){oe.buffers.depth.getReversed()&&F.reversedDepth!==!0&&(F._reversedDepth=!0,F.updateProjectionMatrix()),wt.setValue(L,"projectionMatrix",F.projectionMatrix),wt.setValue(L,"viewMatrix",F.matrixWorldInverse);let cn=wt.map.cameraPosition;cn!==void 0&&cn.setValue(L,Ze.setFromMatrixPosition(F.matrixWorld)),Me.logarithmicDepthBuffer&&wt.setValue(L,"logDepthBufFC",2/(Math.log(F.far+1)/Math.LN2)),(ee.isMeshPhongMaterial||ee.isMeshToonMaterial||ee.isMeshLambertMaterial||ee.isMeshBasicMaterial||ee.isMeshStandardMaterial||ee.isShaderMaterial)&&wt.setValue(L,"isOrthographic",F.isOrthographicCamera===!0),Z!==F&&(Z=F,gs=!0,Bs=!0)}if(Xe.needsLights&&(Tn.state.sunShadowMap.length>0&&wt.setValue(L,"sunShadowMap",Tn.state.sunShadowMap,De),Tn.state.directionalShadowMap.length>0&&wt.setValue(L,"directionalShadowMap",Tn.state.directionalShadowMap,De),Tn.state.spotShadowMap.length>0&&wt.setValue(L,"spotShadowMap",Tn.state.spotShadowMap,De),Tn.state.pointShadowMap.length>0&&wt.setValue(L,"pointShadowMap",Tn.state.pointShadowMap,De)),te.isSkinnedMesh){wt.setOptional(L,te,"bindMatrix"),wt.setOptional(L,te,"bindMatrixInverse");let Gt=te.skeleton;Gt&&(Gt.boneTexture===null&&Gt.computeBoneTexture(),wt.setValue(L,"boneTexture",Gt.boneTexture,De))}te.isBatchedMesh&&(wt.setOptional(L,te,"batchingTexture"),wt.setValue(L,"batchingTexture",te._matricesTexture,De),wt.setOptional(L,te,"batchingIdTexture"),wt.setValue(L,"batchingIdTexture",te._indirectTexture,De),wt.setOptional(L,te,"batchingColorTexture"),te._colorsTexture!==null&&wt.setValue(L,"batchingColorTexture",te._colorsTexture,De));let hi=se.morphAttributes;if((hi.position!==void 0||hi.normal!==void 0||hi.color!==void 0)&&H.update(te,se,vn),(gs||Xe.receiveShadow!==te.receiveShadow)&&(Xe.receiveShadow=te.receiveShadow,wt.setValue(L,"receiveShadow",te.receiveShadow)),(ee.isMeshStandardMaterial||ee.isMeshLambertMaterial||ee.isMeshPhongMaterial)&&ee.envMap===null&&j.environment!==null&&(dn.envMapIntensity.value=j.environmentIntensity),dn.dfgLUT!==void 0&&(dn.dfgLUT.value=Ay()),gs){if(wt.setValue(L,"toneMappingExposure",b.toneMappingExposure),Xe.needsLights&&l0(dn,Bs),Le&&ee.fog===!0&&Se.refreshFogUniforms(dn,Le),Se.refreshMaterialUniforms(dn,ee,ye,ze,S.state.transmissionRenderTarget[F.id]),Xe.needsLights&&Xe.numLightProbeGrids>0){let Gt=M,cn=0;for(let Gi of S.state.lightProbeGridArray)Gi.texture!==null&&(Gt.textures[cn]=Gi.texture,Gt.min[cn]=Gi.boundingBox.min,Gt.max[cn]=Gi.boundingBox.max,Gt.resolution[cn]=Gi.resolution,cn++);for(let Gi in Gt)Gt[Gi].length=cn;dn.probesSH.value=Gt.textures,dn.probesMin.value=Gt.min,dn.probesMax.value=Gt.max,dn.probesResolution.value=Gt.resolution}ra.upload(L,Pf(Xe),dn,De)}if(ee.isShaderMaterial&&ee.uniformsNeedUpdate===!0&&(ra.upload(L,Pf(Xe),dn,De),ee.uniformsNeedUpdate=!1),ee.isSpriteMaterial&&wt.setValue(L,"center",te.center),wt.setValue(L,"modelViewMatrix",te.modelViewMatrix),wt.setValue(L,"normalMatrix",te.normalMatrix),wt.setValue(L,"modelMatrix",te.matrixWorld),ee.uniformsGroups!==void 0){let Gt=ee.uniformsGroups;for(let cn=0,Gi=Gt.length;cn<Gi;cn++){let Df=Gt[cn];Oe.update(Df,vn),Oe.bind(Df,vn)}}return vn}function l0(F,j){F.ambientLightColor.needsUpdate=j,F.lightProbe.needsUpdate=j,F.sunLights.needsUpdate=j,F.sunLightShadows.needsUpdate=j,F.directionalLights.needsUpdate=j,F.directionalLightShadows.needsUpdate=j,F.pointLights.needsUpdate=j,F.pointLightShadows.needsUpdate=j,F.spotLights.needsUpdate=j,F.spotLightShadows.needsUpdate=j,F.rectAreaLights.needsUpdate=j,F.hemisphereLights.needsUpdate=j}function u0(F){return F.isMeshLambertMaterial||F.isMeshToonMaterial||F.isMeshPhongMaterial||F.isMeshStandardMaterial||F.isShadowMaterial||F.isShaderMaterial&&F.lights===!0}this.getActiveCubeFace=function(){return V},this.getActiveMipmapLevel=function(){return O},this.getRenderTarget=function(){return Y},this.setRenderTargetTextures=function(F,j,se){let ee=xe.get(F);ee.__autoAllocateDepthBuffer=F.resolveDepthBuffer===!1,ee.__autoAllocateDepthBuffer===!1&&(ee.__useRenderToTexture=!1),xe.get(F.texture).__webglTexture=j,xe.get(F.depthTexture).__webglTexture=ee.__autoAllocateDepthBuffer?void 0:se,ee.__hasExternalTextures=!0},this.setRenderTargetFramebuffer=function(F,j){let se=xe.get(F);se.__webglFramebuffer=j,se.__useDefaultFramebuffer=j===void 0},this.setRenderTarget=function(F,j=0,se=0){Y=F,V=j,O=se;let ee=null,te=!1,Le=!1;if(F){let Pe=xe.get(F);if(Pe.__useDefaultFramebuffer!==void 0){oe.bindFramebuffer(L.FRAMEBUFFER,Pe.__webglFramebuffer),Q.copy(F.viewport),fe.copy(F.scissor),Te=F.scissorTest,oe.viewport(Q),oe.scissor(fe),oe.setScissorTest(Te),K=-1;return}else if(Pe.__webglFramebuffer===void 0)De.setupRenderTarget(F);else if(Pe.__hasExternalTextures)De.rebindTextures(F,xe.get(F.texture).__webglTexture,xe.get(F.depthTexture).__webglTexture);else if(F.depthBuffer){let at=F.depthTexture;if(Pe.__boundDepthTexture!==at){if(at!==null&&xe.has(at)&&(F.width!==at.image.width||F.height!==at.image.height))throw new Error("THREE.WebGLRenderer: Attached DepthTexture is initialized to the incorrect size.");De.setupDepthRenderbuffer(F)}}let Be=F.texture;(Be.isData3DTexture||Be.isDataArrayTexture||Be.isCompressedArrayTexture)&&(Le=!0);let Ke=xe.get(F).__webglFramebuffer;F.isWebGLCubeRenderTarget?(Array.isArray(Ke[j])?ee=Ke[j][se]:ee=Ke[j],te=!0):F.samples>0&&De.useMultisampledRTT(F)===!1?ee=xe.get(F).__webglMultisampledFramebuffer:Array.isArray(Ke)?ee=Ke[se]:ee=Ke,Q.copy(F.viewport),fe.copy(F.scissor),Te=F.scissorTest}else Q.copy(Ge).multiplyScalar(ye).floor(),fe.copy(it).multiplyScalar(ye).floor(),Te=Re;if(se!==0&&(ee=B),oe.bindFramebuffer(L.FRAMEBUFFER,ee)&&oe.drawBuffers(F,ee),oe.viewport(Q),oe.scissor(fe),oe.setScissorTest(Te),te){let Pe=xe.get(F.texture);L.framebufferTexture2D(L.FRAMEBUFFER,L.COLOR_ATTACHMENT0,L.TEXTURE_CUBE_MAP_POSITIVE_X+j,Pe.__webglTexture,se)}else if(Le){let Pe=j;for(let Be=0;Be<F.textures.length;Be++){let Ke=xe.get(F.textures[Be]);L.framebufferTextureLayer(L.FRAMEBUFFER,L.COLOR_ATTACHMENT0+Be,Ke.__webglTexture,se,Pe)}}else if(F!==null&&se!==0){let Pe=xe.get(F.texture);L.framebufferTexture2D(L.FRAMEBUFFER,L.COLOR_ATTACHMENT0,L.TEXTURE_2D,Pe.__webglTexture,se)}K=-1};function If(F){let j=xe.get(F);return(j.__readFormat!==F.format||j.__readType!==F.type)&&(j.__readFormat=F.format,j.__readType=F.type,j.__formatReadable=Me.textureFormatReadable(F.format),j.__typeReadable=Me.textureTypeReadable(F.type)),j}this.readRenderTargetPixels=function(F,j,se,ee,te,Le,We,Pe=0){if(!(F&&F.isWebGLRenderTarget)){nt("WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let Be=xe.get(F).__webglFramebuffer;if(F.isWebGLCubeRenderTarget&&We!==void 0&&(Be=Be[We],Array.isArray(Be)&&(Be=Be[0])),Be){oe.bindFramebuffer(L.FRAMEBUFFER,Be);try{let Ke=F.textures[Pe],at=Ke.format,xt=Ke.type;F.textures.length>1&&L.readBuffer(L.COLOR_ATTACHMENT0+Pe);let qe=If(Ke);if(qe.__formatReadable===!1){nt("WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}if(qe.__typeReadable===!1){nt("WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}j>=0&&j<=F.width-ee&&se>=0&&se<=F.height-te&&L.readPixels(j,se,ee,te,ae.convert(at),ae.convert(xt),Le)}finally{let Ke=Y!==null?xe.get(Y).__webglFramebuffer:null;oe.bindFramebuffer(L.FRAMEBUFFER,Ke)}}},this.readRenderTargetPixelsAsync=async function(F,j,se,ee,te,Le,We,Pe=0){if(!(F&&F.isWebGLRenderTarget))throw new Error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");let Be=xe.get(F).__webglFramebuffer;if(F.isWebGLCubeRenderTarget&&We!==void 0&&(Be=Be[We],Array.isArray(Be)&&(Be=Be[0])),Be)if(j>=0&&j<=F.width-ee&&se>=0&&se<=F.height-te){oe.bindFramebuffer(L.FRAMEBUFFER,Be);let Ke=F.textures[Pe],at=Ke.format,xt=Ke.type;F.textures.length>1&&L.readBuffer(L.COLOR_ATTACHMENT0+Pe);let qe=If(Ke);if(qe.__formatReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in RGBA or implementation defined format.");if(qe.__typeReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in UnsignedByteType or implementation defined type.");let vt=L.createBuffer();L.bindBuffer(L.PIXEL_PACK_BUFFER,vt),L.bufferData(L.PIXEL_PACK_BUFFER,Le.byteLength,L.STREAM_READ),L.readPixels(j,se,ee,te,ae.convert(at),ae.convert(xt),0),L.bindBuffer(L.PIXEL_PACK_BUFFER,null);let Jt=Y!==null?xe.get(Y).__webglFramebuffer:null;oe.bindFramebuffer(L.FRAMEBUFFER,Jt);let Nt=L.fenceSync(L.SYNC_GPU_COMMANDS_COMPLETE,0);return L.flush(),await lm(L,Nt,4),L.bindBuffer(L.PIXEL_PACK_BUFFER,vt),L.getBufferSubData(L.PIXEL_PACK_BUFFER,0,Le),L.bindBuffer(L.PIXEL_PACK_BUFFER,null),L.deleteBuffer(vt),L.deleteSync(Nt),Le}else throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: requested read bounds are out of range.")},this.copyFramebufferToTexture=function(F,j=null,se=0){let ee=Math.pow(2,-se),te=Math.floor(F.image.width*ee),Le=Math.floor(F.image.height*ee),We=j!==null?j.x:0,Pe=j!==null?j.y:0;De.setTexture2D(F,0),L.copyTexSubImage2D(L.TEXTURE_2D,se,0,0,We,Pe,te,Le),oe.unbindTexture()},this.copyTextureToTexture=function(F,j,se=null,ee=null,te=0,Le=0){let We,Pe,Be,Ke,at,xt,qe,vt,Jt,Nt=F.isCompressedTexture?F.mipmaps[Le]:F.image;if(se!==null)We=se.max.x-se.min.x,Pe=se.max.y-se.min.y,Be=se.isBox3?se.max.z-se.min.z:1,Ke=se.min.x,at=se.min.y,xt=se.isBox3?se.min.z:0;else{let wt=Math.pow(2,-te);We=Math.floor(Nt.width*wt),Pe=Math.floor(Nt.height*wt),F.isDataArrayTexture?Be=Nt.depth:F.isData3DTexture?Be=Math.floor(Nt.depth*wt):Be=1,Ke=0,at=0,xt=0}ee!==null?(qe=ee.x,vt=ee.y,Jt=ee.z):(qe=0,vt=0,Jt=0);let Dt=ae.convert(j.format),xn=ae.convert(j.type),Xe;j.isData3DTexture?(De.setTexture3D(j,0),Xe=L.TEXTURE_3D):j.isDataArrayTexture||j.isCompressedArrayTexture?(De.setTexture2DArray(j,0),Xe=L.TEXTURE_2D_ARRAY):(De.setTexture2D(j,0),Xe=L.TEXTURE_2D),oe.activeTexture(L.TEXTURE0),oe.pixelStorei(L.UNPACK_FLIP_Y_WEBGL,j.flipY),oe.pixelStorei(L.UNPACK_PREMULTIPLY_ALPHA_WEBGL,j.premultiplyAlpha),oe.pixelStorei(L.UNPACK_ALIGNMENT,j.unpackAlignment);let Tn=oe.getParameter(L.UNPACK_ROW_LENGTH),Et=oe.getParameter(L.UNPACK_IMAGE_HEIGHT),Os=oe.getParameter(L.UNPACK_SKIP_PIXELS),vn=oe.getParameter(L.UNPACK_SKIP_ROWS),Ho=oe.getParameter(L.UNPACK_SKIP_IMAGES);oe.pixelStorei(L.UNPACK_ROW_LENGTH,Nt.width),oe.pixelStorei(L.UNPACK_IMAGE_HEIGHT,Nt.height),oe.pixelStorei(L.UNPACK_SKIP_PIXELS,Ke),oe.pixelStorei(L.UNPACK_SKIP_ROWS,at),oe.pixelStorei(L.UNPACK_SKIP_IMAGES,xt);let gs=F.isDataArrayTexture||F.isData3DTexture,Bs=j.isDataArrayTexture||j.isData3DTexture;if(F.isDepthTexture){let wt=xe.get(F),dn=xe.get(j),hi=xe.get(wt.__renderTarget),Gt=xe.get(dn.__renderTarget);oe.bindFramebuffer(L.READ_FRAMEBUFFER,hi.__webglFramebuffer),oe.bindFramebuffer(L.DRAW_FRAMEBUFFER,Gt.__webglFramebuffer);for(let cn=0;cn<Be;cn++)gs&&(L.framebufferTextureLayer(L.READ_FRAMEBUFFER,L.COLOR_ATTACHMENT0,xe.get(F).__webglTexture,te,xt+cn),L.framebufferTextureLayer(L.DRAW_FRAMEBUFFER,L.COLOR_ATTACHMENT0,xe.get(j).__webglTexture,Le,Jt+cn)),L.blitFramebuffer(Ke,at,Ke+We,at+Pe,qe,vt,qe+We,vt+Pe,L.DEPTH_BUFFER_BIT,L.NEAREST);oe.bindFramebuffer(L.READ_FRAMEBUFFER,null),oe.bindFramebuffer(L.DRAW_FRAMEBUFFER,null)}else if(te!==0||F.isRenderTargetTexture||xe.has(F)){let wt=xe.get(F),dn=xe.get(j);oe.bindFramebuffer(L.READ_FRAMEBUFFER,I),oe.bindFramebuffer(L.DRAW_FRAMEBUFFER,z);for(let hi=0;hi<Be;hi++)gs?L.framebufferTextureLayer(L.READ_FRAMEBUFFER,L.COLOR_ATTACHMENT0,wt.__webglTexture,te,xt+hi):L.framebufferTexture2D(L.READ_FRAMEBUFFER,L.COLOR_ATTACHMENT0,L.TEXTURE_2D,wt.__webglTexture,te),Bs?L.framebufferTextureLayer(L.DRAW_FRAMEBUFFER,L.COLOR_ATTACHMENT0,dn.__webglTexture,Le,Jt+hi):L.framebufferTexture2D(L.DRAW_FRAMEBUFFER,L.COLOR_ATTACHMENT0,L.TEXTURE_2D,dn.__webglTexture,Le),te!==0?L.blitFramebuffer(Ke,at,Ke+We,at+Pe,qe,vt,qe+We,vt+Pe,L.COLOR_BUFFER_BIT,L.NEAREST):Bs?L.copyTexSubImage3D(Xe,Le,qe,vt,Jt+hi,Ke,at,We,Pe):L.copyTexSubImage2D(Xe,Le,qe,vt,Ke,at,We,Pe);oe.bindFramebuffer(L.READ_FRAMEBUFFER,null),oe.bindFramebuffer(L.DRAW_FRAMEBUFFER,null)}else Bs?F.isDataTexture||F.isData3DTexture?L.texSubImage3D(Xe,Le,qe,vt,Jt,We,Pe,Be,Dt,xn,Nt.data):j.isCompressedArrayTexture?L.compressedTexSubImage3D(Xe,Le,qe,vt,Jt,We,Pe,Be,Dt,Nt.data):L.texSubImage3D(Xe,Le,qe,vt,Jt,We,Pe,Be,Dt,xn,Nt):F.isDataTexture?L.texSubImage2D(L.TEXTURE_2D,Le,qe,vt,We,Pe,Dt,xn,Nt.data):F.isCompressedTexture?L.compressedTexSubImage2D(L.TEXTURE_2D,Le,qe,vt,Nt.width,Nt.height,Dt,Nt.data):L.texSubImage2D(L.TEXTURE_2D,Le,qe,vt,We,Pe,Dt,xn,Nt);oe.pixelStorei(L.UNPACK_ROW_LENGTH,Tn),oe.pixelStorei(L.UNPACK_IMAGE_HEIGHT,Et),oe.pixelStorei(L.UNPACK_SKIP_PIXELS,Os),oe.pixelStorei(L.UNPACK_SKIP_ROWS,vn),oe.pixelStorei(L.UNPACK_SKIP_IMAGES,Ho),Le===0&&j.generateMipmaps===!0&&j.mipmapsAutoUpdate===!0&&L.generateMipmap(Xe),oe.unbindTexture()},this.initRenderTarget=function(F){xe.get(F).__webglFramebuffer===void 0&&De.setupRenderTarget(F)},this.initTexture=function(F){F.isCubeTexture?De.setTextureCube(F,0):F.isData3DTexture?De.setTexture3D(F,0):F.isDataArrayTexture||F.isCompressedArrayTexture?De.setTexture2DArray(F,0):De.setTexture2D(F,0),oe.unbindTexture()},this.resetState=function(){V=0,O=0,Y=null,oe.reset(),le.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return Zn}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(e){this._outputColorSpace=e;let t=this.getContext();t.drawingBufferColorSpace=ht._getDrawingBufferColorSpace(e),t.unpackColorSpace=ht._getUnpackColorSpace()}};var Mt={site:{w:40,d:85},theta:17.61,lat:-7.1539941,lon:112.6214263,x0:19,x1:40,xr:29.5,slope:.2496,eaveOver:1,gableOver:1,axes:{A:17,B:22,C:28,D:34,E:40,F:46,G:52},rTopRidge:15.87,ridge:16.08,colTop:13,ped:1,found:-1,foundT:.4,strauss:-5.4,brick:6,clad:12.2,girtLo:12.2,door:{x0:20.25,x1:26.25,h:5,canH:.9,can0:19.25,can1:27.25},canopy:{y:9.45,d0:.9,d1:.36,len:5},wall:.15,A1:{x0:1,x1:19,z0:22,z1:82,xr:10},B7:{z0:52,z1:82},gate:{x0:27,x1:37},fenceH:2.6},Rt=s=>Mt.rTopRidge-Mt.slope*Math.abs(s-Mt.xr),ql=s=>Rt(s)+.17;var T=(s,e,t)=>new q(s,e,t),hd=T(),dd=T(),To=T(),fd=class{constructor(){this.p=[],this.n=[],this.u=[],this.i=[],this.id=[],this.an=[],this.c=[],this.fn=[],this.k=0}},Xl=class{constructor(){this.items=[null],this.cats={}}add(e){let t=this.items.length;return e.id=t,this.items.push(e),(this.cats[e.cat]||=[]).push(t),t}},ri=class{constructor(){this.m=new Map,this.id=0,this.t=0,this.kind=0,this.base=0,this.ao=1,this.key="",this.F=null}set(e){return Object.assign(this,e),this}b(e){let t=this.key+"|"+e,n=this.m.get(t);return n||this.m.set(t,n=new fd),n}_v(e,t,n,i,r){e.p.push(t.x,t.y,t.z),e.n.push(n.x,n.y,n.z),e.u.push(i,r),e.id.push(this.id),e.an.push(this.t,this.kind,this.base);let a=this.F||n;return e.fn.push(a.x*127,a.y*127,a.z*127,0),e.k++}quad(e,t,n,i,r,a){let o=this.b(e);To.copy(hd.subVectors(n,t)).cross(dd.subVectors(r,t)),To.lengthSq()<1e-14&&To.copy(hd.subVectors(i,n)).cross(dd.subVectors(r,n)),To.normalize();let c=To.clone(),l;if(a)l=a;else{let h=Math.abs(c.x),d=Math.abs(c.y),f=Math.abs(c.z),p=d>.7?v=>[v.x,v.z]:h>f?v=>[v.z,v.y]:v=>[v.x,v.y];l=[p(t),p(n),p(i),p(r)].flat()}let u=this._v(o,t,c,l[0],l[1]);this._v(o,n,c,l[2],l[3]),this._v(o,i,c,l[4],l[5]),this._v(o,r,c,l[6],l[7]),o.i.push(u,u+1,u+2,u,u+2,u+3)}tri(e,t,n,i){let r=this.b(e),a=hd.subVectors(n,t).cross(dd.subVectors(i,t)).normalize().clone(),o=Math.abs(a.x),c=Math.abs(a.y),l=Math.abs(a.z),u=c>.7?d=>[d.x,d.z]:o>l?d=>[d.z,d.y]:d=>[d.x,d.y],h=this._v(r,t,a,...u(t));this._v(r,n,a,...u(n)),this._v(r,i,a,...u(i)),r.i.push(h,h+1,h+2)}bx(e,t,n,i,r,a,o){let c=T(t,n,i),l=T(r,n,i),u=T(r,a,i),h=T(t,a,i),d=T(t,n,o),f=T(r,n,o),p=T(r,a,o),v=T(t,a,o);this.quad(e,d,f,p,v),this.quad(e,l,c,h,u),this.quad(e,f,l,u,p),this.quad(e,c,d,v,h),this.quad(e,v,p,u,h),this.quad(e,c,l,f,d)}cbx(e,t,n,i,r,a,o,c=.01){let l=new ei;l.moveTo(t+c,i),l.lineTo(r-c,i),l.lineTo(r,i+c),l.lineTo(r,o-c),l.lineTo(r-c,o),l.lineTo(t+c,o),l.lineTo(t,o-c),l.lineTo(t,i+c),this.extrude(e,l.getPoints().slice(0,8).map(u=>[u.x,u.y]),T(0,n,0),T(0,a,0),T(1,0,0),T(0,0,1))}extrude(e,t,n,i,r,a,o=!0,c=!1){let l=n.distanceTo(i),u=T().subVectors(i,n).normalize(),h=0;for(let m=0;m<t.length;m++){let _=t[(m+1)%t.length];h+=t[m][0]*_[1]-_[0]*t[m][1]}let d=T().crossVectors(r,a).dot(u)>0,f=t;h>0!==d&&(f=t.slice().reverse());let p=(m,_)=>T(_.x+r.x*m[0]+a.x*m[1],_.y+r.y*m[0]+a.y*m[1],_.z+r.z*m[0]+a.z*m[1]),v=0,g=f.length;if(c){let m=this.b(e),_=m.k;for(let w=0;w<=g;w++){let M=f[w%g],C=f[(w-1+g)%g],S=f[(w+1)%g],x=S[0]-C[0],y=S[1]-C[1],E=Math.hypot(x,y)||1,b=d?1:-1,A=T().addScaledVector(r,b*y/E).addScaledVector(a,-b*x/E);d||A.negate();let D=p(M,n),B=n;if(A.dot(T().subVectors(D,B))<0&&A.negate(),this._v(m,D,A,v,0),this._v(m,p(M,i),A,v,l),w<g){let I=f[(w+1)%g];v+=Math.hypot(I[0]-M[0],I[1]-M[1])}}for(let w=0;w<g;w++){let M=_+w*2;m.i.push(M,M+2,M+3,M,M+3,M+1)}}else for(let m=0;m<g;m++){let _=f[m],w=f[(m+1)%g],M=Math.hypot(w[0]-_[0],w[1]-_[1]);M<1e-6||(this.quad(e,p(_,n),p(w,n),p(w,i),p(_,i),[v,0,v+M,0,v+M,l,v,l]),v+=M)}if(o){let m=f.map(w=>new _e(w[0],w[1])),_=Qn.triangulateShape(m,[]);for(let w of _){let[M,C,S]=w,x=[f[M],f[C],f[S]],E=(x[1][0]-x[0][0])*(x[2][1]-x[0][1])-(x[2][0]-x[0][0])*(x[1][1]-x[0][1])>0==T().crossVectors(r,a).dot(u)>0,[b,A,D]=E?x:[x[0],x[2],x[1]];this.tri(e,p(b,i),p(A,i),p(D,i)),this.tri(e,p(b,n),p(D,n),p(A,n))}}}frame(e,t,n){let i=T().subVectors(t,e).normalize(),r=T().crossVectors(i,n);r.lengthSq()<1e-8&&r.set(1,0,0),r.normalize();let a=T().crossVectors(r,i).normalize();return[r,a]}ibeam(e,t,n,i,r,a,o,c){let[l,u]=this.frame(t,n,c),h=i/2,d=r/2,f=a/2;this.extrude(e,[[-d,-h],[d,-h],[d,-h+o],[f,-h+o],[f,h-o],[d,h-o],[d,h],[-d,h],[-d,h-o],[-f,h-o],[-f,-h+o],[-d,-h+o]],t,n,l,u)}cbeam(e,t,n,i,r,a,o,c,l=1){let[u,h]=this.frame(t,n,c),d=u.clone().multiplyScalar(l),f=i/2;this.extrude(e,[[0,-f],[r,-f],[r,-f+a],[r-o,-f+a],[r-o,-f+o],[o,-f+o],[o,f-o],[r-o,f-o],[r-o,f-a],[r,f-a],[r,f],[0,f]],t,n,d,h)}lbeam(e,t,n,i,r,a,o=1){let[c,l]=this.frame(t,n,a),u=c.clone().multiplyScalar(o);this.extrude(e,[[0,0],[i,0],[i,r],[r,r],[r,i],[0,i]],t,n,u,l)}rod(e,t,n,i,r=6,a=!1){let[o,c]=this.frame(t,n,Math.abs(n.y-t.y)>.9*t.distanceTo(n)?T(0,0,1):T(0,1,0)),l=[];for(let u=0;u<r;u++){let h=u/r*Math.PI*2;l.push([Math.cos(h)*i,Math.sin(h)*i])}this.extrude(e,l,t,n,o,c,a,!0)}plate(e,t,n,i,r,a){let[o,c]=this.frame(t,n,a);this.extrude(e,[[-i/2,-r/2],[i/2,-r/2],[i/2,r/2],[-i/2,r/2]],t,n,o,c)}ribs(e,t,n,i,r,a,o,c,l=.2,u=.035,h=.012){let d=[],f=l,p=Math.ceil(a/f);for(let S=0;S<p;S++){let x=S*f;d.push([x,0],[x+f*.56,0],[x+f*.68,u],[x+f*.88,u])}d.push([p*f,0]);let v=[];for(let S of d)if(S[0]<=a+1e-6)v.push(S);else{let x=v[v.length-1],y=(a-x[0])/(S[0]-x[0]);y>1e-4&&v.push([a,x[1]+(S[1]-x[1])*y]);break}let g=(S,x,y)=>T(t.x+n.x*S+i.x*x+r.x*y,t.y+n.y*S+i.y*x+r.y*y,t.z+n.z*S+i.z*x+r.z*y),m=r.clone().negate();this.F=r;let _=T().crossVectors(n,i).dot(r)<0,w=(S,x,y,E,b)=>_?this.quad(e,x,S,E,y,[b[2],b[3],b[0],b[1],b[6],b[7],b[4],b[5]]):this.quad(e,S,x,y,E,b);for(let S=0;S<v.length-1;S++){let[x,y]=v[S],[E,b]=v[S+1],A=o(x),D=o(E),B=c(x),I=c(E);if(B-A<.002&&I-D<.002)continue;let z=[x,A,E,D,E,I,x,B];w(g(x,A,y),g(E,D,b),g(E,I,b),g(x,B,y),z),this.F=m,w(g(E,D,b-h),g(x,A,y-h),g(x,B,y-h),g(E,I,b-h),z),this.F=r,w(g(x,A,y-h),g(E,D,b-h),g(E,D,b),g(x,A,y),z),w(g(x,B,y),g(E,I,b),g(E,I,b-h),g(x,B,y-h),z)}this.F=r;let[M]=v,C=v[v.length-1];for(let[S,x]of[[M,0],[C,1]]){let y=[g(S[0],o(S[0]),S[1]),g(S[0],o(S[0]),S[1]-h),g(S[0],c(S[0]),S[1]-h),g(S[0],c(S[0]),S[1])],E=[0,0,.01,0,.01,1,0,1];x?w(y[1],y[0],y[3],y[2],E):w(y[0],y[1],y[2],y[3],E)}this.F=null}wall(e,t,n,i,r,a,o,c,l=[],u){let h=Math.hypot(i-t,r-n),d=T((i-t)/h,0,(r-n)/h),f=T(-d.z,0,d.x),p=T(t,0,n).addScaledVector(f,-a/2),v=[0,h];for(let m of l)v.push(m.s0,m.s1);v.sort((m,_)=>m-_);let g=(m,_,w,M)=>{if(_-m<1e-4||M-w<1e-4)return;let C=(I,z,V)=>T(p.x+d.x*I+f.x*V,z,p.z+d.z*I+f.z*V),S=C(m,w,0),x=C(_,w,0),y=C(_,M,0),E=C(m,M,0),b=C(m,w,a),A=C(_,w,a),D=C(_,M,a),B=C(m,M,a);this.quad(e,b,A,D,B,[m,w,_,w,_,M,m,M]),this.quad(e,x,S,E,y,[_,w,m,w,m,M,_,M]),this.quad(e,A,x,y,D,[0,w,a,w,a,M,0,M]),this.quad(e,S,b,B,E,[0,w,a,w,a,M,0,M]),this.quad(e,B,D,y,E),this.quad(e,S,x,A,b)};for(let m=0;m<v.length-1;m++){let _=v[m],w=v[m+1],M=(_+w)/2,C=l.filter(x=>M>x.s0&&M<x.s1).sort((x,y)=>x.y0-y.y0),S=o;for(let x of C)g(_,w,S,x.y0),S=x.y1;g(_,w,S,c)}}done(){let e=[];for(let[t,n]of this.m){let[i,r]=t.split("|"),a=new Ft;a.setAttribute("position",new gt(n.p,3));let o=new Int8Array(n.k*4);for(let c=0;c<n.k;c++)o[c*4]=Math.round(n.n[c*3]*127),o[c*4+1]=Math.round(n.n[c*3+1]*127),o[c*4+2]=Math.round(n.n[c*3+2]*127);a.setAttribute("normal",new At(o,4,!0)),a.setAttribute("aFn",new At(new Int8Array(n.fn),4,!0)),a.setAttribute("uv",new gt(n.u,2)),a.setAttribute("aId",new gt(n.id,1)),a.setAttribute("aAnim",new gt(n.an,3)),a.setIndex(n.k>65535?new Zs(n.i,1):new $s(n.i,1)),e.push({key:i,mat:r,g:a})}return e}};var Qe=Mt.x0,pt=Mt.x1,St=Mt.xr,wi=Mt.slope,Ls=1/Math.hypot(1,wi),Ry=Mt.axes,Xt=T(0,1,0),Ni={strauss:{n:"Strauss \xD830",c:"#ff8a5c",lift:-3.2},pondasi:{n:"Pondasi plat",c:"#ffb454",lift:-1.6},tulangan:{n:"Tulangan",c:"#ff5d5d",lift:-1.6},sloof:{n:"Sloof 25\xD740",c:"#ffd166",lift:-.8},pedestal:{n:"Pedestal",c:"#e9d8a6",lift:0},lantai:{n:"Lantai",c:"#cfd8dc",lift:0},kolom:{n:"Kolom WF 300",c:"#5cc8ff",lift:1.4},leger:{n:"Leger",c:"#7af0c8",lift:2.4},dinding:{n:"Dinding",c:"#f1c89b",lift:.9},girt:{n:"Rangka cladding",c:"#9fb7c9",lift:2.6},clad:{n:"Cladding",c:"#c7d3ea",lift:3.4},pintu:{n:"Pintu geser",c:"#ff9ecb",lift:.9},kuda:{n:"Kuda-kuda WF",c:"#4aa3ff",lift:4.6},talang:{n:"Talang",c:"#b8f2e6",lift:5.4},tali:{n:"Tali angin \xD816",c:"#ff6ad5",lift:6.2},gording:{n:"Gording CNP 125",c:"#8affc1",lift:7.6},trek:{n:"Trekstang \xD812",c:"#f7ff7a",lift:8.8},atap:{n:"Penutup atap",c:"#dfe7ef",lift:11.5},kanopi:{n:"Kanopi sosoran",c:"#ffc857",lift:2.4}},et={den:"Renc. Pondasi",kol:"Renc. Kolom",atp:"Renc. Atap",aa:"Potongan A-A",bb:"Potongan B-B",ut:"Tampak Utara",tm:"Tampak Timur",lay:"Layout Plan"};function $m(s){let e=new ri,t=(E,b="")=>E+"~"+b,n=E=>E==="A"?"D":"",i=Object.entries(Ry),r=E=>"ABCDEFG".indexOf(E);for(let[E,b]of i)for(let[A,D]of[["Timur",pt],["Barat",Qe]]){let B=n(E),I=r(E)/7,z=`${E} / ${A}`,V=s.add({cat:"strauss",opt:B,name:`Strauss ${z}`,qty:2,rows:[["Diameter","\xD830 cm"],["Panjang","4.00 m"],["Level","\u22121.40 \u2192 \u22125.40"],["Jumlah","2 per pondasi"]],src:[et.aa,et.den],c:[D,-3.4,b],box:[D-.8,-5.4,b-.15,D+.8,-1.4,b+.15]});e.set({key:t("strauss",B),id:V,t:.02+I*.03,kind:0,base:-5.4});for(let O of[-.631,.631])e.rod("concrete",T(D+O,-5.4,b),T(D+O,-1.38,b),.15,20,!0);V=s.add({cat:"pondasi",opt:B,name:`Pondasi plat ${z}`,qty:1,rows:[["Ukuran","2.00 \xD7 2.00 \xD7 0.40 m"],["Level","\u22121.00 \u2192 \u22121.40"],["Volume beton","1.60 m\xB3 (hitung)"]],src:[et.den,et.aa],c:[D,-1.2,b],box:[D-1,-1.4,b-1,D+1,-1,b+1]}),e.set({key:t("pondasi",B),id:V,t:.06+I*.03,base:-1.4}),e.cbx("concrete",D-1,-1.4,b-1,D+1,-1,b+1,.012),V=s.add({cat:"tulangan",opt:B,name:`Tulangan pondasi ${z}`,qty:1,rows:[["Lapis","atas + bawah"],["Jarak","\xB10.11 m (terukur di gambar)"],["Diameter","tidak tertulis di gambar"]],src:[et.aa],c:[D,-1.2,b],box:[D-1,-1.4,b-1,D+1,-1,b+1]}),e.set({key:t("tulangan",B),id:V,t:.05+I*.03,kind:1,base:-1.4});for(let O=-8;O<=8;O++){let Y=O*.1167;for(let K of[-1.35,-1.05])e.rod("rebar",T(D+Y,K,b-.95),T(D+Y,K,b+.95),.008,5),e.rod("rebar",T(D-.95,K+.016,b+Y),T(D+.95,K+.016,b+Y),.008,5)}for(let O of[-.18,-.06,.06,.18])for(let Y of[-.1,.1])e.rod("rebar",T(D+O,-1.33,b+Y),T(D+O,.95,b+Y),.008,5);for(let O=-.95;O<.95;O+=.15)e.rod("rebar",T(D-.19,O,b-.11),T(D+.19,O,b-.11),.005,4),e.rod("rebar",T(D-.19,O,b+.11),T(D+.19,O,b+.11),.005,4),e.rod("rebar",T(D-.19,O,b-.11),T(D-.19,O,b+.11),.005,4),e.rod("rebar",T(D+.19,O,b-.11),T(D+.19,O,b+.11),.005,4);V=s.add({cat:"pedestal",opt:B,name:`Pedestal ${z}`,qty:1,rows:[["Penampang","0.45 \xD7 0.30 m (terukur)"],["Level","\u22121.00 \u2192 +1.00"],["Tinggi","2.00 m"]],src:[et.aa,et.bb],c:[D,.5,b],box:[D-.225,-1,b-.15,D+.225,1,b+.15]}),e.set({key:t("pedestal",B),id:V,t:.1+I*.03,kind:0,base:-1}),e.cbx("concrete",D-.225,-1,b-.15,D+.225,1,b+.15,.015),V=s.add({cat:"kolom",opt:B,name:`Kolom ${z}`,qty:1,len:12,rows:[["Profil","WF 300"],["Tinggi","12.00 m"],["Level","+1.00 \u2192 +13.00"],["Grid",`as ${E}, bentang 21.00 m`]],src:[et.kol,et.aa,et.bb],c:[D,7,b],box:[D-.15,1,b-.08,D+.15,13,b+.08]}),e.set({key:t("kolom",B),id:V,t:.2+I*.1+(A==="Barat"?.007:0),kind:1,base:1}),e.ibeam("steel",T(D,1.02,b),T(D,13,b),.3,.15,.0065,.009,T(1,0,0)),e.cbx("steel",D-.21,1,b-.14,D+.21,1.02,b+.14,.004);for(let O of[-.17,.17])for(let Y of[-.1,.1])e.rod("galv",T(D+O,1.02,b+Y),T(D+O,1.09,b+Y),.009,6,!0),e.rod("galv",T(D+O,1.02,b+Y),T(D+O,1.04,b+Y),.018,6,!0);for(let O of[-1,1])e.plate("steel",T(D,1.02,b+O*.07),T(D,1.2,b+O*.07),.28,.008,T(0,0,1));for(let O of[12.95,12.72])for(let Y of[-1,1])e.bx("steel",D-.14,O-.005,b+Y*.004,D+.14,O+.005,b+Y*.074)}let a=(E,b,A,D,B)=>{let I=s.add({cat:"sloof",opt:E,name:`Sloof ${D}`,qty:1,len:b.distanceTo(A),rows:[["Penampang","25 \xD7 40 cm"],["Level atas","\xB10.00"],["Panjang as",b.distanceTo(A).toFixed(2)+" m"]],src:[et.aa,et.den],c:[(b.x+A.x)/2,-.2,(b.z+A.z)/2],box:[Math.min(b.x,A.x)-.125,-.4,Math.min(b.z,A.z)-.125,Math.max(b.x,A.x)+.125,-.01,Math.max(b.z,A.z)+.125]});e.set({key:t("sloof",E),id:I,t:B,kind:0,base:-.4}),b.x===A.x?e.cbx("concrete",b.x-.125,-.4,b.z,b.x+.125,-.012,A.z,.01):e.cbx("concrete",b.x,-.4,b.z-.125,A.x,-.012,b.z+.125,.01)};for(let E=0;E<6;E++){let[b,A]=i[E],[D,B]=i[E+1];for(let[I,z]of[["Timur",pt],["Barat",Qe]])a(E===0?"D":"",T(z,0,A),T(z,0,B),`${b}\u2013${D} ${I}`,.13+E*.005)}a("D",T(Qe,0,17),T(pt,0,17),"as A",.13),a("",T(Qe,0,22),T(pt,0,22),"as B",.135),a("",T(Qe,0,52),T(pt,0,52),"as G",.16);let o=s.add({cat:"lantai",opt:"",name:"Lantai gudang",qty:1,rows:[["Level","\xB10.00"],["Luas","21 \xD7 30 = 630 m\xB2"],["Tebal","15 cm (asumsi, tidak tertulis)"]],src:[et.aa],c:[St,0,40],box:[Qe,-.15,22,pt,0,52]});e.set({key:t("lantai"),id:o,t:.17,kind:0,base:-.15}),e.bx("floor",Qe,-.15,22,pt,0,52.06),o=s.add({cat:"lantai",opt:"",name:"Lantai sosoran",qty:1,rows:[["Level","\xB10.00"],["Luas","21 \xD7 5 = 105 m\xB2"],["Tebal","15 cm (asumsi)"]],src:[et.lay,et.bb],c:[St,0,19.5],box:[Qe,-.15,17,pt,0,22]}),e.set({id:o,t:.175}),e.bx("floor",Qe,-.15,16.92,pt,0,22);for(let[E,b]of i){let A=n(E),D=r(E)/7;o=s.add({cat:"kuda",opt:A,name:`Kuda-kuda as ${E}`,qty:1,len:2*11.1,rows:[["Profil","WF 250 (Potongan A-A)"],["Catatan","Potongan B-B menulis WF 200"],["Bentang","21.00 m"],["Level","+13.00 \u2192 +15.87"],["Kemiringan","14\xB0"]],src:[et.aa,et.bb,et.atp],c:[St+4,Rt(St+4),b],box:[Qe,12.9,b-.07,41,15.9,b+.07]}),e.set({key:t("kuda",A),id:o,t:.34+D*.12,kind:1,base:13});let B=.25,I=B/2/Ls,z=Y=>Rt(Y)-I,V=41,O=Qe+.02;e.ibeam("steel",T(St+.01,z(St+.01),b),T(V-.06,z(V-.06),b),B,.125,.006,.009,Xt),e.ibeam("steel",T(O,z(O),b),T(St-.01,z(St-.01),b),B,.125,.006,.009,Xt);for(let Y of[-1,1]){let K=Y>0?pt:Qe,Z=-Y,Q=(ye,Ie)=>T(K+Z*ye,z(K+Z*ye)-I*.96-Ie,b),fe=Q(.15,0),Te=Q(1.5,0),ne=Q(.15,.3),me=.003,Ee=[fe,Te,ne].map(ye=>ye.clone().setZ(b-me)),ze=[fe,Te,ne].map(ye=>ye.clone().setZ(b+me));Y>0?(e.tri("steel",ze[0],ze[1],ze[2]),e.tri("steel",Ee[0],Ee[2],Ee[1])):(e.tri("steel",ze[0],ze[2],ze[1]),e.tri("steel",Ee[0],Ee[1],Ee[2])),e.plate("steel",ne,Te,.125,.009,Xt);for(let ye of[.3,.62,.94])for(let Ie of[-1,1]){let yt=T(K+Z*ye,z(K+Z*ye),b);e.rod("galv",yt.clone().setZ(b+Ie*.004),yt.clone().setZ(b+Ie*.022),.014,6,!0)}}for(let Y of[-1,1])e.bx("steel",St+(Y>0?.002:-.014),z(St)-.22,b-.075,St+(Y>0?.014:-.002),z(St)+.13,b+.075);for(let Y of[-.15,-.05,.06])for(let K of[-.045,.045])e.rod("galv",T(St-.035,z(St)+Y,b+K),T(St+.035,z(St)+Y,b+K),.01,6,!0)}for(let E=0;E<6;E++){let[b,A]=i[E],[D,B]=i[E+1],I=E===0?"D":"";for(let[z,V]of[["Timur",pt],["Barat",Qe]]){o=s.add({cat:"leger",opt:I,name:`Leger ${b}\u2013${D} ${z}`,qty:1,len:B-A,rows:[["Tepi","CNP 125"],["Isian","besi \xD812"],["Tinggi","0.80 m (+12.20 \u2192 +13.00)"],["Bentang",(B-A).toFixed(2)+" m"]],src:[et.bb,et.tm],c:[V,12.6,(A+B)/2],box:[V-.06,12.2,A,V+.06,13,B]}),e.set({key:t("leger",I),id:o,t:.31+E*.02,kind:1,base:12.2});let O=A+.08,Y=B-.08;for(let Q of[12.225,12.975])e.cbeam("steel",T(V,Q,O),T(V,Q,Y),.125,.05,.015,.0032,T(1,0,0),Q>12.5?-1:1);let K=Math.round((Y-O)/.5),Z=(Y-O)/K;for(let Q=0;Q<K;Q++){let fe=O+Q*Z;e.rod("steel",T(V-.02,12.24,fe),T(V-.02,12.96,fe+Z),.006,5),e.rod("steel",T(V+.02,12.96,fe),T(V+.02,12.24,fe+Z),.006,5)}}}let c=[],l=11.5/Ls,u=(St-19.22)/Ls;for(let E of[.03,.6,...Array.from({length:9},(b,A)=>.6+1.2*(A+1))])c.push(["Timur",E]),l-E<u&&c.push(["Barat",E]);c.push(["Barat",l-u+.03]),c.forEach(([E,b],A)=>{let D=(l-b)*Ls,B=E==="Timur"?St+D:St-D,I=T(E==="Timur"?wi:-wi,1,0).normalize(),z=Rt(B),V=T(B,z,0).addScaledVector(I,.066);for(let[O,Y,K,Z]of[["",21,53,32],["D",16,21,5]]){o=s.add({cat:"gording",opt:O,name:`Gording ${E} baris ${Math.round(b/1.2)+1}${O?" (sosoran)":""}`,qty:1,len:Z,rows:[["Profil","CNP 125"],["Jarak","1.20 m (tepi 0.60 m)"],["Panjang",Z+" m"],["Elevasi","+"+(z+.13).toFixed(2)]],src:[et.aa,et.atp],c:[B,z+.1,(Y+K)/2],box:[B-.1,z,Y,B+.1,z+.16,K]}),e.set({key:t("gording",O),id:o,t:.48+b/l*.08+(O?.004:0),kind:1,base:13}),e.cbeam("galv",T(V.x,V.y,Y),T(V.x,V.y,K),.125,.05,.02,.0032,I,E==="Timur"?-1:1);for(let[Q,fe]of i)if(fe>Y&&fe<K){let Te=T(B,z,fe);e.plate("steel",Te.clone().addScaledVector(I,0).setZ(fe-.03),Te.clone().addScaledVector(I,.1).setZ(fe-.03),.09,.006,T(E==="Timur"?1:-1,0,0))}}});let h=(E,b)=>T(E,Rt(E)+b/Ls,0);for(let E=0;E<6;E++){let[b,A]=i[E],[D,B]=i[E+1],I=E===0?"D":"",z=B-A;for(let V of[1,2]){let O=A+z*V/3;o=s.add({cat:"trek",opt:I,name:`Trekstang ${b}\u2013${D} #${V}`,qty:1,len:22,rows:[["Besi","\xD812"],["Posisi","1/3 bentang gording"],["Jarak",(z/3).toFixed(2)+" m"]],src:[et.atp,et.bb],c:[St+3,Rt(St+3)+.07,O],box:[Qe,13,O-.02,41,16,O+.02]}),e.set({key:t("trek",I),id:o,t:.57+E*.006,kind:2,base:13}),e.rod("galv",h(40.9,.066).setZ(O),h(St+.4,.066).setZ(O),.006,6),e.rod("galv",h(19.3,.066).setZ(O),h(St-.4,.066).setZ(O),.006,6),e.rod("galv",h(St-.4,.066).setZ(O),h(St+.4,.066).setZ(O),.006,6)}if([0,1,3,5].includes(E))for(let V=0;V<4;V++){let O=Qe+5.25*V+(V?0:.1),Y=Qe+5.25*(V+1)-(V===3?.1:0);o=s.add({cat:"tali",opt:I,name:`Tali angin ${b}\u2013${D} #${V+1}`,qty:2,len:2*Math.hypot(5.25,z),rows:[["Besi","\xD816"],["Pola","silang, 4 pasang per trafe"],["Trafe","A\u2013B, B\u2013C, D\u2013E, F\u2013G"]],src:[et.atp,et.bb],c:[(O+Y)/2,Rt((O+Y)/2)-.1,(A+B)/2],box:[O,12.9,A,Y,16,B]}),e.set({key:t("tali",I),id:o,t:.545+E*.005,kind:2,base:13});let K=(Z,Q)=>T(Z,Rt(Z)-.13,Q);e.rod("steel",K(O,A+.05),K(Y,B-.05),.008,6),e.rod("steel",K(Y,A+.05).setY(Rt(Y)-.15),K(O,B-.05).setY(Rt(O)-.15),.008,6);for(let[Z,Q]of[[K(O,A+.05),K(Y,B-.05)]]){let fe=Z.clone().lerp(Q,.22),Te=Z.clone().lerp(Q,.27);e.rod("galv",fe,Te,.016,6,!0)}}}let d=T(wi,1,0).normalize(),f=T(-wi,1,0).normalize(),p=E=>Rt(E)+.135/Ls,v={Timur:{},Barat:{}};for(let E of["Timur","Barat"])for(let[b,A,D]of[["",32,37],["D",5,18.5]])v[E][b]=s.add({cat:"atap",opt:b,name:`Penutup atap sisi ${E.toLowerCase()}${b?" (sosoran)":""}`,qty:1,rows:[["Kemiringan","14\xB0"],["Bubungan","+16.08"],["Panjang lereng",(E==="Timur"?l:u).toFixed(2)+" m"],["Luas",((E==="Timur"?l:u)*A).toFixed(0)+" m\xB2 (hitung)"],["Jenis","tidak tertulis di gambar"]],src:[et.atp,et.aa,et.ut],c:[E==="Timur"?35:24,ql(35),D],box:[E==="Timur"?St:19.2,13,b?16:21,E==="Timur"?41:St,16.1,b?21:53]});for(let E=16;E<53;E++){let b=E<21?"D":"",A=(E-16)/37;e.set({key:t("atap",b),kind:1,base:13}),e.set({id:v.Timur[b],t:.6+A*.08}),e.ribs("zinc",T(41.02,p(41.02),E),T(0,0,1),T(-1,wi,0).normalize(),d,1,()=>0,()=>(41.02-St-.01)/Ls,.2,.03,.008),e.set({id:v.Barat[b],t:.61+A*.08}),e.ribs("zinc",T(19.22,p(19.22),E),T(0,0,1),T(1,wi,0).normalize(),f,1,()=>0,()=>(St-.01-19.22)/Ls,.2,.03,.008)}for(let[E,b,A]of[["",21,53],["D",16,21]]){o=s.add({cat:"atap",opt:E,name:"Nok bubungan",qty:1,len:A-b,rows:[["Elevasi","+16.08"],["Panjang",A-b+" m"]],src:[et.aa,et.ut],c:[St,16.1,(b+A)/2],box:[29.2,15.9,b,29.8,16.2,A]}),e.set({key:t("atap",E),id:o,t:.695,kind:1});let D=p(St)+.045;e.extrude("zinc",[[-.32,-.32*wi],[0,0],[.32,-.32*wi],[.32,-.32*wi+.006],[0,.012],[-.32,-.32*wi+.006]],T(St,D,b-.02),T(St,D,A+(E?0:.02)),T(1,0,0),Xt),o=s.add({cat:"talang",opt:E,name:"Talang lembah as barat",qty:1,len:A-b,rows:[["Posisi","antara atap baru & eksisting"],["Panjang",A-b+" m"],["Ukuran","lebar \xB10.44 m (terukur)"]],src:[et.aa,et.ut],c:[Qe,13.2,(b+A)/2],box:[18.7,13,b,19.3,13.4,A]}),e.set({key:t("talang",E),id:o,t:.59,kind:2}),e.bx("galv",19.2,13.18,b,19.217,13.5,A),e.extrude("galv",[[-.27,.2],[-.22,.2],[-.215,0],[.215,0],[.22,.2],[.27,.2],[.27,.208],[.212,.208],[.207,.008],[-.207,.008],[-.212,.208],[-.27,.208]],T(Qe,13.02,b),T(Qe,13.02,A),T(1,0,0),Xt),o=s.add({cat:"talang",opt:E,name:"Talang tepi timur",qty:1,len:A-b,rows:[["Panjang",A-b+" m"],["Pipa tegak","menempel kolom"]],src:[et.aa,et.ut],c:[41.1,13.1,(b+A)/2],box:[41,12.9,b,41.3,13.4,A]}),e.set({id:o,t:.592}),e.extrude("galv",[[0,.2],[0,0],[.2,0],[.2,.22],[.23,.22],[.23,.226],[.194,.226],[.194,.006],[.006,.006],[.006,.2]],T(41.03,13,b),T(41.03,13,A),T(1,0,0),Xt);for(let[B,I]of i)if(I>b&&I<A&&"ACEG".includes(B)){let V=I+.16;e.rod("pvc",T(41.13,13.02,V),T(41.13,12.72,V),.057,12,!0),e.rod("pvc",T(41.13,12.74,V),T(40.3,12.62,V),.057,12),e.rod("pvc",T(40.3,12.66,V),T(40.3,.12,V),.057,12,!0);for(let O=2;O<12;O+=2.4)e.rod("galv",T(40.3,O-.02,V),T(40.3,O+.02,V),.057+.006,12,!0)}}for(let[E,b]of[["P",21],["D",16],["",53]]){e.set({key:t("atap",E),id:v.Timur[E==="D"?"D":""],t:.69,kind:2});let A=b+(b===53?.012:-.012);for(let[D,B]of[[41.02,St],[19.22,St]]){let I=T(D,p(D)-.1,A),z=T(B,p(B)-.1,A);e.plate("zinc",I,z,.006,.3,Xt)}}let g=Mt.wall,m=Mt.door,_=(E,b,A,D,B,I,z)=>{let V=s.add({cat:"dinding",opt:E,name:b,qty:1,rows:[["Tinggi","6.00 m (terukur di tampak)"],["Tebal","15 cm"],...B],src:A,c:I,box:z});return e.set({key:t("dinding",E),id:V,t:D,kind:0,base:0}),V},w=[{s0:m.x0-Qe,s1:m.x1-Qe,y0:-.2,y1:m.h}],M=(E,b,A,D)=>{e.bx("galv",Math.min(E,A)-(E===A?.1:0),6,Math.min(b,D)-(b===D?.1:0),Math.max(E,A)+(E===A?.1:0),6.02,Math.max(b,D)+(b===D?.1:0))};_("","Dinding depan as B",[et.ut,et.lay],.72,[["Bukaan","pintu 6.00 \xD7 5.00 m"]],[32,3,22],[Qe,0,21.9,pt,6,22.1]),e.wall("plaster",Qe,22,pt,22,g,-.02,6,w),M(Qe,22,pt,22),_("","Dinding timur",[et.tm,et.lay],.74,[["Panjang","30.00 m"]],[40,3,37],[39.9,0,22,40.1,6,52]),e.wall("plaster",pt,22,pt,52,g,-.02,6),M(pt,22,pt,52),_("","Dinding belakang as G",[et.lay],.75,[["Panjang","21.00 m"]],[30,3,52],[Qe,0,51.9,pt,6,52.1]),e.wall("plaster",Qe,52,pt,52,g,-.02,6),M(Qe,52,pt,52),_("","Dinding batas eksisting as barat",[et.lay],0,[["Bukaan","pintu gudang eksisting 6.00 m"],["Status","eksisting"]],[19,3,40],[18.9,0,22,19.1,6,52]),e.wall("plasterOld",Qe,22,Qe,52,g,-.02,6,[{s0:.35,s1:5.85,y0:-.2,y1:4.5}]),M(Qe,22,Qe,52),_("D","Dinding depan as A",[et.kol,et.ut],.72,[["Bukaan","pintu 6.00 \xD7 5.00 m"]],[32,3,17],[Qe,0,16.9,pt,6,17.1]),e.wall("plaster",Qe,17,pt,17,g,-.02,6,w),M(Qe,17,pt,17);for(let E of[Qe,pt])_("D",`Dinding samping sosoran ${E===pt?"timur":"barat"}`,[et.kol,et.lay],.73,[["Panjang","5.00 m"]],[E,3,19.5],[E-.1,0,17,E+.1,6,22]),e.wall("plaster",E,17,E,22,g,-.02,6),M(E,17,E,22);let C=(E,b,A,D,B,I,z)=>{let V=s.add({cat:"clad",opt:E,name:b,qty:1,rows:D,src:B,c:I,box:z});e.set({key:t("clad",E),id:V,t:A,kind:2,base:6})},S=(E,b,A,D,B)=>{C(A,D,B,[["Level","+6.00 \u2192 bidang atap"],["Lebar","21.00 m"],["Susunan","3 lapis: 6.00 / 9.45 / 12.00"]],[et.ut],[33,9,E],[Qe,6,E-.15,pt,16,E+.15]);let I=b<0?T(-1,0,0):T(1,0,0),z=b<0?pt+.1:Qe-.1,V=T(0,0,b),O=21.2,Y=Q=>b<0?z-Q:z+Q,K=E+b*.085;e.ribs("zincW",T(z,0,K),I,Xt,V,O,()=>5.92,()=>9.5,.25,.03,.006),e.ribs("zincW",T(z,0,K+b*.012),I,Xt,V,O,()=>9.45,Q=>12.05,.25,.03,.006),e.ribs("zincW",T(z,0,K+b*.024),I,Xt,V,O,()=>12,Q=>Math.max(12,Rt(Math.min(40.1,Math.max(18.9,Y(Q))))+.15),.25,.03,.006);let Z=s.add({cat:"girt",opt:A,name:"Rangka cladding muka",qty:1,rows:[["Status","asumsi, tidak ada di gambar"]],src:[],c:[30,9,E],box:[Qe,6,E-.1,pt,15,E+.1]});e.set({key:t("girt",A),id:Z,t:B-.03,kind:2});for(let Q of[6.12,7.6,9.1,10.6,12.1])e.cbeam("galv",T(Qe+.16,Q,E),T(pt-.16,Q,E),.125,.05,.015,.0032,T(0,0,-b),1);for(let Q of[24.25,29.5,34.75])e.cbeam("steel",T(Q,6,E-b*.07),T(Q,Rt(Q)-.28,E-b*.07),.15,.065,.02,.004,T(0,0,1),1)};S(22,-1,"P","Cladding muka as B",.78),S(17,-1,"D","Cladding muka as A",.78),S(52,1,"","Cladding belakang as G",.8);for(let[E,b,A]of[["",22,52],["D",17,22]])for(let[D,B]of[[pt,1],[Qe,-1]]){if(D===Qe&&!E)continue;C(E,`Cladding ${B>0?"timur":"barat"}${E?" sosoran":""}`,.77,[["Level","+6.00 \u2192 +12.20 (terukur)"],["Di atasnya","leger terbuka = ventilasi"]],[et.tm],[D,9,(b+A)/2],[D-.12,6,b,D+.12,12.2,A]);let I=B>0?T(0,0,-1):T(0,0,1),z=b,V=A-b;for(let Y=0;Y<Math.round(V/6+.2);Y++){let K=V/Math.round(V/6+.2),Z=b+Y*K,Q=Z+K;e.t=.77+Y*.004,e.ribs("zincW",T(D+B*.085,0,B>0?Q-0:Z),I,Xt,T(B,0,0),K,()=>5.92,()=>9.5,.25,.03,.006),e.ribs("zincW",T(D+B*.097,0,B>0?Q:Z),I,Xt,T(B,0,0),K,()=>9.45,()=>12.2,.25,.03,.006)}let O=s.add({cat:"girt",opt:E,name:"Rangka cladding samping",qty:1,rows:[["Status","asumsi, tidak ada di gambar"]],src:[],c:[D,9,(b+A)/2],box:[D-.1,6,b,D+.1,12.2,A]});e.set({key:t("girt",E),id:O,t:.74,kind:2});for(let Y of[6.12,7.6,9.1,10.6,12.1])for(let K=b;K<A-.1;K+=A-b>5.5?6:5)e.cbeam("galv",T(D,Y,K+.08),T(D,Y,K+(A-b>5.5?6:5)-.08),.125,.05,.015,.0032,T(B,0,0),1)}C("","Cladding atas dinding eksisting",0,[["Status","eksisting / asumsi"]],[],[Qe,9,37],[Qe-.1,6,22,Qe+.1,13,52]),e.ribs("zincOld",T(Qe,0,22),T(0,0,1),Xt,T(-1,0,0),30,()=>5.95,()=>12.95,.25,.03,.01);for(let[E,b]of[["P",22],["D",17]]){o=s.add({cat:"pintu",opt:E,name:"Topi pintu",qty:1,rows:[["Lebar","8.00 m (terukur)"],["Level","+5.00 \u2192 +5.90"]],src:[et.ut],c:[23.25,5.5,b-.5],box:[m.can0,5,b-1.2,m.can1,5.9,b]}),e.set({key:t("pintu",E),id:o,t:.84,kind:2,base:5});let A=T(m.can1,5.88,b-.1),D=1.1,B=.62,I=T(0,B,D).normalize(),z=Math.hypot(D,B);e.ribs("zincW",T(m.can1,5.88-B,b-.1-D),T(-1,0,0),I,T(0,D,-B).normalize(),8,()=>0,()=>z,.25,.03,.006);for(let V=m.can0+.1;V<m.can1;V+=1.95)e.lbeam("steel",T(V,5.2,b-.09),T(V,5.2,b-1.15),.05,.005,Xt),e.lbeam("steel",T(V,5.2,b-1.15),T(V,5.8,b-.12),.05,.005,Xt);e.bx("zincW",m.can0,5.02,b-1.23,m.can1,5.28,b-1.215)}for(let[E,b]of[["",22],["D",17]])o=s.add({cat:"pintu",opt:E,name:`Kusen & rel pintu as ${b===22?"B":"A"}`,qty:1,rows:[["Bukaan","6.00 \xD7 5.00 m (terukur)"],["Tipe","geser 2 daun"]],src:[et.ut,et.lay],c:[23.25,5,b],box:[m.x0,0,b-.3,m.x1,5.2,b+.1]}),e.set({key:t("pintu",E),id:o,t:.82,kind:2,base:0}),e.bx("steel",m.x0-.1,5.03,b-.22,m.x1+6.1,5.14,b-.12),e.bx("steel",m.x0-.06,0,b-.1,m.x0,5,b+.1),e.bx("steel",m.x1,0,b-.1,m.x1+.06,5,b+.1),e.bx("steel",m.x0-.06,5,b-.1,m.x1+.06,5.06,b+.1),e.bx("steel",m.x0-.1,-.004,b-.2,m.x1+6.05,.012,b-.14);let x=Mt.canopy;o=s.add({cat:"kanopi",opt:"P",name:"Kuda-kuda kanopi sosoran",qty:7,rows:[["Profil","double L 50 \xD7 50 mm"],["Gording","CNP 125"],["Panjang","5.00 m"],["Tepi bawah","+9.45"],["Jarak rangka","3.50 m (asumsi)"]],src:[et.bb,et.tm],c:[33,9.8,19.5],box:[Qe,9.4,17,pt,10.5,22]}),e.set({key:t("kanopi","P"),id:o,t:.86,kind:1,base:9});let y=E=>10.29-(10.29-9.8)*(E-.2)/4.75;e.ibeam("steel",T(Qe,9.5,21.85),T(pt,9.5,21.85),.15,.075,.005,.007,Xt),e.ibeam("steel",T(Qe,10.25,21.85),T(pt,10.25,21.85),.15,.075,.005,.007,Xt);for(let E=0;E<7;E++){let b=Qe+.05+E*3.483,A=(B,I)=>T(b,I,22-B),D=(B,I)=>{e.lbeam("steel",B.clone().setX(b+.006),I.clone().setX(b+.006),.05,.005,Xt,1),e.lbeam("steel",B.clone().setX(b-.006),I.clone().setX(b-.006),.05,.005,Xt,-1)};D(A(.2,9.48),A(4.95,9.48)),D(A(.2,10.29),A(4.95,y(4.95))),D(A(.2,9.5),A(.2,10.29)),D(A(4.95,9.48),A(4.95,y(4.95)));for(let B of[1.27,2.27,3.27,4.27])D(A(B,9.5),A(B,y(B)));D(A(.2,9.5),A(1.27,y(1.27))),D(A(1.27,y(1.27)),A(2.27,9.5)),D(A(2.27,9.5),A(3.27,y(3.27))),D(A(3.27,y(3.27)),A(4.27,9.5)),D(A(4.27,9.5),A(4.95,y(4.95)))}for(let E of[.3,1.27,2.27,3.27,4.27,4.92])e.cbeam("galv",T(Qe-.1,y(E)+.075,22-E),T(pt+.1,y(E)+.075,22-E),.125,.05,.02,.0032,Xt,1);{let E=.10315789473684178,b=T(0,E,1).normalize(),A=5/b.z;for(let D=0;D<21;D++)e.t=.88+D*.001,e.ribs("zincW",T(pt+.15-D*1.0143,y(5)+.15,17),T(-1,0,0),b,T(0,b.z,-E).normalize(),1.0143,()=>0,()=>A,.2,.03,.006);e.bx("zincW",Qe-.15,y(5)-.12,16.95,pt+.15,y(5)+.19,16.962),e.extrude("galv",[[0,0],[.16,0],[.16,.14],[.154,.14],[.154,.006],[.006,.006],[.006,.14],[0,.14]],T(Qe-.15,y(5)-.02,16.78),T(pt+.15,y(5)-.02,16.78),T(0,0,1),Xt)}return e.done()}function pd(s){let e=new ri;e.set({key:"leaf",id:s.id,t:.85,kind:2,base:0});let t=3.04,n=5;for(let i of[0,t-.06,t/2-.03])e.bx("steel",i,.04,-.03,i+.06,n,.02);for(let i of[.04,1.7,3.35,n-.06])e.bx("steel",0,i,-.028,t,i+.06,.018);e.ribs("doorP",T(t-.02,0,-.032),T(-1,0,0),Xt,T(0,0,-1),t-.04,()=>.06,()=>n-.02,.2,.018,.004),e.bx("galv",s.handle<0?.16:t-.2,1,-.1,s.handle<0?.2:t-.16,1.45,-.05);for(let i of[.4,t-.4])e.bx("steel",i-.03,n,-.02,i+.03,n+.12,0),e.rod("galv",T(i,n+.1,-.02),T(i,n+.1,.03),.045,12,!0);return e.done()}var cr=T(0,1,0),ki=Mt.slope,Zm=1/Math.hypot(1,ki),md={eks:{n:"Bangunan eksisting",c:"#9ad0ff"},fas:{n:"Fasilitas B1\u2013B5",c:"#ffd59e"},pagar:{n:"Pagar & gerbang",c:"#d0f0c0"},lahan:{n:"Lahan",c:"#cfc8b8"}};function Qm(s){let e=new ri,t=d=>d+"~",n=(d,f,p,v,g,m=["Layout Plan"])=>{let _=s.add({cat:d,opt:"",name:f,qty:1,rows:p,src:m,c:v,box:g});return e.set({key:t(d),id:_,t:-1,kind:0,base:0}),_},i=(d,f,p,v,g,m,_,w,M)=>{n("eks",d,w,[(f+p)/2,9,v+6],[f,0,v,p,_,g]),e.base=13;let C=y=>_-ki*Math.abs(y-m),S=y=>C(y)+.135/Zm;e.base=0;for(let y of M.walls){e.wall("plasterOld",...y.l,.15,-.02,6,y.h||[]);let[E,b,A,D]=y.l,B=Math.hypot(A-E,D-b),I=T((A-E)/B,0,(D-b)/B),z=y.n,V=T().crossVectors(I,cr).dot(z)<0,O=V?T(A,0,D):T(E,0,b),Y=V?I.clone().negate():I;O.addScaledVector(z,.08),e.ribs("zincOld",O,Y,cr,z,B,()=>5.92,y.g?K=>C(O.x+Y.x*K)+.05:()=>y.top||12.9,.25,.03,.008),e.bx("galv",Math.min(E,A)-.08,5.96,Math.min(b,D)-.08,Math.max(E,A)+.08,5.98,Math.max(b,D)+.08)}e.base=13;for(let y=v+.3;y<=g;y+=(g-v-.6)/Math.round((g-v)/6)){for(let E of M.cols)e.ibeam("steelOld",T(E,0,y),T(E,C(E)-.25,y),.3,.15,.007,.009,T(1,0,0));e.ibeam("steelOld",T(m,C(m)-.13,y),T(M.rx1,C(M.rx1)-.13,y),.25,.125,.006,.009,cr),e.ibeam("steelOld",T(M.rx0,C(M.rx0)-.13,y),T(m,C(m)-.13,y),.25,.125,.006,.009,cr)}for(let y of[1,-1]){let E=y>0?M.rx1:M.rx0,b=Math.abs(E-m),A=T(y*ki,1,0).normalize();for(let I=.05;I<b;I+=1.2){let z=m+y*I,V=T(z,C(z),0).addScaledVector(A,.066);e.bx("galv",V.x-.025,V.y-.06,v-.4,V.x+.025,V.y+.06,g+.4)}let D=g-v+1.2,B=12;e.ribs("zincOld",T(E,S(E),v-.6),T(0,0,1),T(-y,ki,0).normalize(),A,D,()=>0,()=>(b-.01)/Zm,.25,.03,.01)}let x=S(m)+.04;e.extrude("zincOld",[[-.32,-.32*ki],[0,0],[.32,-.32*ki],[.32,-.32*ki+.006],[0,.012],[-.32,-.32*ki+.006]],T(m,x,v-.62),T(m,x,g+.62),T(1,0,0),cr);for(let y=v+5;y<g;y+=9)for(let E of[1,-1]){let b=m+E*4.2,A=T(E*ki,1,0).normalize();e.plate("fibre",T(m+E*2.2,S(m+E*2.2)+.05,y),T(m+E*6.4,S(m+E*6.4)+.05,y),1,.006,A)}},r=Rt(Mt.x0)+ki*9;i("A1 \xB7 Gudang eksisting",1,19,22,58,10,r,[["Ukuran","18 \xD7 36 m"],["Status","eksisting"],["Tinggi","mengikuti garis Potongan A-A"]],{cols:[1.2,18.6],rx0:.5,rx1:18.78,walls:[{l:[1,22,19,22],n:T(0,0,-1),g:1,h:[{s0:11.2,s1:16.2,y0:-.2,y1:4.6}]},{l:[1,22,1,58],n:T(-1,0,0)}]}),i("A5 \xB7 Gudang eksisting",1,19,58,82,10,r,[["Ukuran","18 \xD7 24 m"],["Status","eksisting"]],{cols:[1.2,18.6],rx0:.5,rx1:18.78,walls:[{l:[1,58,1,82],n:T(-1,0,0)},{l:[1,82,19,82],n:T(0,0,1),g:1},{l:[1,58,19,58],n:T(0,0,-1),g:1,h:[{s0:6,s1:12,y0:-.2,y1:4.6}]}]}),i("B7",19,40,52.7,82,29.5,Mt.rTopRidge,[["Ukuran","21 \xD7 30 m"],["Fungsi","tidak tertulis di gambar"],["Atap","mengikuti citra satelit"]],{cols:[19.4,39.7],rx0:19.22,rx1:40.9,walls:[{l:[40,52.2,40,82],n:T(1,0,0)},{l:[19,82,40,82],n:T(0,0,1),g:1},{l:[19,52.2,19,82],n:T(-1,0,0)}]}),n("eks","A4 \xB7 Mesin eksisting",[["Ukuran","12.5 \xD7 2.0 m"],["Status","eksisting"]],[32,1.5,80.5],[26,0,79.5,38.5,2.4,81.5]),e.cbx("steelOld",26,0,79.5,30,1.8,81.5,.05),e.cbx("steelOld",30.2,0,79.6,34,1.2,81.4,.05);for(let d of[31.2,32.8])e.rod("galv",T(d,1.5,79.7),T(d,1.5,81.3),.55,20,!0);e.cbx("steelOld",34.3,0,79.5,38.5,2.3,81.5,.05);let a=(d,f,p,v,g,m,_,w,M)=>{n(d,f,w,[(p+v)/2,_+.3,(g+m)/2],[p,0,g,v,_+.4,m]);let C={n:[p,g,v,g,T(0,0,-1)],s:[p,m,v,m,T(0,0,1)],w:[p,g,p,m,T(-1,0,0)],e:[v,g,v,m,T(1,0,0)]};for(let[x,[y,E,b,A,D]]of Object.entries(C)){let B=(M[x]||[]).map(z=>({s0:z[1],s1:z[1]+z[2],y0:z[0]==="d"||z[0]==="r"?-.2:z[3],y1:z[4],k:z[0]}));M["no"+x]||e.wall("plasterW",y,E,b,A,.15,-.02,_,B);let I=T(b-y,0,A-E).normalize();for(let z of B){let V=T(y,0,E).addScaledVector(I,z.s0),O=T(y,0,E).addScaledVector(I,z.s1),Y=Math.max(0,z.y0),K=.03,Z=(Te,ne,me,Ee)=>e.bx("frame",Math.min(Te.x,ne.x)-Math.abs(D.x)*.05,me,Math.min(Te.z,ne.z)-Math.abs(D.z)*.05,Math.max(Te.x,ne.x)+Math.abs(D.x)*.05,Ee,Math.max(Te.z,ne.z)+Math.abs(D.z)*.05),Q=I.clone().multiplyScalar(.05);if(Z(V,V.clone().add(Q),Y,z.y1),Z(O.clone().sub(Q),O,Y,z.y1),Z(V,O,z.y1-.05,z.y1),z.k==="w"){Z(V,O,Y,Y+.05);let Te=V.clone().lerp(O,.5);Z(Te.clone().sub(Q.clone().multiplyScalar(.4)),Te.clone().add(Q.clone().multiplyScalar(.4)),Y,z.y1)}let fe=(Te,ne)=>e.bx(Te,Math.min(V.x,O.x)-Math.abs(D.x)*ne+(D.x?0:.04),Y+.04,Math.min(V.z,O.z)-Math.abs(D.z)*ne+(D.z?0:.04),Math.max(V.x,O.x)+Math.abs(D.x)*ne-(D.x?0:.04),z.y1-.04,Math.max(V.z,O.z)+Math.abs(D.z)*ne-(D.z?0:.04));if(z.k==="w")fe("glass",.006);else if(z.k==="d")fe("doorW",.02);else{let Te=z.s1-z.s0-.08,ne=T().crossVectors(I,cr).dot(D)<0,me=(ne?O:V).clone().addScaledVector(I,ne?-.04:.04).addScaledVector(D,-.02);e.ribs("galv",T(me.x,.02,me.z),cr,ne?I.clone().negate():I,D,z.y1-.06,()=>0,()=>Te,.1,.02,.004)}}}let S=M.ov??.45;e.cbx("plasterW",p-S,_,g-S,v+S,_+.12,m+S,.01),e.cbx("plasterW",p-S,_+.12,g-S,v+S,_+.42,g-S+.1,.01),e.cbx("plasterW",p-S,_+.12,m+S-.1,v+S,_+.42,m+S,.01),e.cbx("plasterW",p-S,_+.12,g-S+.1,p-S+.1,_+.42,m+S-.1,.01),e.cbx("plasterW",v+S-.1,_+.12,g-S+.1,v+S,_+.42,m+S-.1,.01),e.bx("concrete",p-.3,-.05,g-.3,v+.3,.02,m+.3)};a("eks","A2 \xB7 Bangunan eksisting",4,10,12,22,3.6,[["Ukuran","6 \xD7 10 m"],["Status","eksisting"],["Fungsi","tidak tertulis di gambar"]],{n:[["w",.8,1.8,.9,2.4],["w",3.4,1.8,.9,2.4]],w:[["w",1,1.8,.9,2.4],["w",4,1.8,.9,2.4],["w",7,1.8,.9,2.4]],e:[["d",1,1,0,2.2],["w",2.5,2,.9,2.4]],nos:1}),a("eks","A2 \xB7 Bangunan eksisting (samping)",10,15,17,22,3.3,[["Ukuran","5 \xD7 5 m"],["Status","eksisting"]],{n:[["d",.7,1,0,2.2],["w",2.3,1.9,.9,2.4]],e:[["w",1.4,1.8,.9,2.4]],nos:1,now:1}),a("eks","A3 \xB7 Pos",22.1,25.1,1,5,3,[["Ukuran","3 \xD7 4 m"],["Posisi","di samping gerbang"]],{e:[["d",.4,.9,0,2.1],["w",1.6,2,.9,2.2]],s:[["w",.5,2,.9,2.2]],n:[["w",.5,2,1.2,2.2]],ov:.6}),a("fas","B1",1.7,5.85,1.1,5.15,3,[["Ukuran","4.20 \xD7 4.10 m"],["Fungsi","tidak tertulis di gambar"]],{e:[["w",.7,1,.9,2.2],["d",2.9,.9,0,2.1]],s:[["w",1.1,1.8,.9,2.2]]}),a("fas","B2 \xB7 Toilet",6.9,10.35,1.1,4.15,2.8,[["Ukuran","3.50 \xD7 3.10 m"],["Isi","2 toilet"]],{s:[["d",.8,.8,0,2],["d",2.3,.8,0,2]],ov:.3}),a("fas","B5",34.6,39.9,14.15,16.6,3.3,[["Ukuran","5.40 \xD7 2.90 m"],["Pintu","rolling door 3.50 m"],["Fungsi","tidak tertulis di gambar"]],{n:[["r",1,3.5,0,2.8]],ov:.12}),n("fas","B3 \xB7 Parkir",[["Ukuran","8.30 \xD7 6.00 m"],["Isi","1 mobil + motor"]],[15.5,2.9,4],[11.3,0,1,19.6,3,7]);for(let d of[11.5,15.5,19.4])for(let f of[1.3,6.8])e.rod("steel",T(d,0,f),T(d,2.75,f),.045,12),e.cbx("steel",d-.1,0,f-.1,d+.1,.012,f+.1,.003);for(let d of[1.3,6.8])e.bx("steel",11.2,2.72,d-.03,19.7,2.82,d+.03);for(let d=11.3;d<19.8;d+=1.2)e.bx("galv",d-.02,2.82,.9,d+.02,2.88,7.2);e.ribs("zincW",T(19.75,2.9,7.3),T(-1,0,0),T(0,.03,-1).normalize(),T(0,1,.03).normalize(),8.5,()=>0,()=>6.5,.2,.03,.006);let o=Mt.fenceH,c=Mt.gate;n("pagar","Pagar batas tapak",[["Tapak","40.00 \xD7 85.00 m"],["Tinggi",o+" m (asumsi, tidak tertulis)"]],[12,2.8,0],[0,0,0,40,o,85]);let l=(d,f,p,v)=>{e.wall("plasterW",d,f,p,v,.15,-.1,o);let g=Math.hypot(p-d,v-f),m=Math.max(1,Math.round(g/3));for(let _=0;_<=m;_++){let w=d+(p-d)*_/m,M=f+(v-f)*_/m;e.cbx("plasterW",w-.14,-.1,M-.14,w+.14,o+.12,M+.14,.015)}e.bx("concrete",Math.min(d,p)-.11,o,Math.min(f,v)-.11,Math.max(d,p)+.11,o+.06,Math.max(f,v)+.11)};l(0,0,c.x0-.3,0),l(c.x1+.3,0,40,0),l(0,0,0,85),l(0,85,40,85),l(40,0,40,16.8),l(40,82.2,40,85);for(let d of[c.x0-.35,c.x1+.35])e.cbx("plasterW",d-.3,-.1,-.3,d+.3,3.4,.3,.02),e.cbx("concrete",d-.36,3.4,-.36,d+.36,3.5,.36,.02);e.bx("steel",c.x0-5.2,-.02,.33,c.x1+.2,.012,.39),n("lahan","Halaman",[["Muka tanah","\xB10.00"],["Penutup","paving (asumsi)"]],[30,0,9],[0,-.1,0,40,0,22]),e.quad("paving",T(0,-.03,22.5),T(40,-.03,22.5),T(40,-.03,0),T(0,-.03,0)),e.quad("paving",T(c.x0-.3,-.03,.01),T(c.x1+.3,-.03,.01),T(c.x1+.3,-.03,-3),T(c.x0-.3,-.03,-3)),e.quad("floorOld",T(1,-.01,82),T(19,-.01,82),T(19,-.01,22),T(1,-.01,22)),e.quad("floorOld",T(19,-.01,82),T(40,-.01,82),T(40,-.01,52.06),T(19,-.01,52.06)),e.quad("soil",T(0,-.035,85),T(1,-.035,85),T(1,-.035,22),T(0,-.035,22)),e.quad("soil",T(1,-.035,85),T(40,-.035,85),T(40,-.035,82),T(1,-.035,82));for(let[d,f,p,v]of[[.12,.42,1.2,84.6],[39.58,39.88,.4,13.8]]){e.bx("concrete",d-.08,-.3,p,d,0,v),e.bx("concrete",f,-.3,p,f+.08,0,v);for(let g=p;g<Math.min(v,22);g+=.14)e.bx("steelOld",d,-.03,g,f,-.005,g+.05)}for(let[d,f,p,v]of[[19.9,21.6,.25,5.6],[.5,1.4,5.6,21],[38,39.5,.25,13]])e.cbx("concrete",d,-.05,p,f,.16,p+.12,.01),e.cbx("concrete",d,-.05,v-.12,f,.16,v,.01),e.cbx("concrete",d,-.05,p+.12,d+.12,.16,v-.12,.01),e.cbx("concrete",f-.12,-.05,p+.12,f,.16,v-.12,.01),e.quad("soil",T(d+.1,.1,v-.1),T(f-.1,.1,v-.1),T(f-.1,.1,p+.1),T(d+.1,.1,p+.1));e.set({key:t("marka")});let u=(d,f,p,v,g=-.024)=>e.quad("mark",T(d,g,v),T(p,g,v),T(p,g,f),T(d,g,f));for(let d of[13.9,16.2,17.35,18.5])u(d,1.2,d+.08,6.6);u(26.8,6,26.92,16.2),u(37.2,6,37.32,13.6),e.set({key:"markaIn~"});let h=.004;for(let d of[27.2,33])e.quad("markY",T(d,h,51),T(d+.1,h,51),T(d+.1,h,23.5),T(d,h,23.5));for(let d of[30.5,41.5])e.quad("markY",T(33.1,h,d+.1),T(39.4,h,d+.1),T(39.4,h,d),T(33.1,h,d));return e.done()}function gd(s){let e=new ri;e.set({key:"gate",id:s,t:-1});let t=5.02,n=2.5;for(let i of[0,t/2-.03,t-.06])e.bx("gateP",i,.08,-.03,i+.06,n,.03);for(let i of[.08,1,n-.06])e.bx("gateP",0,i,-.032,t,i+.06,.032);for(let i=.12;i<t-.1;i+=.125)e.bx("gateP",i,.12,-.012,i+.022,n+.12,.012);e.bx("gateP",.06,.14,-.006,t-.06,1,.006);for(let i of[.6,t-.6])e.rod("galv",T(i,.05,-.03),T(i,.05,.03),.06,14,!0);return e.done()}var vd=new Map,bd=new Map,xd=0,eg=1,oa={f:null,set(s){eg=s,xd=0}},Cy={webp:"image/webp",json:"application/json",glb:"model/gltf-binary"},Ao=new Uint8Array(256);"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/".split("").forEach((s,e)=>Ao[s.charCodeAt(0)]=e);var Py=s=>{let e=s.length;for(;e&&(s[e-1]===61||s[e-1]<33);)e--;let t=new Uint8Array(e*3>>2),n=0;for(let i=0;i<e;i+=4){let r=Ao[s[i]]<<18|Ao[s[i+1]]<<12|Ao[s[i+2]]<<6|Ao[s[i+3]];t[n++]=r>>16,t[n++]=r>>8&255,t[n++]=r&255}return t};async function ca(s,e,t){let n=await fetch(s);if(!n.ok)throw new Error(`${n.status} ${s}`);let i;if(n.body&&n.body.getReader){let o=n.body.getReader(),c=[],l=0;for(;;){let{done:h,value:d}=await o.read();if(h)break;c.push(d),l+=d.length,xd+=d.length,t?t(Math.min(1,l/e)):oa.f&&oa.f(Math.min(1,xd/eg))}i=new Uint8Array(l);let u=0;for(let h of c)i.set(h,u),u+=h.length}else i=new Uint8Array(await n.arrayBuffer());i=Py(i);let r=new DataView(i.buffer).getUint32(0,!0),a=JSON.parse(new TextDecoder().decode(i.subarray(4,4+r)));for(let o in a)vd.set(o,i.subarray(4+r+a[o][0],4+r+a[o][0]+a[o][1]))}var Kl=s=>{let e=vd.get(s);if(!e)throw new Error("aset hilang: "+s);return e},_d=s=>vd.has(s),Is=s=>JSON.parse(new TextDecoder().decode(Kl(s))),la=s=>(bd.has(s)||bd.set(s,URL.createObjectURL(new Blob([Kl(s)],{type:Cy[s.split(".").pop()]||""}))),bd.get(s)),tg=s=>{let e=Kl(s);return e.buffer.slice(e.byteOffset,e.byteOffset+e.byteLength)},ng=async s=>new Uint8Array(await new Response(new Blob([Kl(s)]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer());var Fe={uTime:{value:0},uStage:{value:2},uClipA:{value:new tt(0,0,0,1e6)},uClipB:{value:new tt(0,0,0,1e6)},uSec:{value:0},uCapK:{value:1},uIdT:{value:null},uWet:{value:0},uRain:{value:0},uDry:{value:1},uNight:{value:0},uSunDir:{value:new q(0,1,0)},uSunCol:{value:new Ve(1,1,1)},uFogCol:{value:new Ve(.6,.7,.8)},uFogSun:{value:new Ve(1,.9,.7)},uFogD:{value:.0012},uCloud:{value:0},uNoise:{value:null},uWind:{value:.5},uHiK:{value:1},uLampOn:{value:0},uMaket:{value:0},uRefl:{value:0},tRefl:{value:null},uReflM:{value:new $e},uLampP:{value:Array.from({length:30},()=>new tt(0,-99,0,9))},uLampC:{value:Array.from({length:30},()=>new Ve(0,0,0))},uFadeR:{value:1e5}},Ro={glsl:"",uniforms:{},on:!1},ig=s=>Object.assign(Ro,s,{on:!0});{let e=new Uint8Array(262144),n=(r=>{let a=r;return()=>(a=a*16807%2147483647)/2147483647})(7);for(let r=0;r<4;r++){let a=new Float32Array(65536),o=1,c=0;for(let l=4;l<=64;l*=2){let u=Array.from({length:l*l},n);for(let h=0;h<256;h++)for(let d=0;d<256;d++){let f=d/256*l,p=h/256*l,v=f|0,g=p|0,m=f-v,_=p-g,w=m*m*(3-2*m),M=_*_*(3-2*_),C=u[g*l+v],S=u[g*l+(v+1)%l],x=u[(g+1)%l*l+v],y=u[(g+1)%l*l+(v+1)%l];a[h*256+d]+=o*((C+(S-C)*w)*(1-M)+(x+(y-x)*w)*M)}c+=o,o*=.55}for(let l=0;l<256*256;l++)e[l*4+r]=Math.max(0,Math.min(255,((a[l]/c-.5)*1.9+.5)*255))}let i=new gi(e,256,256);i.wrapS=i.wrapT=Rn,i.magFilter=Ut,i.minFilter=Mn,i.generateMipmaps=!0,i.needsUpdate=!0,Fe.uNoise.value=i}var sg=`
uniform float uTime,uStage,uWind,uRain; uniform vec4 uClipA,uClipB; varying vec3 vWP;
#ifdef K_ID
 uniform sampler2D uIdT; attribute float aId; attribute vec3 aAnim; attribute vec4 aFn; flat varying vec4 vSt; varying vec3 vFn; flat varying float vBase;
 float kEase(float x){x=1.-x;return 1.-x*x*x;}
#endif
#ifdef K_UV
 varying vec2 vUvM;
#endif
#ifdef K_LEAF
 attribute vec4 aVC; varying vec4 vLeaf;
#endif
#ifdef K_TINT
 attribute vec3 aTint; varying vec3 vTint;
#endif
`,rg=`
#ifdef K_ID
 { vBase=aAnim.z; vFn=mat3(modelMatrix)*aFn.xyz; int iid=int(aId+.5); vSt=texelFetch(uIdT,ivec2(iid&255,iid>>8),0); float p=aAnim.x<0.&&aAnim.y<2.5?1.:clamp((uStage-aAnim.x)/.035,0.,1.); float e=kEase(p);
   if(aAnim.y>2.5){ if(aAnim.y>4.5){ if(p<=0.||uStage>=aAnim.z||vSt.a>.998) transformed=vec3(0.,-60.,0.); else if(p<1.) transformed.y+=(1.-e)*2.2; } else { if(p>=1.||vSt.a>.998) transformed=vec3(0.,-60.,0.); else if(p>0.){ if(aAnim.y<3.5) transformed.y=mix(transformed.y,aAnim.z,e); else transformed.y+=e*e*14.; } } }
   else if(p<=0.||vSt.a>.998) transformed=vec3(0.,-60.,0.);
   else if(p<1.){ if(aAnim.y<.5) transformed.y=mix(aAnim.z,transformed.y,e); else if(aAnim.y<1.5) transformed.y+=(1.-e)*9.; else transformed.y+=(1.-e)*2.2; } }
#endif
#ifdef K_UV
 vUvM=uv;
#endif
#ifdef K_TINT
 vTint=aTint;
#endif
 vec4 kW=vec4(transformed,1.);
#ifdef USE_INSTANCING
 kW=instanceMatrix*kW;
#endif
 kW=modelMatrix*kW;
#ifdef K_LEAF
 vLeaf=aVC; { float ph=dot(kW.xz,vec2(.11,.07)); float g=.6+.4*sin(uTime*.6+ph); float w=aVC.r*aVC.r*uWind*g; vec3 d=vec3(sin(uTime*1.3+ph*3.)+.4*sin(uTime*3.1+aVC.g*9.),.25*sin(uTime*2.2+aVC.g*12.),cos(uTime*1.1+ph*2.)+.4*cos(uTime*2.7+aVC.g*8.))*.16*w; d+=vec3(sin(uTime*7.+aVC.g*40.),cos(uTime*8.+aVC.g*31.),sin(uTime*6.+aVC.g*23.))*.012*uWind*aVC.r; kW.xyz+=d; 
  #ifdef USE_INSTANCING
   transformed+=(inverse(mat3(modelMatrix)*mat3(instanceMatrix))*d);
  #else
   transformed+=inverse(mat3(modelMatrix))*d;
  #endif
 }
#endif
 vWP=kW.xyz;
`,ag=`
#ifdef K_GRASS
 if(uStage<-.001&&vWP.x>26.45&&vWP.x<38.15&&vWP.z>21.15&&vWP.z<51.85) discard;
#endif
#if defined(K_TINT)&&!defined(K_ROAD)&&!defined(K_FLATC)
 if(uSec>.5&&dot(uClipA.xyz,vWP)>uClipA.w-30.) discard;
#endif
if(dot(uClipA.xyz,vWP)>uClipA.w||dot(uClipB.xyz,vWP)>uClipB.w) discard;`,Ly=`
#if defined(K_GRASS)||defined(K_GROUND)
 uniform float uStage;
#endif
uniform float uTime,uSec,uCapK,uWet,uRain,uDry,uFogD,uCloud,uHiK,uNight,uMaket; uniform vec4 uClipA,uClipB; uniform vec3 uSunDir,uSunCol,uFogCol,uFogSun; uniform sampler2D uNoise; varying vec3 vWP;
#ifdef K_ID
 flat varying vec4 vSt; varying vec3 vFn; flat varying float vBase;
#endif
#ifdef K_UV
 varying vec2 vUvM;
#endif
#ifdef K_LEAF
 varying vec4 vLeaf; uniform vec3 uLeafTint; uniform float uLeafTr;
#endif
#ifdef K_TINT
 varying vec3 vTint;
#endif
#ifdef K_SURF
 uniform sampler2D tC,tN,tO; uniform vec3 uAvg,uTint; uniform vec4 uSf; uniform vec4 uSg; // uSf: 1/m, kontras, rough, mean rough ; uSg: normal, kotor, makro, porositas
#endif
#ifdef K_GROUND
 #define KL 30
 uniform float uRefl; uniform sampler2D tRefl; uniform mat4 uReflM;
 uniform vec4 uLampP[KL]; uniform vec3 uLampC[KL]; int kRegion(vec3 p){ if(p.x>19.&&p.x<40.){ if(p.z>22.&&p.z<52.) return uStage<1.5?3:0; if(p.z>=52.&&p.z<82.) return 2; } if(p.x>1.&&p.x<19.&&p.z>22.&&p.z<82.) return 1; return 3; }
#endif
uniform vec4 uCap; // rgb warna potongan, a jenis arsir
float kAO=1.; float kSkyV=1.; float kPud=0.; float kMask=1.;
vec3 kNormal(vec3 N,vec3 m,vec2 uvv){ vec3 p0=dFdx(vWP),p1=dFdy(vWP); vec2 t0=dFdx(uvv),t1=dFdy(uvv); vec3 wn=normalize((vec4(N,0.)*viewMatrix).xyz); vec3 a=cross(p1,wn),b=cross(wn,p0); vec3 T=a*t0.x+b*t1.x,Bt=a*t0.y+b*t1.y; float d=max(dot(T,T),dot(Bt,Bt)); float s=d==0.?0.:inversesqrt(d); vec3 r=normalize(T*s*m.x+Bt*s*m.y+wn*m.z); return normalize((viewMatrix*vec4(r,0.)).xyz); }
float kRipple(vec2 p,out vec2 g){ g=vec2(0.); for(int i=0;i<2;i++){ vec2 q=p*(i==0?2.3:3.7)+float(i)*7.3; vec2 c=floor(q),f=fract(q)-.5; float h=fract(sin(dot(c,vec2(12.98,78.23)))*43758.5); vec2 o=(vec2(h,fract(h*57.))-.5)*.5; float t=fract(uTime*(.8+h*.5)+h*9.); vec2 d=f-o; float r=length(d); float w=sin((r-t*.45)*55.)*smoothstep(.09,0.,abs(r-t*.45))*(1.-t); g+=d/max(r,.01)*w; } return 0.; }
vec3 kFog(vec3 c){ vec3 v=vWP-cameraPosition; float d=length(v); v/=d; float h=exp(-max(0.,min(vWP.y,cameraPosition.y))*.012); float f=1.-exp(-pow(d*uFogD*h,1.25)); vec3 fc=mix(uFogCol,uFogSun,pow(max(dot(v,uSunDir),0.),6.)*.75); return mix(c,fc,f*(1.-uMaket)); }
//GI
`,Iy="uniform vec3 uSunColor; uniform float uLampOn; vec4 giCoord(vec3 p,vec3 n){return vec4(0.);} vec4 giSkyRaw(vec4 t){return vec4(0.);} float giSkyEval(vec4 s,float w,vec3 n){return 1.;} vec3 giSunT(vec4 t,vec3 n){return vec3(.02)*(1.-n.y);} vec3 giLampT(vec4 t,vec3 n){return vec3(0.);}",Dy=`
#ifdef K_SURF
 { vec2 uvv=vUvM*uSf.x; vec3 c=texture2D(tC,uvv).rgb; vec3 o=texture2D(tO,uvv).rgb;
  #ifdef K_GROUND
   vec2 uv2=mat2(.8,.6,-.6,.8)*vUvM*uSf.x*.31+.37; float bl=smoothstep(.35,.65,texture2D(uNoise,vWP.xz*.021).r); vec3 c2=texture2D(tC,uv2*2.1).rgb; c=mix(c,c2,bl); o=mix(o,texture2D(tO,uv2*2.1).rgb,bl);
  #endif
  vec3 wn0=normalize((vec4(normalize(vNormal),0.)*viewMatrix).xyz); vec2 mp=abs(wn0.y)>.6?vWP.xz:vec2(vWP.x+vWP.z,vWP.y*.6);
  vec4 nz=texture2D(uNoise,mp*.037), nf=texture2D(uNoise,mp*.23+.3);
  vec3 al=uTint*mix(vec3(1.),c/max(uAvg,vec3(.02)),uSf.y); al*=1.+(nz.r-.5)*.5*uSg.z+(nf.g-.5)*.22*uSg.z;
  #ifdef K_TINT
   #ifndef K_ROAD
   al*=vTint;
   #endif
  #endif
  float ro=clamp(o.g/max(uSf.w,.05)*uSf.z+(nz.b-.5)*.16*uSg.z,.04,1.); kAO=mix(1.,o.r,.8);
  #ifdef K_WALL
   { float spl=exp(-max(vWP.y,0.)*2.2)*(.55+.9*nf.b); float stk=smoothstep(.52,.9,texture2D(uNoise,vec2((vWP.x+vWP.z)*.42,vWP.y*.018)).g)*smoothstep(6.2,3.,vWP.y)*.0+smoothstep(.5,.95,texture2D(uNoise,vec2((vWP.x+vWP.z)*.55,vWP.y*.02+.4)).a)*smoothstep(1.5,6.,vWP.y); float dirt=clamp(spl*.75+stk*.5,0.,1.)*uSg.y; al=mix(al,al*vec3(.52,.46,.38),dirt); ro=mix(ro,.92,dirt*.6); }
  #endif
  #ifdef K_METAL
   { vec2 sq=abs(wn0.y)>.5?vec2(vUvM.x*.37,vUvM.y*.021):vec2((vWP.x+vWP.z)*.5,vWP.y*.03); float st=smoothstep(.45,.95,texture2D(uNoise,sq).g*.7+nz.b*.4); al=mix(al,al*vec3(.62,.58,.54),st*uSg.y); ro=clamp(ro+st*uSg.y*.25,.05,1.); }
  #endif
  #ifdef K_RUST
   { float ht=vWP.y; float u=vUvM.x; float n1=texture2D(uNoise,vec2(u*1.15,ht*.028)).g, n2=texture2D(uNoise,vec2(u*4.3,ht*.11)+.21).b, n3=texture2D(uNoise,vec2(u*.6,ht*.6)+.53).r;
     float sk=smoothstep(.56,.9,n1*.68+n2*.32); float c=fract((ht-.55)/1.571); float st=sk*exp(-(1.-c)*1.6)*(.55+.45*n3);
     float pat=smoothstep(.6,.76,texture2D(uNoise,vec2(u*.17,ht*.11)+.7).r*.62+n2*.2+n3*.18)*smoothstep(3.5,8.5,ht); float bs=smoothstep(1.7,.6,ht)*(.45+.55*n2);
     float r=clamp(st*1.15+pat*.95+bs*.7,0.,1.)*uSg.y; vec3 rc=mix(vec3(.42,.16,.05),vec3(.2,.08,.03),n3)*(.8+.4*nf.b); al=mix(al,rc,r); ro=mix(ro,.88,r); }
  #endif
  #ifdef K_PEEL
   { vec2 q=vec2(vWP.x+vWP.z,vWP.y); float pn=texture2D(uNoise,q*.21).g*.65+texture2D(uNoise,q*.9+.37).b*.35; float b=smoothstep(.5,.535,pn); al=mix(al,vec3(.24,.42,.62)*(.85+.3*nz.r),b*uSg.y); ro=mix(ro,.62,b*uSg.y); }
  #endif
  #ifdef K_FLOOR
   { vec2 j=abs(fract((vWP.xz-vec2(19.,22.))/vec2(5.25,6.))-.5)*vec2(5.25,6.); float jt=smoothstep(.012,.004,min(j.x<.1?abs(j.x):1.,j.y<.1?abs(j.y):1.)); jt=max(smoothstep(.006,.002,abs(fract((vWP.x-19.)/5.25+.5)-.5)*5.25),smoothstep(.006,.002,abs(fract((vWP.z-22.)/6.+.5)-.5)*6.)); al*=1.-jt*.6; float tr=smoothstep(.55,.8,texture2D(uNoise,vec2(vWP.x*.19,vWP.z*.013)).r)*.22; al*=1.-tr; ro=clamp(ro+tr*.4+jt*.4,.05,1.); }
  #endif
  #ifdef K_WIN
   if(abs(wn0.y)<.4){ vec2 w=vec2(dot(vWP.xz,vec2(wn0.z,-wn0.x)),vWP.y); vec2 wc=floor(w/vec2(2.6,3.)); float sel=fract(sin(dot(wc,vec2(12.9898,78.233))+floor(wn0.x*2.5+.5)*3.1)*43758.5453); vec2 f=vec2(fract(w.x/2.6)*2.6-1.3,mod(w.y,3.)-1.55); float win=step(abs(f.x),.5)*step(abs(f.y),.55)*step(.55,sel); float fr=win*(1.-step(abs(f.x),.49)*step(abs(f.y),.54)); al=mix(al,vec3(.03,.04,.045),win*(1.-fr)); al=mix(al,vec3(.6),fr); ro=mix(ro,.12,win*(1.-fr)); kWinE=win*(1.-fr)*step(.74,sel); }
  #endif
  #ifdef K_ROAD
   { float ax=abs(vUvM.x); float hw=vTint.r; float lane=smoothstep(.07,.05,ax)*step(.5,fract(vUvM.y/6.))*step(3.4,hw)*vTint.g; float ed=smoothstep(.07,.05,abs(ax-hw+.35))*step(3.6,hw)*vTint.g; float wr=texture2D(uNoise,vUvM*vec2(.3,.05)).g; float mkk=max(lane,ed)*smoothstep(.25,.5,wr); al=uTint*mix(vec3(1.),c/max(uAvg,vec3(.02)),uSf.y)*(1.+(nz.r-.5)*.5); float tr=exp(-pow((ax-hw*.5)/.8,2.))*.16; al*=1.-tr; al=mix(al,vec3(.55),mkk*.8); float de=smoothstep(hw-.9,hw,ax+ (nf.r-.5)*1.2); al=mix(al,vec3(.16,.125,.085),de*.8); ro=mix(ro,.95,de); }
  #endif
  #ifdef K_GRASS
   al=mix(al,al*vec3(1.35,1.02,.55)*1.05,uDry*.62*smoothstep(.2,.75,nz.a+.12)); 
  #endif
  diffuseColor.rgb=al; kSurfR=ro; }
#elif defined(K_TINT)
 diffuseColor.rgb*=vTint;
#endif
#ifdef K_LEAF
 { float r=vLeaf.g; vec3 l=diffuseColor.rgb*uLeafTint; l*=.72+.5*r; l=mix(l,l*vec3(1.28,1.05,.6),uDry*.35*r); diffuseColor.rgb=l; kAO=mix(.35,1.,vLeaf.b); }
#endif
`,Fy=`
#ifdef K_SURF
 roughnessFactor=kSurfR;
#endif
 vec3 kWN=normalize((vec4(normalize(vNormal)*(gl_FrontFacing?1.:-1.),0.)*viewMatrix).xyz);
 kFace=gl_FrontFacing?1.:-1.;
 #ifdef K_LEAF
 kFace=1.; kWN=normalize((vec4(normalize(vNormal),0.)*viewMatrix).xyz);
 #endif
 vec3 kGP=vWP;
 #ifdef K_ID
  if(vBase>8.9){
   #ifdef K_SHEET
    kGP+=normalize(vFn)*.55;
   #else
    kGP.y-=.55;
   #endif
  }
 #endif
 kGT=giCoord(kGP,kWN); kGS=giSkyRaw(kGT); { float sv=giSkyEval(kGS,kGT.w,vec3(0.,1.,0.)); kExp=smoothstep(.42,.75,sv); float w=uWet*kExp;
   #ifdef K_LEAF
    roughnessFactor=mix(roughnessFactor,.3,w); diffuseColor.rgb*=mix(1.,.78,w);
   #else
   if(w>.001){ float up=smoothstep(.75,.98,kWN.y); float por=
    #ifdef K_SURF
     uSg.w;
    #else
     .35;
    #endif
    diffuseColor.rgb*=mix(1.,mix(1.,.36,por),w); roughnessFactor=mix(roughnessFactor,max(.12,roughnessFactor*.42),w*(.55+.45*up));
    #ifdef K_GROUND
     float pn=texture2D(uNoise,vWP.xz*.055).r*.62+texture2D(uNoise,vWP.xz*.31).g*.38; kPud=smoothstep(.50,.60,pn)*up*w; roughnessFactor=mix(roughnessFactor,.035,kPud); diffuseColor.rgb*=mix(1.,.62,kPud);
    #endif
   }
   #endif
 }
`,Ny=`
#ifdef K_ID
 { float ft=length(fwidth(vWP)); normal=normalize(mix(normal,normalize((viewMatrix*vec4(vFn*kFace,0.)).xyz),smoothstep(.035,.11,ft))); }
#endif
#ifdef K_SURF
 { vec3 m=texture2D(tN,vUvM*uSf.x).xyz*2.-1.; m.xy*=uSg.x*(1.-kPud); 
  #ifdef K_CORR
   { float fd=1.-smoothstep(25.,90.,length(vWP-cameraPosition)); m.x+=cos(vUvM.x*25.133)*.5*fd; }
  #endif
  normal=kNormal(normal,m,vUvM); }
#endif
#ifndef K_LEAF
 if(uRain>.01&&kWN.y>.7&&kExp>.3){ vec2 g; kRipple(vWP.xz,g); normal=normalize(normal+(viewMatrix*vec4(g.x,0.,g.y,0.)).xyz*.22*uRain*kExp*(.3+.7*kPud)); }
#endif
`,ky=`
 { vec3 wN=normalize((vec4(geometryNormal,0.)*viewMatrix).xyz); vec3 wV=normalize(cameraPosition-vWP); float a2=kAO; float sk=giSkyEval(kGS,kGT.w,wN); vec3 gE=uSunColor*giSunT(kGT,wN); if(uLampOn>0.) gE+=uLampOn*giLampT(kGT,wN);
   iblIrradiance*=sk*a2; irradiance*=sk*a2; irradiance+=gE*a2; vec3 rf=normalize(mix(reflect(-wV,wN),wN,roughnessFactor*roughnessFactor)); float so=giSkyEval(kGS,kGT.w,rf); so*=mix(smoothstep(0.,.6,so),1.,roughnessFactor);
   float nv=clamp(dot(geometryNormal,geometryViewDir),0.,1.); float sa=clamp(pow(nv+a2,exp2(-16.*roughnessFactor-1.))-1.+a2,0.,1.); radiance=(radiance*so+gE*RECIPROCAL_PI*.6)*sa;
  #ifdef K_GROUND
   if(uRefl>.5){ vec4 rc=uReflM*vec4(vWP,1.); vec2 ru=rc.xy/rc.w+wN.xz*vec2(.05,.09)*(1.-kPud*.6); float fk=uWet*kExp*max(kPud*.96,.42*smoothstep(.62,.2,roughnessFactor));
    #ifdef K_FLOOR
     fk=max(fk,.62*(1.-smoothstep(.25,.75,roughnessFactor)));
    #endif
    float ld=clamp(roughnessFactor*11.,0.,5.); vec3 rr=min(textureLod(tRefl,ru,ld).rgb,vec3(30.)); if(abs(ru.x-.5)<.5&&abs(ru.y-.5)<.5) radiance=mix(radiance,rr,clamp(fk,0.,1.)); }
   { int rg=kRegion(vWP); float al=max(roughnessFactor*roughnessFactor,.004); float a4=al*al; float fr=.04+.96*pow(1.-nv,5.); vec3 acc=vec3(0.); for(int i=0;i<KL;i++){ vec4 l=uLampP[i]; int lg=int(l.w+.5); if(lg!=rg&&!(lg==4&&rg==3)) continue; vec3 L=l.xyz-vWP; float d2=dot(L,L); L*=inversesqrt(d2); if(lg==4) irradiance+=uLampC[i]*L.y*L.y*L.y*uNight*uLampOn*a2/d2; vec3 H=normalize(L+wV); float nh=max(dot(wN,H),0.); float dn=nh*nh*(a4-1.)+1.; float D=min(a4/(3.14159*dn*dn),900.); acc+=uLampC[i]*(D*max(L.y,0.)/d2); } radiance+=acc*fr*.25/max(nv,.12)*(uLampOn*(rg==3?uNight:1.))/max(.04+.96*pow(1.-nv,5.),.04); }
  #endif
 }
`,Uy=`
 { 
 #ifdef K_ID
  if(vSt.a>.004&&vSt.a<.998){ float fr=pow(1.-abs(dot(normalize(vNormal),normalize(vViewPosition))),2.); float pu=.75+.25*sin(uTime*3.2); outgoingLight=mix(outgoingLight,vSt.rgb*vSt.rgb*uCapK*2.6*(.5+fr*1.2)*pu,vSt.a*uHiK*(.62+.3*fr)); }
 #endif
 outgoingLight+=vec3(1.,.72,.4)*kWinE*uNight*(.25+.5*fract(vWP.y*.33+floor(vWP.x*.13)*.37)); outgoingLight=kFog(outgoingLight); kMask=1.;
 if(uSec>.5&&!gl_FrontFacing&&uCap.a>=0.){ vec4 pl=dot(uClipA.xyz,uClipA.xyz)>.5?uClipA:uClipB; vec3 rd=normalize(vWP-cameraPosition); float tt=(pl.w-dot(pl.xyz,cameraPosition))/dot(pl.xyz,rd); vec3 q=cameraPosition+rd*tt; vec2 h=abs(pl.y)>.5?q.xz:vec2(q.x+q.z,q.y); float l=0.; float aa=fwidth(h.x)+fwidth(h.y);
   if(uCap.a>.5&&uCap.a<1.5){ l=smoothstep(aa,0.,abs(fract((h.x+h.y)*7.)-.5)/7.-.012)*.5; } else if(uCap.a>1.5){ vec2 s=fract(h*vec2(9.,9.)+floor(h.y*9.)*.37)-.5; l=smoothstep(.16,.1,length(s+vec2(sin(floor(h.x*9.)*4.),cos(floor(h.y*9.)*5.))*.2))*.4; }
   outgoingLight=mix(uCap.rgb,vec3(.02),l)*uCapK; 
  #ifdef K_ID
   if(vSt.a>.004&&vSt.a<.998) outgoingLight=mix(outgoingLight,vSt.rgb*vSt.rgb*uCapK,.8*vSt.a);
  #endif
   kMask=0.; }
 }
`;ot.shadowmap_pars_fragment=ot.shadowmap_pars_fragment.replace("sunShadowMatrix[ cascadeOffset + i ] * shadowWorldPosition","kShC( sunShadowMatrix[ cascadeOffset + i ], vSunShadowWorldPosition.xyz, vSunShadowWorldNormal, sunLightShadow.shadowNormalBias, sunLightShadow.shadowMapSize.x )").replace("#if NUM_SUN_LIGHT_SHADOWS > 0",`#if NUM_SUN_LIGHT_SHADOWS > 0
 vec4 kShC( mat4 m, vec3 p, vec3 n, float nb, float sz ){ float tx = 1. / ( 2. * length( vec3( m[0][0], m[1][0], m[2][0] ) ) * sz ); return m * vec4( p + n * tx * nb, 1. ); }`);var Oy=ot.lights_fragment_begin,By="float kCl(){ return 1.-uCloud*smoothstep(.38,.7,texture2D(uNoise,vWP.xz*.0021+uTime*vec2(.0011,.0006)).r); }";function Ei(s,e={}){let t=s.defines=Object.assign(s.defines||{},{});e.id&&(t.K_ID=""),(e.uv||e.surf)&&(t.K_UV=""),e.surf&&(t.K_SURF=""),e.leaf&&(t.K_LEAF=""),e.tint&&(t.K_TINT="");for(let r of e.flags||[])t["K_"+r]="";let n=Object.assign({uCap:{value:e.cap||new tt(.12,.12,.13,0)}},e.uniforms||{});s.userData.k=n,s.onBeforeCompile=r=>{Object.assign(r.uniforms,Fe,n,Ro.uniforms,{uSunColor:Fe.uSunCol,uLampOn:Fe.uLampOn}),r.vertexShader=r.vertexShader.replace("#include <common>",`#include <common>
`+sg).replace("#include <displacementmap_vertex>",`#include <displacementmap_vertex>
`+rg).replace("#include <shadowmap_vertex>",`#include <shadowmap_vertex>
#if defined(K_ID)&&defined(USE_SHADOWMAP)&&NUM_SUN_LIGHT_SHADOWS>0
 vSunShadowWorldNormal=normalize(vFn); vSunShadowWorldPosition.xyz+=normalize(vFn)*.035;
#endif
`);let a=r.fragmentShader.replace("#include <common>",`#include <common>
`+Ly.replace("//GI",`vec4 kGT,kGS; float kFace=1.; float kSurfR=.5; float kWinE=0.; float kExp=1.;
`+(Ro.on?Ro.glsl:Iy)+`
`+By));a=a.replace("#include <clipping_planes_fragment>",ag).replace("#include <color_fragment>",`#include <color_fragment>
`+Dy).replace("#include <metalnessmap_fragment>",`#include <metalnessmap_fragment>
`+Fy).replace("#include <clearcoat_normal_fragment_begin>",Ny+`
#include <clearcoat_normal_fragment_begin>`);let o=Oy.replace(/(directLight\.color \*= \( directLight\.visible && receiveShadow \) \? getSunShadow\([^;]*;)/,"$1").replace(/getSunLightInfo\( sunLight, directLight \);/,`getSunLightInfo( sunLight, directLight ); directLight.color*=kCl()*smoothstep(-.01,.13,dot(normalize(vNormal)*kFace,directLight.direction));
#ifdef K_ID
 directLight.color*=smoothstep(-.06,.05,dot(normalize(vFn),transformDirectionByInverseViewMatrix(directLight.direction,viewMatrix)));
#endif
`);e.leaf&&(o=o.replace(/(getSunShadow[\s\S]*?#endif\s*)(RE_Direct\( directLight, geometryPosition, geometryNormal)/,`$1 reflectedLight.directDiffuse+=directLight.color*material.diffuseColor*RECIPROCAL_PI*uLeafTr*(max(0.,-dot(geometryNormal,directLight.direction))*.8+.35*pow(max(0.,dot(-geometryViewDir,directLight.direction)),4.)+.12)*vec3(1.05,1.12,.55);
 $2`)),a=a.replace("#include <lights_fragment_begin>",o).replace("#include <lights_fragment_maps>",`#include <lights_fragment_maps>
`+ky).replace("#include <opaque_fragment>",Uy+`
#include <opaque_fragment>
`+(e.transparent?"":"gl_FragColor.a=kMask;")).replace("#include <fog_fragment>",""),e.frag&&(a=e.frag(a)),r.fragmentShader=a};let i=JSON.stringify([Object.keys(t),e.key||"",Ro.on,!!e.transparent,!!e.leaf]);return s.customProgramCacheKey=()=>i,s}function ua(s={}){let e=new Yr({depthPacking:Nl,side:s.side??en});s.map&&(e.map=s.map,e.alphaTest=s.alphaTest||.4);let t=e.defines={};s.id&&(t.K_ID=""),s.leaf&&(t.K_LEAF=""),e.onBeforeCompile=i=>{Object.assign(i.uniforms,Fe),i.vertexShader=i.vertexShader.replace("#include <common>",`#include <common>
`+sg).replace("#include <displacementmap_vertex>",`#include <displacementmap_vertex>
`+rg),i.fragmentShader=i.fragmentShader.replace("#include <common>",`#include <common>
varying vec3 vWP; uniform vec4 uClipA,uClipB; uniform float uClipSh;`).replace("#include <clipping_planes_fragment>",`#include <clipping_planes_fragment>
`+ag),i.uniforms.uClipSh={value:1}};let n="dep"+JSON.stringify(Object.keys(t))+!!s.map;return e.customProgramCacheKey=()=>n,e}var og=s=>new Ve(s),lt=(s,e)=>{let t=og(s);return new tt(t.r,t.g,t.b,e)},zy={concrete:["concrete","#a8a49a",.88,0,{n:1,k:.8,d:.3,m:.6,por:.9,cap:lt("#8f8a80",2)}],floor:["concrete_floor","#9d9b94",.42,0,{n:.5,k:.7,d:0,m:.8,por:.6,flags:["FLOOR","GROUND"],cap:lt("#8f8a80",2)}],floorOld:["concrete_floor","#8b8880",.6,0,{n:.8,k:1,d:0,m:1,por:.7,flags:["GROUND"],cap:lt("#8f8a80",2)}],plaster:["plaster","#d8d0bd",.86,0,{n:.6,k:.7,d:.55,m:.35,por:.6,flags:["WALL"],cap:lt("#b5573a",1)}],plasterOld:["plaster","#c9c4b2",.9,0,{n:.8,k:1,d:.9,m:.7,por:.7,flags:["WALL"],cap:lt("#8c5a48",1)}],plasterW:["plaster","#dcdad2",.86,0,{n:.6,k:.7,d:.6,m:.35,por:.6,flags:["WALL"],cap:lt("#8c5a48",1)}],steel:["metal_paint","#7f8a9c",.42,.15,{n:.25,k:.5,d:.25,m:.3,por:.1,flags:["METAL"],cap:lt("#1c2733",0)}],steelOld:["metal_paint","#6d747c",.55,.2,{n:.4,k:.8,d:.7,m:.5,por:.1,flags:["METAL"],cap:lt("#1c2733",0)}],galv:["metal_galv","#b4b9bc",.42,.75,{n:.3,k:.7,d:.3,m:.4,por:.05,flags:["METAL"],cap:lt("#39434d",0)}],rebar:["metal_old","#6b4a38",.75,.4,{n:.3,k:.6,d:0,m:.4,por:.2,cap:lt("#c2402a",0)}],zinc:["metal_galv","#c3c8ca",.44,.5,{n:.2,k:.55,d:.25,m:.45,por:.05,flags:["METAL","SHEET"],cap:lt("#2b5f8f",0)}],zincW:["metal_paint","#c5ccd0",.4,.25,{n:.2,k:.5,d:.4,m:.3,por:.05,flags:["METAL","SHEET"],cap:lt("#2b5f8f",0)}],zincOld:["metal_old","#a6a69f",.58,.35,{n:.4,k:.55,d:.6,m:.6,por:.1,flags:["METAL","SHEET"],cap:lt("#47586a",0)}],doorP:["metal_paint","#78839a",.4,.15,{n:.25,k:.5,d:.5,m:.3,por:.05,flags:["METAL"],cap:lt("#1c2733",0)}],gateP:["metal_paint","#39434b",.45,.2,{n:.3,k:.5,d:.3,m:.3,por:.05,flags:["METAL"],cap:lt("#1c2733",0)}],frame:["metal_paint","#33383d",.38,.3,{n:.2,k:.3,d:0,m:.2,por:.05,cap:lt("#1c2733",0)}],doorW:["metal_paint","#7d8794",.5,.1,{n:.2,k:.4,d:0,m:.2,por:.1,cap:lt("#1c2733",0)}],pvc:["metal_paint","#d8d9d5",.35,0,{n:.1,k:.3,d:.3,m:.2,por:.05,cap:lt("#888888",0)}],paving:["paving","#8f8c86",.85,0,{n:1,k:1,d:0,m:.7,por:.85,flags:["GROUND"],cap:lt("#8f8a80",2)}],asphalt:["asphalt","#55565a",.9,0,{n:1,k:.9,d:0,m:.8,por:.7,flags:["GROUND"]}],soil:["soil","#7a6349",.95,0,{n:1,k:1,d:0,m:.8,por:.9,flags:["GROUND"],cap:lt("#6b543c",2)}],grass:["grass","#4f6330",.95,0,{n:.7,k:1,d:0,m:1,por:.5,flags:["GROUND","GRASS"]}],tankR:["metal_paint","#dcded9",.5,.12,{n:.25,k:.45,d:.95,m:.45,por:.1,flags:["METAL","RUST"],cap:lt("#3a3f44",0)}],tankW:["metal_paint","#e0e2dd",.46,.12,{n:.22,k:.45,d:.42,m:.35,por:.1,flags:["METAL","RUST"],cap:lt("#3a3f44",0)}],rustS:["metal_old","#6a3e27",.78,.35,{n:.45,k:.8,d:.3,m:.6,por:.2,flags:["METAL"],cap:lt("#5a2f1c",0)}],rustP:["metal_old","#7a4429",.7,.35,{n:.4,k:.8,d:.3,m:.6,por:.2,flags:["METAL"],cap:lt("#5a2f1c",0)}],bundW:["plaster","#53575b",.9,0,{n:.8,k:.9,d:.85,m:.8,por:.7,flags:["WALL","PEEL"],cap:lt("#6c6f72",1)}],steelB:["metal_paint","#6a93b6",.55,.15,{n:.3,k:.5,d:.55,m:.5,por:.1,flags:["METAL","RUST"],cap:lt("#1c2733",0)}],steelW:["metal_paint","#d4d7d3",.48,.12,{n:.25,k:.5,d:.3,m:.35,por:.1,flags:["METAL"],cap:lt("#1c2733",0)}],ladY:["metal_paint","#c9a84a",.5,.15,{n:.2,k:.4,d:.35,m:.3,por:.1,flags:["METAL"],cap:lt("#5a4a1c",0)}],wood:["concrete","#9c7650",.85,0,{n:.6,k:.35,d:.3,m:.9,por:.8,cap:lt("#6b4f33",1)}],ibc:["plaster","#e2e1da",.42,0,{n:.1,k:.15,d:.2,m:.3,por:.1,cap:lt("#9a9890",0)}],ibcY:["plaster","#d9b64a",.4,0,{n:.1,k:.15,d:.2,m:.3,por:.1,cap:lt("#8a7020",0)}],drumB:["metal_paint","#2f5e6c",.45,.3,{n:.2,k:.4,d:.4,m:.4,por:.1,flags:["METAL"],cap:lt("#1c2733",0)}],drumG:["metal_paint","#3c6b4f",.45,.3,{n:.2,k:.4,d:.4,m:.4,por:.1,flags:["METAL"],cap:lt("#1c2733",0)}],tarp:["plaster","#b54a2e",.8,0,{n:.3,k:.3,d:.3,m:.6,por:.4,cap:lt("#7a2f1c",0)}],machY:["metal_paint","#e0a11b",.4,.2,{n:.2,k:.4,d:.3,m:.3,por:.05,flags:["METAL"],cap:lt("#5a4a1c",0)}],tyre:["asphalt","#232425",.85,0,{n:.4,k:.4,d:0,m:.5,por:.2,cap:lt("#111111",0)}],brickE:["plaster","#8c5b43",.9,0,{n:.9,k:.6,d:.6,m:.8,por:.7,flags:["WALL"],cap:lt("#8c5a48",1)}],plywood:["concrete","#b8915f",.78,0,{n:.35,k:.25,d:.25,m:.7,por:.6,cap:lt("#8a6a40",1)}],roofCtx:["metal_old","#b5b3ac",.6,.25,{n:.4,k:.9,d:.7,m:.9,por:.1,flags:["METAL","CORR"],tint:1,cap:lt("#47586a",0)}],houseCtx:["plaster","#d8d2c4",.9,0,{n:.6,k:.8,d:.9,m:.7,por:.6,flags:["WALL","WIN"],tint:1,cap:lt("#8c5a48",1)}],road:["asphalt","#5a5b5e",.88,0,{n:1,k:.9,d:0,m:.8,por:.7,flags:["GROUND","ROAD"],tint:1}],soilCtx:["soil","#86715a",.95,0,{n:1,k:.9,d:0,m:1,por:.9,flags:["GROUND","FLATC"],tint:1}],wallCtx:["plaster","#cfcabf",.9,0,{n:.6,k:.8,d:.9,m:.7,por:.6,flags:["WALL"],tint:1,cap:lt("#8c5a48",1)}],tileCtx:["rooftile","#a5573a",.85,0,{n:1,k:1,d:0,m:.8,por:.6,tint:1,cap:lt("#8c4a34",1)}]};async function cg(s,e=()=>{}){let t=Is("tex/index.json"),n=new ti,i={},r={},a=[],o=(u,h,d)=>{let f=u+h;if(i[f])return i[f];let p;a.push(new Promise(g=>p=g));let v=n.load(la(`tex/${{high:"2k",med:"1k",low:"512"}[s]}/${u}_${h}.webp`),()=>{e(),p(v)},void 0,()=>p(null));return v.wrapS=v.wrapT=Rn,v.anisotropy=s==="high"?8:4,d&&(v.colorSpace=jt),i[f]=v};for(let[u,[h,d,f,p,v]]of Object.entries(zy)){let g=t[h]||{meters:2,avg:[.5,.5,.5],rough:.6},m=new pn({color:16777215,roughness:f,metalness:p});m.name=u;let _={tC:{value:o(h,"c",!0)},tN:{value:o(h,"n")},tO:{value:o(h,"orm")},uAvg:{value:new q(...g.avg)},uTint:{value:og(d)},uSf:{value:new tt(1/g.meters,v.k,f,g.rough||.6)},uSg:{value:new tt(v.n,v.d,v.m,v.por)}};Ei(m,{id:!v.noid&&!v.tint&&!["asphalt","grass","gravel"].includes(u),surf:1,tint:v.tint,flags:v.flags,uniforms:_,cap:v.cap,key:u.length&&(v.flags||[]).join()+(v.tint?"t":"")}),m.userData.slot=h,m.userData.tx=[_.tC.value,_.tN.value,_.tO.value],r[u]=m}let c=(u,h,d={})=>{let f=new(d.phys?mn:pn)(h);return f.name=u,r[u]=Ei(f,{id:1,cap:d.cap||lt("#222222",0),transparent:h.transparent,key:u}),f};c("glass",{color:1780272,roughness:.06,metalness:0,transparent:!0,opacity:.55,envMapIntensity:1}),c("fibre",{color:13227727,roughness:.5,transparent:!0,opacity:.82}),c("mark",{color:14211282,roughness:.8}),c("pond",{color:3425823,roughness:.16,metalness:0,envMapIntensity:.55}),c("markY",{color:14263572,roughness:.6});let l=new pn({color:10470365,transparent:!0,opacity:.1,depthWrite:!1,side:en,roughness:1});return r.ghost=Ei(l,{id:1,transparent:!0,key:"ghost",frag:u=>u.replace("#include <opaque_fragment>",`{ float fr=pow(1.-abs(dot(normalize(vNormal),normalize(vViewPosition))),2.); outgoingLight=vec3(.5,.75,.95)*uCapK*(.35+fr*.9); diffuseColor.a=.045+fr*.22; }
#include <opaque_fragment>`)}),r._idx=t,r._wait=Promise.all(a),r}var Yl=class{constructor(e){this.h=Math.ceil((e+1)/256),this.d=new Uint8Array(256*this.h*4),this.t=new gi(this.d,256,this.h),this.t.needsUpdate=!0,Fe.uIdT.value=this.t,this.hid=new Set,this.hi=new Map}hide(e,t){for(let n of e)t?this.hid.add(n):this.hid.delete(n);this.flush()}light(e){this.hi=e,this.flush()}flush(){this.d.fill(0);for(let[e,[t,n]]of this.hi){let i=new Ve(t),r=[i.r,i.g,i.b].map(a=>Math.sqrt(a)*255);this.d.set([r[0],r[1],r[2],Math.max(2,Math.min(250,n*250))],e*4)}for(let e of this.hid)this.d[e*4+3]=255;this.t.needsUpdate=!0}};var Jl=new $e,yd=new $e,Md=new q,$l=new q,ai=new q,Sd=[new q,new q,new q,new q],wd=[new q,new q,new q,new q],ha=[new q,new q,new q,new q,new q,new q,new q,new q],rs=2,Gy=.1,Zl=class extends Rs{constructor(){super(new ni(-5,5,5,-5,.5,500)),this.isSunLightShadow=!0,this.mapSize.set(1024,1024),this._cameras=[],this._matrices=[],this._frustums=[],this._cascadeSplits=new Array(rs+1).fill(0),this._cascadeData=[],this._viewportCount=rs,this._frameExtents.set(2,1);for(let e=0;e<rs;e++)this._cameras.push(new ni),this._matrices.push(new $e),this._frustums.push(new Pi),this._cascadeData.push(new tt);for(;this._viewports.length<rs;)this._viewports.push(new tt)}getCamera(e=0){return this._cameras[e]}getMatrix(e=0){return this._matrices[e]}getFrustum(e=0){return this._frustums[e]}updateMatrices(e,t){if(t===void 0)return;let n=Math.min(.25,(Math.ceil(this.radius)+1)/this.mapSize.x),i=Math.min(.25,(Math.ceil(this.radius)+1)/this.mapSize.y);for(let g=0;g<rs;g++)this._viewports[g].set(g+n,i,1-2*n,1-2*i);let r=this.mapSize.x*(1-2*n),a=this.mapSize.y*(1-2*i),o=Math.min(r,a),c=this.camera,l=t.near,u=Math.max(l+1e-6,Math.min(c.far,t.far)),h=this._cascadeSplits;h[0]=l;for(let g=1;g<rs;g++){let m=g/rs,_=l+(u-l)*m,w=l>0?l*Math.pow(u/l,m):_;h[g]=(_+w)*.5}h[rs]=u,Md.setFromMatrixPosition(e.matrixWorld).negate().normalize(),$l.set(0,1,0),Math.abs($l.dot(Md))>.99&&$l.set(0,0,1),Jl.lookAt(ai.set(0,0,0),Md,$l),yd.copy(Jl).transpose().multiply(t.matrixWorld);let d=t.reversedDepth?1:t.coordinateSystem===ws?0:-1,f=t.projectionMatrixInverse,p=-1/0;for(let g=0;g<4;g++){let m=g===0||g===1?1:-1,_=g===0||g===3?1:-1,w=Sd[g].set(m,_,d).applyMatrix4(f),M=wd[g];t.isPerspectiveCamera===!0?M.copy(w).multiplyScalar(u/l):M.set(w.x,w.y,-u),w.applyMatrix4(yd),M.applyMatrix4(yd),p=Math.max(p,w.z,M.z)}p+=u;let v=c.near;for(let g=0;g<rs;g++){let m=g===0?h[0]:this._cascadeData[g-1].z,_=h[g+1],w=_-Gy*(_-h[g]);this._cascadeData[g].set(g===0?-1e10:m,_,w,0);let M=(m-l)/(u-l),C=(_-l)/(u-l);ai.set(0,0,0);for(let b=0;b<4;b++)ha[b*2].lerpVectors(Sd[b],wd[b],M),ha[b*2+1].lerpVectors(Sd[b],wd[b],C),ai.add(ha[b*2]).add(ha[b*2+1]);ai.multiplyScalar(1/8);let S=0,x=1/0;for(let b=0;b<8;b++)S=Math.max(S,ha[b].distanceToSquared(ai)),x=Math.min(x,ha[b].z);let y=Math.sqrt(S);if(o>1){y/=1-1/o;let b=2*y/r,A=2*y/a;ai.x=Math.round(ai.x/b)*b,ai.y=Math.round(ai.y/A)*A}ai.z=p+v,ai.applyMatrix4(Jl);let E=this._cameras[g];E.position.copy(ai),E.quaternion.setFromRotationMatrix(Jl),E.left=-y,E.right=y,E.top=y,E.bottom=-y,E.near=v,E.far=p-x+2*v,E.coordinateSystem=c.coordinateSystem,E._reversedDepth=c.reversedDepth,E.updateProjectionMatrix(),E.updateMatrixWorld(),this._updateMatrix(E,this._matrices[g],this._frustums[g],this._viewports[g])}}};var Ql=class extends As{constructor(e,t){super(e,t),this.isSunLight=!0,this.type="SunLight",this.position.copy(Ot.DEFAULT_UP),this.updateMatrix(),this.shadow=new Zl}dispose(){super.dispose(),this.shadow.dispose()}copy(e){return super.copy(e),this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.shadow=this.shadow.toJSON(),t}};var lr=Math.PI/180,eu=Mt.theta*lr;function lg(s,e){let t=.9863013698630136*(s-81)*lr,n=9.87*Math.sin(2*t)-7.53*Math.cos(t)-1.5*Math.sin(t),r=(e+(4*(Mt.lon-105)+n)/60-12)*15*lr,a=23.45*lr*Math.sin(t),o=Mt.lat*lr,c=Math.sin(o)*Math.sin(a)+Math.cos(o)*Math.cos(a)*Math.cos(r),l=Math.asin(c),u=Math.atan2(Math.sin(r),Math.cos(r)*Math.sin(o)-Math.tan(a)*Math.cos(o))+Math.PI,h=Math.sin(u)*Math.cos(l),d=Math.cos(u)*Math.cos(l);return{el:l/lr,az:u/lr,dir:new q(h*Math.cos(eu)-d*Math.sin(eu),c,-h*Math.sin(eu)-d*Math.cos(eu))}}var hg=Math.PI/180,Bw=Mt.theta*hg,wn=(s,e,t)=>(t=Math.min(1,Math.max(0,(t-s)/(e-s))),t*t*(3-2*t)),Ui=(s,e,t)=>s+(e-s)*t,ug=`
varying vec3 vD; uniform sampler2D tA,tB,tR; uniform vec3 uRa,uRb,uRr; uniform float uMixAB,uMixR,uL,uDisc,uRange,uStars; uniform vec3 uSunDir,uDiscC,uGnd,uFogCol,uFogSun,uTintS; uniform float uFlash,uMk;
vec3 sam(sampler2D t,vec3 d,vec3 r){ float u=atan(d.z,d.x)/6.2831853+.5+r.x; float v=acos(clamp(d.y,-1.,1.))/3.14159265; vec2 q=vec2(fract(u),1.-v); vec3 c=textureLod(t,q,0.).rgb; return c*c*r.y; }
void main(){ vec3 d=normalize(vD); vec3 e=d; e.y=max(d.y,.004); e=normalize(e); vec3 a=sam(tA,e,uRa),b=sam(tB,e,uRb); vec3 c=mix(a,b,uMixAB); if(uMixR>.001) c=mix(c,sam(tR,e,uRr),uMixR); c*=uL*uTintS; 
 float hz=exp(-max(d.y,0.)*9.); vec3 fc=mix(uFogCol,uFogSun,pow(max(dot(d,uSunDir),0.),6.)*.75); c=mix(c,fc,hz*.78); if(d.y<0.) c=mix(fc,uGnd,smoothstep(0.,-.12,d.y));
 float sd=dot(d,uSunDir); if(uDisc>.5){ float dk=smoothstep(.99994,.99997,sd); c+=uDiscC*(dk*60.+pow(max(sd,0.),900.)*1.6+pow(max(sd,0.),60.)*.10)*(1.-uMixR)*step(-.02,d.y); }
 c=mix(c,mix(vec3(.80,.81,.82),vec3(.50,.55,.61),smoothstep(-.1,.75,d.y))*uL*1.05,uMk); c*=1.+uFlash; gl_FragColor=vec4(c,1.); }`,tu=class{constructor(e,t,n){this.r=e,this.scene=t,this.hour=15.6,this.doy=190,this.rain=0,this.rainT=0,this.tier=n,this.u={tA:{value:null},tB:{value:null},tR:{value:null},uRa:{value:new q},uRb:{value:new q},uRr:{value:new q},uMixAB:{value:0},uMixR:{value:0},uL:{value:1},uDisc:{value:1},uSunDir:Fe.uSunDir,uDiscC:{value:new Ve},uGnd:{value:new Ve},uFogCol:Fe.uFogCol,uFogSun:Fe.uFogSun,uTintS:{value:new Ve(1,1,1)},uFlash:{value:0},uMk:Fe.uMaket};let i=o=>new fn({side:Qt,depthWrite:!1,depthTest:!0,uniforms:{...this.u,uDisc:{value:o}},vertexShader:"varying vec3 vD; void main(){ vD=position; vec4 p=projectionMatrix*mat4(mat3(modelViewMatrix))*vec4(position,1.); gl_Position=p.xyww; gl_Position.z=p.w*.999999; }",fragmentShader:ug});this.dome=new bt(new jr(10,48,32),i(1)),this.dome.frustumCulled=!1,this.dome.renderOrder=5,t.add(this.dome),this.envScene=new $i;let r=new bt(new jr(10,48,32),new fn({side:Qt,uniforms:{...this.u,uDisc:{value:0}},vertexShader:"varying vec3 vD; void main(){ vD=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }",fragmentShader:ug}));this.envScene.add(r),this.pm=new Ps(e),this.sun=new Ql(16777215,8),this.sun.castShadow=!0;let a={high:4096,med:2048,low:1024}[n];this.sun.shadow.mapSize.set(a,a),this.sun.shadow.camera.far=260,this.sun.shadow.bias=-25e-5,this.sun.shadow.normalBias=2.1,this.sun.shadow.radius=1.8,t.add(this.sun),this.last=-1,this.expo={min:.1,max:1}}async load(e){let t=Is((this.tier==="low"?"skyl":"sky")+"/index.json");this.idx=t,this.tx={};let n=new ti,i=this.tier==="low"?"skyl":"sky";await Promise.all(Object.keys(t).filter(r=>t[r].range).map(r=>n.loadAsync(la(`${i}/${r}.webp`)).then(a=>{a.wrapS=Rn,a.colorSpace=Mi,a.generateMipmaps=!1,a.minFilter=Ut,this.tx[r]=a,e&&e()})))}set(e,t){this.hour=e,t&&(this.doy=t),this.update(!0)}update(e){let t=this.s=lg(this.doy,this.hour),n=t.el,i=this.hour<11.8,r=this.rain;if(!this.tx)return;let a,o,c;i?n<2?(a="night",o="dawn",c=wn(-9,-1,n)):(a="dawn",o="noon",c=wn(6,22,n)):n>5?(a="golden",o="noon",c=wn(14,32,n)):n>-3?(a="dusk",o="golden",c=wn(-2.5,5,n)):(a="night",o="dusk",c=wn(-10,-3,n));let l=this.idx,u=b=>{let A=Math.atan2(t.dir.z,t.dir.x)/(2*Math.PI)+.5,D=l[b].avg,B=.2126*D[0]+.7152*D[1]+.0722*D[2];return[(l[b].sunAz??.5)-A,l[b].range/Math.max(B,1e-5),0]};this.u.tA.value=this.tx[a],this.u.tB.value=this.tx[o],this.u.tR.value=this.tx.rain,this.u.uRa.value.set(...u(a)),this.u.uRb.value.set(...u(o)),this.u.uRr.value.set(...u("rain")),this.u.uMixAB.value=c,this.u.uMixR.value=r*(n>-6?1:.75);let h=n>0?Ui(.16,1.05,wn(0,38,n)):Ui(.0078,.16,wn(-9.5,0,n));h*=Ui(1,.5,r),this.u.uL.value=h;let d=wn(-3,-9,n);this.u.uTintS.value.setRGB(Ui(1.05-r*.1,.62,d),Ui(1,.78,d),Ui(.93+r*.12,1.12,d));let f=1/(Math.sin(Math.max(n,.3)*hg)+.15*Math.pow(Math.max(n,.3)+3.885,-1.253)),p=b=>Math.exp(-b*f),v=Fe.uSunCol.value.setRGB(p(.075),p(.145),p(.3)),g=Math.max(v.r,1e-4),m=9.5*p(.11)*wn(-1.2,3,n)*(1-r*.965);v.multiplyScalar(1/g),v.g=Ui(v.g,1,.12),v.b=Ui(v.b,1,.08);let _=n<-3.5,w=_?new q(-.45,.72,-.53).normalize():t.dir.clone();!_&&w.y<.035&&(w.y=.035,w.normalize()),Fe.uSunDir.value.copy(_?new q(-.45,-.9,-.5):t.dir),_?(m=.035*wn(-3.5,-8,n)*(1-r*.8),this.sun.color.setRGB(.55,.72,1)):this.sun.color.copy(v),this.sun.intensity=m,this.sun.position.copy(w),this.u.uDiscC.value.copy(v).multiplyScalar(_?0:m*1.2);let M=v.clone();v.multiplyScalar(_?0:m),Fe.uNight.value=wn(3,-5,n),this.lamps=Fe.uNight.value;let C=b=>{let A=l[b].horizon,D=l[b].avg,B=.2126*D[0]+.7152*D[1]+.0722*D[2];return new q(...A).multiplyScalar(1/Math.max(B,1e-5))},S=C(a).lerp(C(o),c).lerp(C("rain"),r*.9).multiplyScalar(h*.92);{let b=wn(34,12,n)*wn(-6,4,n)*(1-r);S.x*=1+.12*b,S.y*=1-.03*b,S.z*=1-.08*b;let A=wn(12,30,n)*(1-r);S.x*=1-.07*A,S.z*=1+.12*A}S.x*=this.u.uTintS.value.r,S.y*=this.u.uTintS.value.g,S.z*=this.u.uTintS.value.b,Fe.uFogCol.value.setRGB(S.x,S.y,S.z);let x=S.clone().add(new q(M.r,M.g,M.b).multiplyScalar(m*.16));Fe.uFogSun.value.setRGB(x.x,x.y,x.z),Fe.uFogD.value=Ui(Ui(.0011,.0019,wn(25,4,n)),.0048,r);let y=(m*Math.max(0,t.dir.y)*(_?0:1)+h*3)/Math.PI;this.u.uGnd.value.setRGB(y*.2,y*.19,y*.155),Fe.uCloud.value=Fe.uMaket.value?0:(1-r)*.45*wn(8,25,n),this.L=h,this.I=m,this.night=Fe.uNight.value;let E=(m*Math.max(.1,t.dir.y)+h*3)/Math.PI*.22;this.expo.mid=E,this.env(e)}env(){let e=performance.now();if(e-this.last<120&&this.last>0){clearTimeout(this._q),this._q=setTimeout(()=>{this.last=-1,this.env()},140);return}this.last=e;let t=this.pm.fromScene(this.envScene,0,.1,50,{size:128}),n=this.rt;this.rt=t,this.scene.environment=t.texture,n&&n.dispose(),this.onenv&&this.onenv()}};var Hy="varying vec2 v; void main(){ v=position.xy*.5+.5; gl_Position=vec4(position.xy,0.,1.); }",dg=new Ft;dg.setAttribute("position",new gt([-1,-1,0,3,-1,0,-1,3,0],3));var da=(s,e,t={})=>new fn({vertexShader:Hy,fragmentShader:s,uniforms:e,defines:t,depthTest:!1,depthWrite:!1}),Ed=Ln,Vy=`
varying vec2 v; uniform sampler2D tD; uniform mat4 uPI,uP; uniform vec2 uR; uniform float uRad,uFr;
vec3 pos(vec2 uv){ uv=(floor(uv/uR+.25)+.5)*uR; float d=texture2D(tD,uv).r; vec4 p=uPI*vec4(vec3(uv,d)*2.-1.,1.); return p.xyz/p.w; }
float ign(vec2 p){ return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715)))); }
void main(){ float dd=texture2D(tD,v).r; if(dd>=.99999){ gl_FragColor=vec4(1.,1e4,0.,1.); return; } vec3 P=pos(v); vec3 dx1=pos(v+vec2(uR.x,0.))-P,dx2=P-pos(v-vec2(uR.x,0.)),dy1=pos(v+vec2(0.,uR.y))-P,dy2=P-pos(v-vec2(0.,uR.y)); vec3 dx=abs(dx1.z)<abs(dx2.z)?dx1:dx2,dy=abs(dy1.z)<abs(dy2.z)?dy1:dy2; vec3 N=normalize(cross(dx,dy)); vec3 V=normalize(-P);
 ivec2 ip=ivec2(gl_FragCoord.xy)&3; int bi=ip.x^ip.y; float n=float(((bi&1)<<3)|((ip.y&1)<<2)|(bi&2)|((ip.y&2)>>1))/16.+.03; ivec2 iq=ivec2(3-ip.y,ip.x); bi=iq.x^iq.y; float n2=float(((bi&1)<<3)|((iq.y&1)<<2)|(bi&2)|((iq.y&2)>>1))/16.+.03; float sr=uRad*uP[1][1]*.5/max(-P.z,.1); sr=min(sr,.22); if(sr<uR.y*1.5){ gl_FragColor=vec4(1.,-P.z,0.,1.); return; } float asp=uR.x/uR.y; float vis=0.;
 for(int s=0;s<SL;s++){ float ph=(float(s)+n)*3.14159265/float(SL); vec2 om=vec2(cos(ph),sin(ph)); vec3 dV=vec3(om,0.); vec3 oD=dV-dot(dV,V)*V; vec3 ax=normalize(cross(dV,V)); vec3 pN=N-ax*dot(N,ax); float pl=length(pN); float sg=sign(dot(oD,pN)); float cN=clamp(dot(pN,V)/pl,0.,1.); float nn=sg*acos(cN); float h0=cos(nn+1.5707963),h1=cos(nn-1.5707963); h0=-1.;h1=-1.;
  for(int j=0;j<ST;j++){ float t=(float(j)+n2)/float(ST); t=t*t+.004; vec2 o=om*t*sr*vec2(asp,1.); vec3 a=pos(v+o)-P,b=pos(v-o)-P; float la=length(a),lb=length(b); float fa=clamp(1.-la*la/(uRad*uRad),0.,1.),fb=clamp(1.-lb*lb/(uRad*uRad),0.,1.); h0=max(h0,mix(-1.,dot(a/la,V),fa)); h1=max(h1,mix(-1.,dot(b/lb,V),fb)); }
  float H0=-acos(clamp(h1,-1.,1.)),H1=acos(clamp(h0,-1.,1.)); H0=nn+clamp(H0-nn,-1.5707963,1.5707963); H1=nn+clamp(H1-nn,-1.5707963,1.5707963); float sn=sin(nn); vis+=pl*((cN+2.*H0*sn-cos(2.*H0-nn))+(cN+2.*H1*sn-cos(2.*H1-nn)))*.25; }
 vis/=float(SL); vis=mix(vis,1.,smoothstep(70.,260.,-P.z)); gl_FragColor=vec4(clamp(vis,0.,1.),-P.z,0.,1.); }`,Wy="varying vec2 v; uniform sampler2D t; uniform vec2 uR; void main(){ vec2 c=texture2D(t,v).rg; float s=0.,w=0.; for(int y=-2;y<=1;y++)for(int x=-2;x<=1;x++){ vec2 q=texture2D(t,v+vec2(x,y)*uR).rg; float k=exp(-abs(q.g-c.g)/(c.g*.02+.05)); s+=q.r*k; w+=k; } gl_FragColor=vec4(s/max(w,1e-4),c.g,0.,1.); }",qy="varying vec2 v; uniform sampler2D t; uniform vec2 uR; uniform float uK; vec3 g(vec2 o){ return min(texture2D(t,v+o*uR).rgb,vec3(400.)); } void main(){ vec3 a=g(vec2(-1.,-1.)),b=g(vec2(1.,-1.)),c=g(vec2(-1.,1.)),d=g(vec2(1.,1.)),e=g(vec2(0.)),f=g(vec2(-2.,0.)),h=g(vec2(2.,0.)),i=g(vec2(0.,-2.)),j=g(vec2(0.,2.)); if(uK>.5){ float wa=1./(1.+max(a.r,max(a.g,a.b))),wb=1./(1.+max(b.r,max(b.g,b.b))),wc=1./(1.+max(c.r,max(c.g,c.b))),wd=1./(1.+max(d.r,max(d.g,d.b))),we=1./(1.+max(e.r,max(e.g,e.b))); gl_FragColor=vec4((a*wa+b*wb+c*wc+d*wd+e*we)/(wa+wb+wc+wd+we),1.); } else gl_FragColor=vec4((a+b+c+d)*.15+e*.16+(f+h+i+j)*.06,1.); }",Xy="varying vec2 v; uniform sampler2D t,t2; uniform vec2 uR; uniform float uK; void main(){ vec3 s=vec3(0.); s+=texture2D(t,v+uR*vec2(-1.,-1.)).rgb+texture2D(t,v+uR*vec2(1.,-1.)).rgb+texture2D(t,v+uR*vec2(-1.,1.)).rgb+texture2D(t,v+uR*vec2(1.,1.)).rgb; s+=2.*(texture2D(t,v+uR*vec2(-1.,0.)).rgb+texture2D(t,v+uR*vec2(1.,0.)).rgb+texture2D(t,v+uR*vec2(0.,-1.)).rgb+texture2D(t,v+uR*vec2(0.,1.)).rgb); s+=4.*texture2D(t,v).rgb; gl_FragColor=vec4(mix(texture2D(t2,v).rgb,s/16.,uK),1.); }",Ky="varying vec2 v; uniform sampler2D t,tp; uniform float uS; void main(){ float s=0.,w=0.; for(int y=0;y<9;y++)for(int x=0;x<9;x++){ vec2 q=(vec2(x,y)+.5)/9.; vec3 c=texture2D(t,q).rgb; float l=dot(c,vec3(.2126,.7152,.0722)); float k=exp(-dot(q-.5,q-.5)*3.5); s+=log(max(l,1e-4))*k; w+=k; } float a=s/w; float p=texture2D(tp,vec2(.5)).r; gl_FragColor=vec4(uS>.99?a:mix(p,a,uS),0.,0.,1.); }",jy=`
varying vec2 v; uniform sampler2D t,tA,tB,tE; uniform vec2 uR; uniform float uAO,uBl,uMid,uEv,uLo,uHi,uTime,uVig,uBar,uSat,uGr,uFade,uSh,uCon,uWarm; uniform float uAsp;
vec3 aces(vec3 c){ const mat3 a=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777),b=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602); c=a*c; vec3 n=c*(c+.0245786)-.000090537,d=c*(.983729*c+.4329510)+.238081; return clamp(b*(n/d),0.,1.); }
vec3 raw(vec2 q){ return texture2D(t,q).rgb; }
void main(){ vec2 uv=v; float bar=uBar; if(abs(uv.y-.5)>.5-bar){ gl_FragColor=vec4(0.,0.,0.,1.); return; }
 vec4 C=texture2D(t,uv); vec3 c=C.rgb;
 if(uSh>.001){ vec3 n=raw(uv+vec2(0.,uR.y)),s=raw(uv-vec2(0.,uR.y)),e=raw(uv+vec2(uR.x,0.)),w=raw(uv-vec2(uR.x,0.)); vec3 m=(n+s+e+w)*.25; vec3 dlt=c-m; c+=dlt*uSh*min(1.,.5/(1e-3+dot(abs(dlt),vec3(.33))/max(dot(m,vec3(.33)),1e-3)+.5)); c=max(c,0.); }
 float ao=mix(1.,texture2D(tA,uv).r,uAO*C.a); float lm=dot(c,vec3(.2126,.7152,.0722)); vec3 aoc=mix(vec3(ao),vec3(1.),(1.-ao)*clamp(c/max(lm,1e-3)*.35,0.,.5)*.6); c*=aoc;
 float av=exp(texture2D(tE,vec2(.5)).r); float ev=clamp(uMid/max(av,1e-5),uLo,uHi)*uEv; c=mix(c,texture2D(tB,uv).rgb,uBl); c*=ev;
 c=aces(c*1.02); float l=dot(c,vec3(.2126,.7152,.0722)); c=mix(vec3(l),c,uSat); c=mix(c,c*c*(3.-2.*c),uCon); c*=mix(vec3(1.),vec3(1.035,1.0,.94),uWarm*smoothstep(.15,.9,l)); c+=vec3(-.004,.002,.008)*uWarm*(1.-smoothstep(0.,.35,l));
 vec2 q=(uv-.5)*vec2(min(uAsp,1.6)/1.6*1.05,1.); c*=1.-uVig*smoothstep(.25,.95,dot(q,q)*2.1); c=clamp(c,0.,1.);
 c=mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c)); float g=fract(sin(dot(gl_FragCoord.xy+fract(uTime)*91.7,vec2(12.9898,78.233)))*43758.5453)-.5; c+=g*uGr*(1.-.5*l); c*=uFade; gl_FragColor=vec4(c,1.); }`,nu=class{constructor(e,t){this.r=e,this.tier=t,this.cam=new ni(-1,1,1,-1,0,1),this.q=new bt(dg,null),this.q.frustumCulled=!1,this.sc=new $i,this.sc.add(this.q),this.samples=4,this.aoOn=t!=="low",this.n=6,this.mAO=da(Vy,{tD:{value:null},uPI:{value:new $e},uP:{value:new $e},uR:{value:new _e},uRad:{value:1.6},uFr:{value:0}},{SL:t==="high"?3:2,ST:t==="high"?5:4}),this.mAB=da(Wy,{t:{value:null},uR:{value:new _e}}),this.mDN=da(qy,{t:{value:null},uR:{value:new _e},uK:{value:0}}),this.mUP=da(Xy,{t:{value:null},t2:{value:null},uR:{value:new _e},uK:{value:.62}}),this.mEX=da(Ky,{t:{value:null},tp:{value:null},uS:{value:1}}),this.f={t:{value:null},tA:{value:null},tB:{value:null},tE:{value:null},uR:{value:new _e},uAO:{value:.95},uBl:{value:.045},uMid:{value:.16},uEv:{value:1},uLo:{value:.05},uHi:{value:4},uTime:{value:0},uVig:{value:.34},uBar:{value:0},uSat:{value:1.08},uGr:{value:.022},uFade:{value:1},uSh:{value:.35},uCon:{value:.22},uWarm:{value:.8},uAsp:{value:1}},this.mF=da(jy,this.f);let n=()=>new qt(1,1,{type:Ed,format:bn,minFilter:It,magFilter:It,depthBuffer:!1});this.e0=n(),this.e1=n(),this.snap=2,this.white=new gi(new Uint8Array([255,255,255,255]),1,1),this.white.needsUpdate=!0}setAO(e){if(this.aoOn===e)return;this.aoOn=e;let{w:t,h:n}=this;this.w=0,this.size(t,n)}size(e,t){if(e=Math.max(8,e|0),t=Math.max(8,t|0),this.w===e&&this.h===t)return;this.w=e,this.h=t;for(let u of["main","ao","ao2"])this[u]&&this[u].dispose();(this.dn||[]).concat(this.up||[]).forEach(u=>u.dispose());let n=this.aoOn,i=null;n&&(i=new xi(e,t,ss),i.format=yi),this.main=new qt(e,t,{type:Ed,samples:this.samples,stencilBuffer:!0,...n?{depthTexture:i}:{resolveDepthBuffer:!1,resolveStencilBuffer:!1}});let r={type:Ed,depthBuffer:!1},a=e>>1,o=t>>1;this.ao=new qt(a,o,{...r,minFilter:It,magFilter:It}),this.ao2=new qt(a,o,r),this.dn=[],this.up=[];let c=e,l=t;for(let u=0;u<this.n;u++)c=Math.max(2,c>>1),l=Math.max(2,l>>1),this.dn.push(new qt(c,l,r)),this.up.push(new qt(c,l,r));this.snap=2}pass(e,t){this.q.material=e,this.r.setRenderTarget(t),this.r.render(this.sc,this.cam)}render(e,t,n,i=null){let r=this.r,a=this.f;r.setRenderTarget(this.main),r.clear(),r.render(e,t);let o=r.autoClear;r.autoClear=!1;let c=r.shadowMap.autoUpdate;if(r.shadowMap.autoUpdate=!1,this.aoOn){let d=this.mAO.uniforms;d.tD.value=this.main.depthTexture,d.uPI.value.copy(t.projectionMatrixInverse),d.uP.value.copy(t.projectionMatrix),d.uR.value.set(1/this.w,1/this.h),this.pass(this.mAO,this.ao),this.mAB.uniforms.t.value=this.ao.texture,this.mAB.uniforms.uR.value.set(1/this.ao.width,1/this.ao.height),this.pass(this.mAB,this.ao2),a.tA.value=this.ao2.texture}else a.tA.value=this.white;let l=this.main;for(let d=0;d<this.n;d++){let f=this.mDN.uniforms;f.t.value=l.texture,f.uR.value.set(1/l.width,1/l.height),f.uK.value=d===0?1:0,this.pass(this.mDN,this.dn[d]),l=this.dn[d]}let u=this.mEX.uniforms;u.t.value=this.dn[Math.min(3,this.n-1)].texture,u.tp.value=this.e0.texture,u.uS.value=this.snap>0?1:1-Math.exp(-n*1.6),this.snap--,this.pass(this.mEX,this.e1),[this.e0,this.e1]=[this.e1,this.e0],a.tE.value=this.e0.texture;let h=this.dn[this.n-1];for(let d=this.n-2;d>=0;d--){let f=this.mUP.uniforms;f.t.value=h.texture,f.t2.value=this.dn[d].texture,f.uR.value.set(1/h.width,1/h.height),this.pass(this.mUP,this.up[d]),h=this.up[d]}a.tB.value=h.texture,a.t.value=this.main.texture,a.uR.value.set(1/this.w,1/this.h),a.uAsp.value=this.w/this.h,a.uTime.value+=n,this.pass(this.mF,i),r.autoClear=o,r.shadowMap.autoUpdate=c,r.setRenderTarget(null)}};var In=sa.clamp,Ti=q,iu=class{constructor(e,t,n){this.cam=e,this.el=t,this.w=n,this.mode="orbit",this.tgt=new Ti(29,5,34),this.az=2.5,this.pol=1.12,this.r=78,this.g={tgt:this.tgt.clone(),az:this.az,pol:this.pol,r:this.r},this.fov=42,this.pos=new Ti(30,0,12),this.vel=new Ti,this.yaw=0,this.pit=-.05,this.vy=0,this.eye=1.66,this.keys={},this.joy={x:0,y:0},this.run=!1,this.boom=3.6,this.boomS=3.6,this.ptr=new Map,this.tween=null,this.minY=.5,this.enabled=!0,this.heading=0,this.bob=0,this.onTap=null,this.onMove=null,this.lastInput=performance.now(),this._ev()}_ev(){let e=this.el,t=this.ptr;e.style.touchAction="none",e.addEventListener("contextmenu",i=>i.preventDefault()),e.addEventListener("pointerdown",i=>{e.setPointerCapture(i.pointerId),t.set(i.pointerId,{x:i.clientX,y:i.clientY,x0:i.clientX,y0:i.clientY,t:performance.now(),b:i.button,mv:0}),this.lastInput=performance.now(),this.onMove&&this.onMove()}),e.addEventListener("pointermove",i=>{let r=t.get(i.pointerId);if(!r){document.pointerLockElement===e&&this.mode!=="orbit"&&this.look(i.movementX*1.1,i.movementY*1.1);return}let a=i.clientX-r.x,o=i.clientY-r.y;if(r.mv+=Math.abs(a)+Math.abs(o),this.lastInput=performance.now(),!(r.mv<5)){if(t.size===1)this.mode==="orbit"?r.b===2||i.shiftKey?this.pan(a,o):(this.stop(),this.g.az-=a*.0052,this.g.pol=In(this.g.pol-o*.0042,.06,this.maxPol??1.54)):this.look(a*1.5,o*1.5);else if(t.size===2&&this.mode==="orbit"){this.stop();let c=[...t.entries()].find(([h])=>h!==i.pointerId)[1],l=Math.hypot(r.x-c.x,r.y-c.y),u=Math.hypot(i.clientX-c.x,i.clientY-c.y);this.g.r=In(this.g.r*l/Math.max(u,1),2,620),this.pan(a*.5,o*.5)}r.x=i.clientX,r.y=i.clientY}});let n=i=>{let r=t.get(i.pointerId);t.delete(i.pointerId),r&&r.mv<7&&performance.now()-r.t<400&&i.type==="pointerup"&&this.onTap&&this.onTap(i.clientX,i.clientY,i)};e.addEventListener("pointerup",n),e.addEventListener("pointercancel",n),e.addEventListener("wheel",i=>{i.preventDefault(),this.lastInput=performance.now(),this.mode==="orbit"?(this.stop(),this.g.r=In(this.g.r*Math.exp(i.deltaY*.0011),2,620)):this.mode==="tp"&&(this.boom=In(this.boom+i.deltaY*.004,1.6,9))},{passive:!1}),addEventListener("keydown",i=>{i.target.tagName!=="INPUT"&&(this.keys[i.code]=1,i.code==="Space"&&this.mode!=="orbit"&&(i.preventDefault(),this.jump()),this.lastInput=performance.now())}),addEventListener("keyup",i=>{this.keys[i.code]=0}),addEventListener("blur",()=>{this.keys={}})}look(e,t){this.yaw-=e*.0026,this.pit=In(this.pit-t*.0024,-1.35,1.35)}pan(e,t){this.stop();let n=this.g.r*.0011*(this.cam.fov/42),i=new Ti(1,0,0).applyQuaternion(this.cam.quaternion);i.y=0,i.normalize();let r=new Ti(i.z,0,-i.x);this.g.tgt.addScaledVector(i,-e*n).addScaledVector(r,t*n*1.2),this.g.tgt.x=In(this.g.tgt.x,-500,560),this.g.tgt.z=In(this.g.tgt.z,-560,500),this.g.tgt.y=In(this.g.tgt.y,-4,24)}stop(){this.tween=null}jump(){this.pos.y<=.001&&(this.vy=4.2)}fly(e,t,n=1.6,i,r,a){let o=e.isVector3?e.clone():new Ti(...e),c=t.isVector3?t.clone():new Ti(...t);if(!a&&this.cam.aspect<1){let p=o.clone().sub(c);p.length()>16&&o.copy(c).addScaledVector(p,Math.min(1.6,.82/this.cam.aspect))}let l=o.clone().sub(c),u=l.length(),h=Math.acos(In(l.y/u,-1,1)),f=Math.atan2(l.x,l.z);for(;f-this.az>Math.PI;)f-=2*Math.PI;for(;f-this.az<-Math.PI;)f+=2*Math.PI;this.tween={t:0,dur:n,a:{tgt:this.tgt.clone(),az:this.az,pol:this.pol,r:this.r,fov:this.cam.fov},b:{tgt:c,az:f,pol:h,r:u,fov:i||this.fov},cb:r}}setPose(e,t,n){this.fly(e,t,1e-4,n,null,!0),this.update(.01)}setMode(e){if(e!==this.mode)if(e==="orbit"){let t=this.cam.position.clone(),n=new Ti(0,0,-1).applyQuaternion(this.cam.quaternion),i=t.clone().addScaledVector(n,8);i.y=Math.max(i.y,1),this.mode=e;let r=t.sub(i);this.r=this.g.r=r.length(),this.pol=this.g.pol=Math.acos(In(r.y/this.r,-1,1)),this.az=this.g.az=Math.atan2(r.x,r.z),this.tgt.copy(i),this.g.tgt.copy(i),document.exitPointerLock&&document.exitPointerLock()}else this.mode==="orbit"&&(this.yaw=this.yaw0??this.yaw,this.heading=this.yaw+Math.PI,this.pit=-.04),this.mode=e,this.boomS=e==="tp"?this.boom:0}collide(e,t){for(let i=0;i<2;i++)for(let r of this.w.boxes()){if(r.y1<e.y+.25||r.y0>e.y+1.7)continue;let a=In(e.x,r.x0,r.x1),o=In(e.z,r.z0,r.z1),c=e.x-a,l=e.z-o,u=c*c+l*l;if(u<t*t)if(u>1e-8){let h=Math.sqrt(u);e.x=a+c/h*t,e.z=o+l/h*t}else{let h=[e.x-r.x0,r.x1-e.x,e.z-r.z0,r.z1-e.z],d=h.indexOf(Math.min(...h));d===0?e.x=r.x0-t:d===1?e.x=r.x1+t:d===2?e.z=r.z0-t:e.z=r.z1+t}}let n=this.w.limit;e.x=In(e.x,n[0],n[1]),e.z=In(e.z,n[2],n[3])}update(e){let t=this.cam;if(this.mode==="orbit"){let n=this.g,i=1-Math.exp(-e*9);if(this.tween){let a=this.tween;a.t=Math.min(1,a.t+e/a.dur);let o=a.t<.5?4*a.t**3:1-(-2*a.t+2)**3/2;this.tgt.lerpVectors(a.a.tgt,a.b.tgt,o),this.az=a.a.az+(a.b.az-a.a.az)*o,this.pol=a.a.pol+(a.b.pol-a.a.pol)*o,this.r=Math.exp(Math.log(a.a.r)+(Math.log(a.b.r)-Math.log(a.a.r))*o),t.fov=a.a.fov+(a.b.fov-a.a.fov)*o,n.tgt.copy(this.tgt),n.az=this.az,n.pol=this.pol,n.r=this.r,a.t>=1&&(this.tween=null,a.cb&&a.cb())}else{let a=(this.keys.KeyW||this.keys.ArrowUp?1:0)-(this.keys.KeyS||this.keys.ArrowDown?1:0),o=(this.keys.KeyD||this.keys.ArrowRight?1:0)-(this.keys.KeyA||this.keys.ArrowLeft?1:0);(a||o)&&this.pan(-o*e*700,a*e*600),this.tgt.lerp(n.tgt,i),this.az+=(n.az-this.az)*i,this.pol+=(n.pol-this.pol)*i,this.r+=(n.r-this.r)*i,this.auto&&(n.az+=e*this.auto)}let r=Math.sin(this.pol);t.position.set(this.tgt.x+this.r*r*Math.sin(this.az),this.tgt.y+this.r*Math.cos(this.pol),this.tgt.z+this.r*r*Math.cos(this.az)),t.position.y<this.minY&&(t.position.y=this.minY),t.lookAt(this.tgt),t.near=In(this.r*.05,.12,9)}else{let n=(this.keys.KeyW||this.keys.ArrowUp?1:0)-(this.keys.KeyS||this.keys.ArrowDown?1:0)-this.joy.y,i=(this.keys.KeyD||this.keys.ArrowRight?1:0)-(this.keys.KeyA||this.keys.ArrowLeft?1:0)+this.joy.x,r=Math.min(1,Math.hypot(n,i));r>.01&&(this.lastInput=performance.now());let a=this.run||this.keys.ShiftLeft||r>.96&&Math.hypot(this.joy.x,this.joy.y)>.96,o=(a?4.3:1.9)*r,c=Math.sin(this.yaw),l=Math.cos(this.yaw),u=Math.hypot(n,i)||1,h=(-c*n+l*i)/u*o,d=(-l*n-c*i)/u*o,f=1-Math.exp(-e*10);if(this.vel.x+=(h-this.vel.x)*f,this.vel.z+=(d-this.vel.z)*f,this.vy-=12*e,this.pos.y=Math.max(0,this.pos.y+this.vy*e),this.pos.y<=0&&(this.vy=Math.max(0,this.vy)),this.pos.x+=this.vel.x*e,this.pos.z+=this.vel.z*e,this.collide(this.pos,.28),this.speed=Math.hypot(this.vel.x,this.vel.z),this.speed>.15){let m=Math.atan2(this.vel.x,this.vel.z)-this.heading;m=Math.atan2(Math.sin(m),Math.cos(m)),this.heading+=m*(1-Math.exp(-e*11))}this.bob+=this.speed*e*(a?4.4:5.2),t.near=.07,t.fov+=((this.mode==="fp"?a&&this.speed>2.5?70:64:54)-t.fov)*(1-Math.exp(-e*5));let p=new Ti(this.pos.x,this.pos.y+this.eye,this.pos.z),v=new Ti(-Math.sin(this.yaw)*Math.cos(this.pit),Math.sin(this.pit),-Math.cos(this.yaw)*Math.cos(this.pit));if(this.mode==="fp")p.y+=Math.abs(Math.sin(this.bob*.5))*.028*Math.min(1,this.speed/2)-.014,p.x+=Math.cos(this.bob*.5)*.012*Math.min(1,this.speed/2)*l,t.position.copy(p),t.lookAt(p.clone().add(v));else{p.y+=.02;let g=new Ti(l,0,-c),m=p.clone().addScaledVector(g,.42),_=this.boom*(t.aspect<1?1.25:1),w=_,M=v.clone().negate();for(let C=.3;C<=_;C+=.12){let S=m.clone().addScaledVector(M,C);if(S.y<.18||this.w.hit(S,.16)){w=Math.max(.35,C-.14);break}}this.boomS+=(w-this.boomS)*(1-Math.exp(-e*(w<this.boomS?22:4))),t.position.copy(m).addScaledVector(M,this.boomS),t.lookAt(m.addScaledVector(v,6))}}t.far=7e3,t.updateProjectionMatrix(),t.updateMatrixWorld()}};var Bn=(s,e,t,n,i,r)=>({x0:s,x1:e,z0:t,z1:n,y0:i,y1:r}),su=class{constructor(e){this.S=e,this.limit=[-60,120,-34,84.6],this.door={b:0,a:0,g:0};let t=Mt.door,n=.12,i=this.st=[],r=(o,c,l,u,h=6,d=0)=>i.push(Bn(Math.min(o,c)-(o===c?n:0),Math.max(o,c)+(o===c?n:0),Math.min(l,u)-(l===u?n:0),Math.max(l,u)+(l===u?n:0),d,h));r(19,t.x0,22,22),r(t.x1,40,22,22),r(40,40,22,82),r(19,40,52,52),i[i.length-1].back=1,r(19,19,22,22.35),r(19,19,27.85,82),r(1,1,22,82),r(1,12.2,22,22),r(17.2,19,22,22),r(1,7,58,58),r(13,19,58,58),r(1,40,82,82);for(let o of[19,40])for(let c of[22,28,34,40,46,52])i.push(Bn(o-.24,o+.24,c-.18,c+.18,0,13));for(let o=22.3;o<82;o+=5.9)i.push(Bn(1,1.4,o-.1,o+.1,0,13));let a=(o,c,l,u)=>i.push(Bn(o-.1,c+.1,l-.1,u+.1,0,3.4));a(4,10,12,22),a(10,15,17,22),a(22.1,25.1,1,5),a(1.7,5.85,1.1,5.15),a(6.9,10.35,1.1,4.15),a(34.6,39.9,14.15,17),r(0,26.6,0,0,3),r(37.4,40,0,0,3),r(0,0,0,85,3),r(40,40,0,17,3),r(0,40,85,85,3);for(let o of[11.5,15.5,19.4])for(let c of[1.3,6.8])i.push(Bn(o-.06,o+.06,c-.06,c+.06,0,2.8));i.push(Bn(12,14,1.6,5.9,0,1.6)),this.D=[Bn(19,t.x0,16.88,17.12,0,6),Bn(t.x1,40,16.88,17.12,0,6),Bn(18.88,19.12,17,22,0,6),Bn(39.88,40.12,17,22,0,6),Bn(18.76,19.24,16.82,17.18,0,13),Bn(39.76,40.24,16.82,17.18,0,13)],this.props=[]}boxes(){let e=Mt.door,t=this.st.filter(r=>!(r.back&&this.S.back!=="closed"&&this.S.stage>.7)).concat(this.props);if(this.S.opt==="D"&&t.push(...this.D),this.S.stage<1.5)return this.S.stage>.75?t:this.S.stage<-.09?t.filter(r=>r.z1<16.5||r.x1<18.5).concat(this.eks||[]):t.filter(r=>r.z1<16.5||r.x1<18.5);let n=(r,a)=>t.push(Bn(e.x0+a*6,e.x1+a*6,r-.26,r-.1,0,5));n(22,this.door.b),this.S.opt==="D"&&n(17,this.door.a);let i=this.door.g;return i<.95&&t.push(Bn(27,37-10*i,.2,.4,0,2.6)),t}hit(e,t){for(let n of this._c||(this._c=this.boxes()))if(e.x>n.x0-t&&e.x<n.x1+t&&e.z>n.z0-t&&e.z<n.z1+t&&e.y>n.y0-t&&e.y<n.y1+t)return!0;return e.z>16&&e.z<82&&e.x>1&&e.x<41&&e.y>ql(e.x)-.3&&e.x>19}tick(){this._c=null}},Td=(s,e,t)=>s.x>19&&s.x<40&&s.z>(t?52.3:e==="D"?17:22)&&s.z<82&&s.y<15||s.x>1&&s.x<19&&s.z>22&&s.z<82&&s.y<14;function pg(s,e=!1){let t=s[0].index!==null,n=new Set(Object.keys(s[0].attributes)),i=new Set(Object.keys(s[0].morphAttributes)),r={},a={},o=s[0].morphTargetsRelative,c=new Ft;c.morphTargetsRelative=o;let l=0;for(let u=0;u<s.length;++u){let h=s[u],d=0,f=0;if(t!==(h.index!==null))return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+u+". All geometries must have compatible attributes; make sure index attribute exists among all geometries, or in none of them."),null;for(let p in h.attributes){if(!n.has(p))return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+u+'. All geometries must have compatible attributes; make sure "'+p+'" attribute exists among all geometries, or in none of them.'),null;r[p]===void 0&&(r[p]=[]),r[p].push(h.attributes[p]),d++}if(d!==n.size)return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+u+". Make sure all geometries have the same number of attributes."),null;if(o!==h.morphTargetsRelative)return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+u+". .morphTargetsRelative must be consistent throughout all geometries."),null;for(let p in h.morphAttributes){if(!i.has(p))return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+u+".  .morphAttributes must be consistent throughout all geometries."),null;if(h.morphAttributes[p].length!==s[0].morphAttributes[p].length)return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+u+'. All geometries must have the same number of morph targets for the "'+p+'" morph attribute.'),null;a[p]===void 0&&(a[p]=[]),a[p].push(h.morphAttributes[p]),f++}if(f!==i.size)return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+u+". Make sure all geometries have the same number of morph attributes."),null;if(e){let p;if(t)p=h.index.count;else if(h.attributes.position!==void 0)p=h.attributes.position.count;else return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed with geometry at index "+u+". The geometry must have either an index or a position attribute"),null;c.addGroup(l,p,u),l+=p}}if(t){let u=0,h=[];for(let d=0;d<s.length;++d){let f=s[d].index;for(let p=0;p<f.count;++p)h.push(f.getX(p)+u);u+=s[d].attributes.position.count}c.setIndex(h)}for(let u in r){let h=fg(r[u]);if(!h)return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed while trying to merge the "+u+" attribute."),null;c.setAttribute(u,h)}for(let u in a){let h=a[u][0].length;if(h!==0){c.morphAttributes=c.morphAttributes||{},c.morphAttributes[u]=[];for(let d=0;d<h;++d){let f=[];for(let v=0;v<a[u].length;++v)f.push(a[u][v][d]);let p=fg(f);if(!p)return console.error("THREE.BufferGeometryUtils: .mergeGeometries() failed while trying to merge the "+u+" morphAttribute."),null;c.morphAttributes[u].push(p)}}}return c}function fg(s){let e,t,n,i=-1,r=0;for(let l=0;l<s.length;++l){let u=s[l];if(e===void 0&&(e=u.array.constructor),e!==u.array.constructor)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. BufferAttribute.array must be of consistent array types across matching attributes."),null;if(t===void 0&&(t=u.itemSize),t!==u.itemSize)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. BufferAttribute.itemSize must be consistent across matching attributes."),null;if(n===void 0&&(n=u.normalized),n!==u.normalized)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. BufferAttribute.normalized must be consistent across matching attributes."),null;if(i===-1&&(i=u.gpuType),i!==u.gpuType)return console.error("THREE.BufferGeometryUtils: .mergeAttributes() failed. BufferAttribute.gpuType must be consistent across matching attributes."),null;r+=u.count*t}let a=new e(r),o=new At(a,t,n),c=0;for(let l=0;l<s.length;++l){let u=s[l];if(u.isInterleavedBufferAttribute){let h=c/t;for(let d=0,f=u.count;d<f;d++)for(let p=0;p<t;p++){let v=u.getComponent(d,p);o.setComponent(d+h,p,v)}}else a.set(u.array,c);c+=u.count*t}return i!==void 0&&(o.gpuType=i),o}function Ad(s,e){if(e===Uh)return console.warn("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Geometry already defined as triangles."),s;if(e===ia||e===_o){let t=s.getIndex();if(t===null){let r=[],a=s.getAttribute("position");if(a!==void 0){for(let o=0;o<a.count;o++)r.push(o);s.setIndex(r),t=s.getIndex()}else return console.error("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Undefined position attribute. Processing not possible."),s}let n=t.count-2,i=[];if(e===ia)for(let r=1;r<=n;r++)i.push(t.getX(0)),i.push(t.getX(r)),i.push(t.getX(r+1));else for(let r=0;r<n;r++)r%2===0?(i.push(t.getX(r)),i.push(t.getX(r+1)),i.push(t.getX(r+2))):(i.push(t.getX(r+2)),i.push(t.getX(r+1)),i.push(t.getX(r)));return i.length/3!==n&&console.error("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Unable to generate correct amount of triangles."),s.setIndex(i),s.clearGroups(),s}else return console.error("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Unknown draw mode:",e),s}function ru(s){let e=new Map,t=new Map,n=s.clone();return mg(s,n,function(i,r){e.set(r,i),t.set(i,r)}),n.traverse(function(i){if(!i.isSkinnedMesh)return;let r=i,a=e.get(i),o=a.skeleton.bones;r.skeleton=a.skeleton.clone(),r.bindMatrix.copy(a.bindMatrix),r.skeleton.bones=o.map(function(c){return t.get(c)}),r.bind(r.skeleton,r.bindMatrix)}),n}function mg(s,e,t){t(s,e);for(let n=0;n<s.children.length;n++)mg(s.children[n],e.children[n],t)}var au=class extends Ii{constructor(e){super(e),this.dracoLoader=null,this.ktx2Loader=null,this.meshoptDecoder=null,this.pluginCallbacks=[],this.register(function(t){return new Fd(t)}),this.register(function(t){return new Nd(t)}),this.register(function(t){return new kd(t)}),this.register(function(t){return new qd(t)}),this.register(function(t){return new Xd(t)}),this.register(function(t){return new Kd(t)}),this.register(function(t){return new Od(t)}),this.register(function(t){return new Bd(t)}),this.register(function(t){return new zd(t)}),this.register(function(t){return new Gd(t)}),this.register(function(t){return new Dd(t)}),this.register(function(t){return new Hd(t)}),this.register(function(t){return new Ud(t)}),this.register(function(t){return new Wd(t)}),this.register(function(t){return new Vd(t)}),this.register(function(t){return new Ld(t)}),this.register(function(t){return new ou(t,ft.EXT_MESHOPT_COMPRESSION)}),this.register(function(t){return new ou(t,ft.KHR_MESHOPT_COMPRESSION)}),this.register(function(t){return new jd(t)})}load(e,t,n,i){let r=this,a;if(this.resourcePath!=="")a=this.resourcePath;else if(this.path!==""){let l=is.extractUrlBase(e);a=is.resolveURL(l,this.path)}else a=is.extractUrlBase(e);this.manager.itemStart(e);let o=function(l){i?i(l):console.error(l),r.manager.itemError(e),r.manager.itemEnd(e)},c=new Jr(this.manager);c.setPriority(this.priority),c.setCache(this.cache),c.setPath(this.path),c.setResponseType("arraybuffer"),c.setRequestHeader(this.requestHeader),c.setWithCredentials(this.withCredentials),c.load(e,function(l){try{r.parse(l,a,function(u){t(u),r.manager.itemEnd(e)},o)}catch(u){o(u)}},n,o)}setDRACOLoader(e){return this.dracoLoader=e,this}setKTX2Loader(e){return this.ktx2Loader=e,this}setMeshoptDecoder(e){return this.meshoptDecoder=e,this}register(e){return this.pluginCallbacks.indexOf(e)===-1&&this.pluginCallbacks.push(e),this}unregister(e){return this.pluginCallbacks.indexOf(e)!==-1&&this.pluginCallbacks.splice(this.pluginCallbacks.indexOf(e),1),this}parse(e,t,n,i){let r,a={},o={},c=new TextDecoder;if(typeof e=="string")r=JSON.parse(e);else if(e instanceof ArrayBuffer)if(c.decode(new Uint8Array(e,0,4))===_g){try{a[ft.KHR_BINARY_GLTF]=new Yd(e)}catch(h){i&&i(h);return}r=JSON.parse(a[ft.KHR_BINARY_GLTF].content)}else r=JSON.parse(c.decode(e));else r=e;if(r.asset===void 0||r.asset.version[0]<2){i&&i(new Error("THREE.GLTFLoader: Unsupported asset. glTF versions >=2.0 are supported."));return}let l=new nf(r,{path:t||this.resourcePath||"",crossOrigin:this.crossOrigin,priority:this.priority,cache:this.cache,withCredentials:this.withCredentials,requestHeader:this.requestHeader,manager:this.manager,ktx2Loader:this.ktx2Loader,meshoptDecoder:this.meshoptDecoder});l.fileLoader.setRequestHeader(this.requestHeader);for(let u=0;u<this.pluginCallbacks.length;u++){let h=this.pluginCallbacks[u](l);h.name||console.error("THREE.GLTFLoader: Invalid plugin found: missing name"),o[h.name]=h,a[h.name]=!0}if(r.extensionsUsed)for(let u=0;u<r.extensionsUsed.length;++u){let h=r.extensionsUsed[u],d=r.extensionsRequired||[];switch(h){case ft.KHR_MATERIALS_UNLIT:a[h]=new Id;break;case ft.KHR_DRACO_MESH_COMPRESSION:a[h]=new Jd(r,this.dracoLoader);break;case ft.KHR_TEXTURE_TRANSFORM:a[h]=new $d;break;case ft.KHR_MESH_QUANTIZATION:a[h]=new Zd;break;default:d.indexOf(h)>=0&&o[h]===void 0&&console.warn('THREE.GLTFLoader: Unknown extension "'+h+'".')}}l.setExtensions(a),l.setPlugins(o),l.parse(n,i)}parseAsync(e,t){let n=this;return new Promise(function(i,r){n.parse(e,t,i,r)})}};function Jy(){let s={};return{get:function(e){return s[e]},add:function(e,t){s[e]=t},remove:function(e){delete s[e]},removeAll:function(){s={}}}}function Vt(s,e,t){let n=s.json.materials[e];return n.extensions&&n.extensions[t]?n.extensions[t]:null}var ft={KHR_BINARY_GLTF:"KHR_binary_glTF",KHR_DRACO_MESH_COMPRESSION:"KHR_draco_mesh_compression",KHR_LIGHTS_PUNCTUAL:"KHR_lights_punctual",KHR_MATERIALS_CLEARCOAT:"KHR_materials_clearcoat",KHR_MATERIALS_DIFFUSE_ROUGHNESS:"KHR_materials_diffuse_roughness",KHR_MATERIALS_DISPERSION:"KHR_materials_dispersion",KHR_MATERIALS_IOR:"KHR_materials_ior",KHR_MATERIALS_SHEEN:"KHR_materials_sheen",KHR_MATERIALS_SPECULAR:"KHR_materials_specular",KHR_MATERIALS_TRANSMISSION:"KHR_materials_transmission",KHR_MATERIALS_IRIDESCENCE:"KHR_materials_iridescence",KHR_MATERIALS_ANISOTROPY:"KHR_materials_anisotropy",KHR_MATERIALS_UNLIT:"KHR_materials_unlit",KHR_MATERIALS_VOLUME:"KHR_materials_volume",KHR_TEXTURE_BASISU:"KHR_texture_basisu",KHR_TEXTURE_TRANSFORM:"KHR_texture_transform",KHR_MESH_QUANTIZATION:"KHR_mesh_quantization",KHR_MATERIALS_EMISSIVE_STRENGTH:"KHR_materials_emissive_strength",EXT_MATERIALS_BUMP:"EXT_materials_bump",EXT_TEXTURE_WEBP:"EXT_texture_webp",EXT_TEXTURE_AVIF:"EXT_texture_avif",EXT_MESHOPT_COMPRESSION:"EXT_meshopt_compression",KHR_MESHOPT_COMPRESSION:"KHR_meshopt_compression",EXT_MESH_GPU_INSTANCING:"EXT_mesh_gpu_instancing"},Ld=class{constructor(e){this.parser=e,this.name=ft.KHR_LIGHTS_PUNCTUAL,this.cache={refs:{},uses:{}}}_markDefs(){let e=this.parser,t=this.parser.json.nodes||[];for(let n=0,i=t.length;n<i;n++){let r=t[n];r.extensions&&r.extensions[this.name]&&r.extensions[this.name].light!==void 0&&e._addNodeRef(this.cache,r.extensions[this.name].light)}}_loadLight(e){let t=this.parser,n="light:"+e,i=t.cache.get(n);if(i)return i;let r=t.json,c=((r.extensions&&r.extensions[this.name]||{}).lights||[])[e],l,u=new Ve(16777215);c.color!==void 0&&u.setRGB(c.color[0],c.color[1],c.color[2],Cn);let h=c.range!==void 0?c.range:0;switch(c.type){case"directional":l=new co(u),l.target.position.set(0,0,-1),l.add(l.target);break;case"point":l=new oo(u),l.distance=h;break;case"spot":l=new ao(u),l.distance=h,c.spot=c.spot||{},c.spot.innerConeAngle=c.spot.innerConeAngle!==void 0?c.spot.innerConeAngle:0,c.spot.outerConeAngle=c.spot.outerConeAngle!==void 0?c.spot.outerConeAngle:Math.PI/4,l.angle=c.spot.outerConeAngle,l.penumbra=1-c.spot.innerConeAngle/c.spot.outerConeAngle,l.target.position.set(0,0,-1),l.add(l.target);break;default:throw new Error("THREE.GLTFLoader: Unexpected light type: "+c.type)}return l.position.set(0,0,0),Oi(l,c),c.intensity!==void 0&&(l.intensity=c.intensity),l.name=t.createUniqueName(c.name||"light_"+e),i=Promise.resolve(l),t.cache.add(n,i),i}getDependency(e,t){if(e==="light")return this._loadLight(t)}createNodeAttachment(e){let t=this,n=this.parser,r=n.json.nodes[e],o=(r.extensions&&r.extensions[this.name]||{}).light;return o===void 0?null:this._loadLight(o).then(function(c){return n._getNodeRef(t.cache,o,c)})}},Id=class{constructor(){this.name=ft.KHR_MATERIALS_UNLIT}getMaterialType(){return kn}extendParams(e,t,n){let i=[];e.color=new Ve(1,1,1),e.opacity=1;let r=t.pbrMetallicRoughness;if(r){if(Array.isArray(r.baseColorFactor)){let a=r.baseColorFactor;e.color.setRGB(a[0],a[1],a[2],Cn),e.opacity=a[3]}r.baseColorTexture!==void 0&&i.push(n.assignTexture(e,"map",r.baseColorTexture,jt))}return Promise.all(i)}},Dd=class{constructor(e){this.parser=e,this.name=ft.KHR_MATERIALS_EMISSIVE_STRENGTH}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);return n===null||n.emissiveStrength!==void 0&&(t.emissiveIntensity=n.emissiveStrength),Promise.resolve()}},Fd=class{constructor(e){this.parser=e,this.name=ft.KHR_MATERIALS_CLEARCOAT}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?mn:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);if(n===null)return Promise.resolve();let i=[];if(n.clearcoatFactor!==void 0&&(t.clearcoat=n.clearcoatFactor),n.clearcoatTexture!==void 0&&i.push(this.parser.assignTexture(t,"clearcoatMap",n.clearcoatTexture)),n.clearcoatRoughnessFactor!==void 0&&(t.clearcoatRoughness=n.clearcoatRoughnessFactor),n.clearcoatRoughnessTexture!==void 0&&i.push(this.parser.assignTexture(t,"clearcoatRoughnessMap",n.clearcoatRoughnessTexture)),n.clearcoatNormalTexture!==void 0&&(i.push(this.parser.assignTexture(t,"clearcoatNormalMap",n.clearcoatNormalTexture)),n.clearcoatNormalTexture.scale!==void 0)){let r=n.clearcoatNormalTexture.scale;t.clearcoatNormalScale=new _e(r,r)}return Promise.all(i)}},Nd=class{constructor(e){this.parser=e,this.name=ft.KHR_MATERIALS_DIFFUSE_ROUGHNESS}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?mn:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);if(n===null)return Promise.resolve();let i=[];return t.diffuseRoughness=n.diffuseRoughnessFactor!==void 0?n.diffuseRoughnessFactor:0,n.diffuseRoughnessTexture!==void 0&&i.push(this.parser.assignTexture(t,"diffuseRoughnessMap",n.diffuseRoughnessTexture)),Promise.all(i)}},kd=class{constructor(e){this.parser=e,this.name=ft.KHR_MATERIALS_DISPERSION}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?mn:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);return n===null||(t.dispersion=n.dispersion!==void 0?n.dispersion:0),Promise.resolve()}},Ud=class{constructor(e){this.parser=e,this.name=ft.KHR_MATERIALS_IRIDESCENCE}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?mn:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);if(n===null)return Promise.resolve();let i=[];return n.iridescenceFactor!==void 0&&(t.iridescence=n.iridescenceFactor),n.iridescenceTexture!==void 0&&i.push(this.parser.assignTexture(t,"iridescenceMap",n.iridescenceTexture)),n.iridescenceIor!==void 0&&(t.iridescenceIOR=n.iridescenceIor),n.iridescenceThicknessMinimum!==void 0&&(t.iridescenceThicknessMinimum=n.iridescenceThicknessMinimum),n.iridescenceThicknessMaximum!==void 0&&(t.iridescenceThicknessMaximum=n.iridescenceThicknessMaximum),n.iridescenceThicknessTexture!==void 0&&i.push(this.parser.assignTexture(t,"iridescenceThicknessMap",n.iridescenceThicknessTexture)),Promise.all(i)}},Od=class{constructor(e){this.parser=e,this.name=ft.KHR_MATERIALS_SHEEN}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?mn:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);if(n===null)return Promise.resolve();let i=[];if(t.sheenColor=new Ve(0,0,0),t.sheenRoughness=0,t.sheen=1,n.sheenColorFactor!==void 0){let r=n.sheenColorFactor;t.sheenColor.setRGB(r[0],r[1],r[2],Cn)}return n.sheenRoughnessFactor!==void 0&&(t.sheenRoughness=n.sheenRoughnessFactor),n.sheenColorTexture!==void 0&&i.push(this.parser.assignTexture(t,"sheenColorMap",n.sheenColorTexture,jt)),n.sheenRoughnessTexture!==void 0&&i.push(this.parser.assignTexture(t,"sheenRoughnessMap",n.sheenRoughnessTexture)),Promise.all(i)}},Bd=class{constructor(e){this.parser=e,this.name=ft.KHR_MATERIALS_TRANSMISSION}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?mn:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);if(n===null)return Promise.resolve();let i=[];return n.transmissionFactor!==void 0&&(t.transmission=n.transmissionFactor),n.transmissionTexture!==void 0&&i.push(this.parser.assignTexture(t,"transmissionMap",n.transmissionTexture)),Promise.all(i)}},zd=class{constructor(e){this.parser=e,this.name=ft.KHR_MATERIALS_VOLUME}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?mn:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);if(n===null)return Promise.resolve();let i=[];t.thickness=n.thicknessFactor!==void 0?n.thicknessFactor:0,n.thicknessTexture!==void 0&&i.push(this.parser.assignTexture(t,"thicknessMap",n.thicknessTexture)),t.attenuationDistance=n.attenuationDistance||1/0;let r=n.attenuationColor||[1,1,1];return t.attenuationColor=new Ve().setRGB(r[0],r[1],r[2],Cn),Promise.all(i)}},Gd=class{constructor(e){this.parser=e,this.name=ft.KHR_MATERIALS_IOR}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?mn:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);return n===null||(t.ior=n.ior!==void 0?n.ior:1.5,t.ior===0&&(t.ior=1e3)),Promise.resolve()}},Hd=class{constructor(e){this.parser=e,this.name=ft.KHR_MATERIALS_SPECULAR}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?mn:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);if(n===null)return Promise.resolve();let i=[];t.specularIntensity=n.specularFactor!==void 0?n.specularFactor:1,n.specularTexture!==void 0&&i.push(this.parser.assignTexture(t,"specularIntensityMap",n.specularTexture));let r=n.specularColorFactor||[1,1,1];return t.specularColor=new Ve().setRGB(r[0],r[1],r[2],Cn),n.specularColorTexture!==void 0&&i.push(this.parser.assignTexture(t,"specularColorMap",n.specularColorTexture,jt)),Promise.all(i)}},Vd=class{constructor(e){this.parser=e,this.name=ft.EXT_MATERIALS_BUMP}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?mn:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);if(n===null)return Promise.resolve();let i=[];return t.bumpScale=n.bumpFactor!==void 0?n.bumpFactor:1,n.bumpTexture!==void 0&&i.push(this.parser.assignTexture(t,"bumpMap",n.bumpTexture)),Promise.all(i)}},Wd=class{constructor(e){this.parser=e,this.name=ft.KHR_MATERIALS_ANISOTROPY}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?mn:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);if(n===null)return Promise.resolve();let i=[];return n.anisotropyStrength!==void 0&&(t.anisotropy=n.anisotropyStrength),n.anisotropyRotation!==void 0&&(t.anisotropyRotation=n.anisotropyRotation),n.anisotropyTexture!==void 0&&i.push(this.parser.assignTexture(t,"anisotropyMap",n.anisotropyTexture)),Promise.all(i)}},qd=class{constructor(e){this.parser=e,this.name=ft.KHR_TEXTURE_BASISU}loadTexture(e){let t=this.parser,n=t.json,i=n.textures[e];if(!i.extensions||!i.extensions[this.name])return null;let r=i.extensions[this.name],a=t.options.ktx2Loader;if(!a){if(n.extensionsRequired&&n.extensionsRequired.indexOf(this.name)>=0)throw new Error("THREE.GLTFLoader: setKTX2Loader must be called before loading KTX2 textures");return null}return t.loadTextureImage(e,r.source,a)}},Xd=class{constructor(e){this.parser=e,this.name=ft.EXT_TEXTURE_WEBP}loadTexture(e){let t=this.name,n=this.parser,i=n.json,r=i.textures[e];if(!r.extensions||!r.extensions[t])return null;let a=r.extensions[t],o=i.images[a.source],c=n.textureLoader;if(o.uri){let l=n.options.manager.getHandler(o.uri);l!==null&&(c=l)}return n.loadTextureImage(e,a.source,c)}},Kd=class{constructor(e){this.parser=e,this.name=ft.EXT_TEXTURE_AVIF}loadTexture(e){let t=this.name,n=this.parser,i=n.json,r=i.textures[e];if(!r.extensions||!r.extensions[t])return null;let a=r.extensions[t],o=i.images[a.source],c=n.textureLoader;if(o.uri){let l=n.options.manager.getHandler(o.uri);l!==null&&(c=l)}return n.loadTextureImage(e,a.source,c)}},ou=class{constructor(e,t){this.name=t,this.parser=e}loadBufferView(e){let t=this.parser.json,n=t.bufferViews[e];if(n.extensions&&n.extensions[this.name]){let i=n.extensions[this.name],r=this.parser.getDependency("buffer",i.buffer),a=this.parser.options.meshoptDecoder;if(!a||!a.supported){if(t.extensionsRequired&&t.extensionsRequired.indexOf(this.name)>=0)throw new Error("THREE.GLTFLoader: setMeshoptDecoder must be called before loading compressed files");return null}return r.then(function(o){let c=i.byteOffset||0,l=i.byteLength||0,u=i.count,h=i.byteStride,d=new Uint8Array(o,c,l);return a.decodeGltfBufferAsync?a.decodeGltfBufferAsync(u,h,d,i.mode,i.filter).then(function(f){return f.buffer}):a.ready.then(function(){let f=new ArrayBuffer(u*h);return a.decodeGltfBuffer(new Uint8Array(f),u,h,d,i.mode,i.filter),f})})}else return null}},jd=class{constructor(e){this.name=ft.EXT_MESH_GPU_INSTANCING,this.parser=e}createNodeMesh(e){let t=this.parser.json,n=t.nodes[e];if(!n.extensions||!n.extensions[this.name]||n.mesh===void 0)return null;let i=t.meshes[n.mesh];for(let l of i.primitives)if(l.mode!==oi.TRIANGLES&&l.mode!==oi.TRIANGLE_STRIP&&l.mode!==oi.TRIANGLE_FAN&&l.mode!==void 0)return null;let a=n.extensions[this.name].attributes,o=[],c={};for(let l in a)o.push(this.parser.getDependency("accessor",a[l]).then(u=>(c[l]=u,c[l])));return o.length<1?null:(o.push(this.parser.createNodeMesh(e)),Promise.all(o).then(l=>{let u=l.pop(),h=u.isGroup?u.children:[u],d=l[0].count,f=[];for(let p of h){let v=new $e,g=new q,m=new un,_=new q(1,1,1),w=new Zi(p.geometry,p.material,d);for(let C=0;C<d;C++)c.TRANSLATION&&g.fromBufferAttribute(c.TRANSLATION,C),c.ROTATION&&m.fromBufferAttribute(c.ROTATION,C),c.SCALE&&_.fromBufferAttribute(c.SCALE,C),w.setMatrixAt(C,v.compose(g,m,_));let M=null;for(let C in c)if(C==="_COLOR_0"){let S=c[C];w.instanceColor=new bi(S.array,S.itemSize,S.normalized)}else if(C!=="TRANSLATION"&&C!=="ROTATION"&&C!=="SCALE"){if(M===null){let x=w.geometry;M=new Ft,M.name=x.name;for(let y in x.attributes)M.setAttribute(y,x.attributes[y]);for(let y in x.morphAttributes)M.morphAttributes[y]=x.morphAttributes[y];x.index!==null&&M.setIndex(x.index),M.morphTargetsRelative=x.morphTargetsRelative;for(let y of x.groups)M.addGroup(y.start,y.count,y.materialIndex);x.boundingBox!==null&&(M.boundingBox=x.boundingBox.clone()),x.boundingSphere!==null&&(M.boundingSphere=x.boundingSphere.clone()),M.drawRange.start=x.drawRange.start,M.drawRange.count=x.drawRange.count,M.userData=Object.assign({},x.userData),w.geometry=M}let S=c[C];M.setAttribute(C,new bi(S.array,S.itemSize,S.normalized))}Ot.prototype.copy.call(w,p),this.parser.assignFinalMaterial(w),f.push(w)}return u.isGroup?(u.clear(),u.add(...f),u):f[0]}))}},_g="glTF",Co=12,gg={JSON:1313821514,BIN:5130562},Yd=class{constructor(e){this.name=ft.KHR_BINARY_GLTF,this.content=null,this.body=null;let t=new DataView(e,0,Co),n=new TextDecoder;if(this.header={magic:n.decode(new Uint8Array(e.slice(0,4))),version:t.getUint32(4,!0),length:t.getUint32(8,!0)},this.header.magic!==_g)throw new Error("THREE.GLTFLoader: Unsupported glTF-Binary header.");if(this.header.version<2)throw new Error("THREE.GLTFLoader: Legacy binary file detected.");let i=this.header.length-Co,r=new DataView(e,Co),a=0;for(;a<i;){let o=r.getUint32(a,!0);a+=4;let c=r.getUint32(a,!0);if(a+=4,c===gg.JSON){let l=new Uint8Array(e,Co+a,o);this.content=n.decode(l)}else if(c===gg.BIN){let l=Co+a;this.body=e.slice(l,l+o)}a+=o}if(this.content===null)throw new Error("THREE.GLTFLoader: JSON content not found.")}},Jd=class{constructor(e,t){if(!t)throw new Error("THREE.GLTFLoader: No DRACOLoader instance provided.");this.name=ft.KHR_DRACO_MESH_COMPRESSION,this.json=e,this.dracoLoader=t,this.dracoLoader.preload()}decodePrimitive(e,t){let n=this.json,i=this.dracoLoader,r=e.extensions[this.name].bufferView,a=e.extensions[this.name].attributes,o={},c={},l={};for(let u in a){let h=ef[u]||u.toLowerCase();o[h]=a[u]}for(let u in e.attributes){let h=ef[u]||u.toLowerCase();if(a[u]!==void 0){let d=n.accessors[e.attributes[u]],f=fa[d.componentType];l[h]=f.name,c[h]=d.normalized===!0}}return t.getDependency("bufferView",r).then(function(u){return new Promise(function(h,d){i.decodeDracoFile(u,function(f){for(let p in f.attributes){let v=f.attributes[p],g=c[p];g!==void 0&&(v.normalized=g)}h(f)},o,l,Cn,d)})})}},$d=class{constructor(){this.name=ft.KHR_TEXTURE_TRANSFORM}extendTexture(e,t){if((t.texCoord===void 0||t.texCoord===e.channel)&&t.offset===void 0&&t.rotation===void 0&&t.scale===void 0)return e;if(e=e.clone(),t.texCoord!==void 0&&(e.channel=t.texCoord),t.offset!==void 0&&e.offset.fromArray(t.offset),t.rotation!==void 0&&(e.rotation=t.rotation),t.scale!==void 0&&e.repeat.fromArray(t.scale),t.rotation!==void 0){let n=Math.cos(e.rotation),i=Math.sin(e.rotation);e.matrix.set(e.repeat.x*n,e.repeat.y*i,e.offset.x,-e.repeat.x*i,e.repeat.y*n,e.offset.y,0,0,1),e.matrixAutoUpdate=!1}return e.needsUpdate=!0,e}},Zd=class{constructor(){this.name=ft.KHR_MESH_QUANTIZATION}},cu=class extends Li{constructor(e,t,n,i){super(e,t,n,i)}copySampleValue_(e){let t=this.resultBuffer,n=this.sampleValues,i=this.valueSize,r=e*i*3+i;for(let a=0;a!==i;a++)t[a]=n[r+a];return t}interpolate_(e,t,n,i){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=o*2,l=o*3,u=i-t,h=(n-t)/u,d=h*h,f=d*h,p=e*l,v=p-l,g=-2*f+3*d,m=f-d,_=1-g,w=m-d+h;for(let M=0;M!==o;M++){let C=a[v+M+o],S=a[v+M+c]*u,x=a[p+M+o],y=a[p+M]*u;r[M]=_*C+w*S+g*x+m*y}return r}},$y=new un,Qd=class extends cu{interpolate_(e,t,n,i){let r=super.interpolate_(e,t,n,i);return $y.fromArray(r).normalize().toArray(r),r}},oi={FLOAT:5126,FLOAT_MAT3:35675,FLOAT_MAT4:35676,FLOAT_VEC2:35664,FLOAT_VEC3:35665,FLOAT_VEC4:35666,LINEAR:9729,REPEAT:10497,SAMPLER_2D:35678,POINTS:0,LINES:1,LINE_LOOP:2,LINE_STRIP:3,TRIANGLES:4,TRIANGLE_STRIP:5,TRIANGLE_FAN:6,UNSIGNED_BYTE:5121,UNSIGNED_SHORT:5123},fa={5120:Int8Array,5121:Uint8Array,5122:Int16Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array},bg={9728:It,9729:Ut,9984:Yc,9985:ta,9986:ar,9987:Mn},xg={33071:$n,33648:Dr,10497:Rn},Rd={SCALAR:1,VEC2:2,VEC3:3,VEC4:4,MAT2:4,MAT3:9,MAT4:16},ef={POSITION:"position",NORMAL:"normal",TANGENT:"tangent",TEXCOORD_0:"uv",TEXCOORD_1:"uv1",TEXCOORD_2:"uv2",TEXCOORD_3:"uv3",COLOR_0:"color",WEIGHTS_0:"skinWeight",JOINTS_0:"skinIndex"},Ds={scale:"scale",translation:"position",rotation:"quaternion",weights:"morphTargetInfluences"},Zy={CUBICSPLINE:void 0,LINEAR:js,STEP:Ks},Cd={OPAQUE:"OPAQUE",MASK:"MASK",BLEND:"BLEND"};function Qy(s){return s.DefaultMaterial===void 0&&(s.DefaultMaterial=new pn({color:16777215,emissive:0,metalness:1,roughness:1,transparent:!1,depthTest:!0,side:On})),s.DefaultMaterial}function ur(s,e,t){for(let n in t.extensions)s[n]===void 0&&(e.userData.gltfExtensions=e.userData.gltfExtensions||{},e.userData.gltfExtensions[n]=t.extensions[n])}function Oi(s,e){e.extras!==void 0&&(typeof e.extras=="object"?Object.assign(s.userData,e.extras):console.warn("THREE.GLTFLoader: Ignoring primitive type .extras, "+e.extras))}function eM(s,e,t){let n=!1,i=!1,r=!1;for(let l=0,u=e.length;l<u;l++){let h=e[l];if(h.POSITION!==void 0&&(n=!0),h.NORMAL!==void 0&&(i=!0),h.COLOR_0!==void 0&&(r=!0),n&&i&&r)break}if(!n&&!i&&!r)return Promise.resolve(s);let a=[],o=[],c=[];for(let l=0,u=e.length;l<u;l++){let h=e[l];if(n){let d=h.POSITION!==void 0?t.getDependency("accessor",h.POSITION):s.attributes.position;a.push(d)}if(i){let d=h.NORMAL!==void 0?t.getDependency("accessor",h.NORMAL):s.attributes.normal;o.push(d)}if(r){let d=h.COLOR_0!==void 0?t.getDependency("accessor",h.COLOR_0):s.attributes.color;c.push(d)}}return Promise.all([Promise.all(a),Promise.all(o),Promise.all(c)]).then(function(l){let u=l[0],h=l[1],d=l[2];return n&&(s.morphAttributes.position=u),i&&(s.morphAttributes.normal=h),r&&(s.morphAttributes.color=d),s.morphTargetsRelative=!0,s})}function tM(s,e){if(s.updateMorphTargets(),e.weights!==void 0)for(let t=0,n=e.weights.length;t<n;t++)s.morphTargetInfluences[t]=e.weights[t];if(e.extras&&Array.isArray(e.extras.targetNames)){let t=e.extras.targetNames;if(s.morphTargetInfluences.length===t.length){s.morphTargetDictionary={};for(let n=0,i=t.length;n<i;n++)s.morphTargetDictionary[t[n]]=n}else console.warn("THREE.GLTFLoader: Invalid extras.targetNames length. Ignoring names.")}}function nM(s){let e,t=s.extensions&&s.extensions[ft.KHR_DRACO_MESH_COMPRESSION];if(t?e="draco:"+t.bufferView+":"+t.indices+":"+Pd(t.attributes):e=s.indices+":"+Pd(s.attributes)+":"+s.mode,s.targets!==void 0)for(let n=0,i=s.targets.length;n<i;n++)e+=":"+Pd(s.targets[n]);return e}function Pd(s){let e="",t=Object.keys(s).sort();for(let n=0,i=t.length;n<i;n++)e+=t[n]+":"+s[t[n]]+";";return e}function tf(s){switch(s){case Int8Array:return 1/127;case Uint8Array:return 1/255;case Int16Array:return 1/32767;case Uint16Array:return 1/65535;default:throw new Error("THREE.GLTFLoader: Unsupported normalized accessor component type.")}}function iM(s){return s.search(/\.jpe?g($|\?)/i)>0||s.search(/^data\:image\/jpeg/)===0?"image/jpeg":s.search(/\.webp($|\?)/i)>0||s.search(/^data\:image\/webp/)===0?"image/webp":s.search(/\.ktx2($|\?)/i)>0||s.search(/^data\:image\/ktx2/)===0?"image/ktx2":"image/png"}var sM=new $e,nf=class{constructor(e={},t={}){this.json=e,this.extensions={},this.plugins={},this.options=t,this.cache=new Jy,this.associations=new Map,this.primitiveCache={},this.nodeCache={},this.meshCache={refs:{},uses:{}},this.cameraCache={refs:{},uses:{}},this.lightCache={refs:{},uses:{}},this.sourceCache={},this.textureCache={},this.nodeNamesUsed={};let n=!1,i=-1,r=!1,a=-1;if(typeof navigator<"u"&&typeof navigator.userAgent<"u"){let o=navigator.userAgent;n=/^((?!chrome|android).)*safari/i.test(o)===!0;let c=o.match(/Version\/(\d+)/);i=n&&c?parseInt(c[1],10):-1,r=o.indexOf("Firefox")>-1,a=r?o.match(/Firefox\/([0-9]+)\./)[1]:-1}typeof createImageBitmap>"u"||n&&i<17||r&&a<98?(this.textureLoader=new ti(this.options.manager),this.textureLoader.setPriority(this.options.priority),this.textureLoader.setCache(this.options.cache)):(this.textureLoader=new uo(this.options.manager),this.textureLoader.setPriority(this.options.priority),this.textureLoader.setCache(this.options.cache)),this.textureLoader.setCrossOrigin(this.options.crossOrigin),this.textureLoader.setWithCredentials(this.options.withCredentials),this.textureLoader.setRequestHeader(this.options.requestHeader),this.fileLoader=new Jr(this.options.manager),this.fileLoader.setPriority(this.options.priority),this.fileLoader.setCache(this.options.cache),this.fileLoader.setResponseType("arraybuffer"),(this.options.withCredentials||this.options.crossOrigin==="use-credentials")&&this.fileLoader.setWithCredentials(!0)}setExtensions(e){this.extensions=e}setPlugins(e){this.plugins=e}parse(e,t){let n=this,i=this.json,r=this.extensions;this.cache.removeAll(),this.nodeCache={},this._invokeAll(function(a){return a._markDefs&&a._markDefs()}),Promise.all(this._invokeAll(function(a){return a.beforeRoot&&a.beforeRoot()})).then(function(){return Promise.all([n.getDependencies("scene"),n.getDependencies("animation"),n.getDependencies("camera")])}).then(function(a){let o={scene:a[0][i.scene||0],scenes:a[0],animations:a[1],cameras:a[2],asset:i.asset,parser:n,userData:{}};return ur(r,o,i),Oi(o,i),Promise.all(n._invokeAll(function(c){return c.afterRoot&&c.afterRoot(o)})).then(function(){for(let c of o.scenes)c.updateMatrixWorld();e(o)})}).catch(t)}_markDefs(){let e=this.json.nodes||[],t=this.json.skins||[],n=this.json.meshes||[];for(let i=0,r=t.length;i<r;i++){let a=t[i].joints;for(let o=0,c=a.length;o<c;o++)e[a[o]].isBone=!0}for(let i=0,r=e.length;i<r;i++){let a=e[i];a.mesh!==void 0&&(this._addNodeRef(this.meshCache,a.mesh),a.skin!==void 0&&(n[a.mesh].isSkinnedMesh=!0)),a.camera!==void 0&&this._addNodeRef(this.cameraCache,a.camera)}}_addNodeRef(e,t){t!==void 0&&(e.refs[t]===void 0&&(e.refs[t]=e.uses[t]=0),e.refs[t]++)}_getNodeRef(e,t,n){if(e.refs[t]<=1)return n;let i=n.clone(),r=(a,o)=>{let c=this.associations.get(a);c!=null&&this.associations.set(o,c);for(let[l,u]of a.children.entries())r(u,o.children[l])};return r(n,i),i.name+="_instance_"+e.uses[t]++,i}_invokeOne(e){let t=Object.values(this.plugins);t.push(this);for(let n=0;n<t.length;n++){let i=e(t[n]);if(i)return i}return null}_invokeAll(e){let t=Object.values(this.plugins);t.unshift(this);let n=[];for(let i=0;i<t.length;i++){let r=e(t[i]);r&&n.push(r)}return n}getDependency(e,t){let n=e+":"+t,i=this.cache.get(n);if(!i){switch(e){case"scene":i=this.loadScene(t);break;case"node":i=this._invokeOne(function(r){return r.loadNode&&r.loadNode(t)});break;case"mesh":i=this._invokeOne(function(r){return r.loadMesh&&r.loadMesh(t)});break;case"accessor":i=this.loadAccessor(t);break;case"bufferView":i=this._invokeOne(function(r){return r.loadBufferView&&r.loadBufferView(t)});break;case"buffer":i=this.loadBuffer(t);break;case"material":i=this._invokeOne(function(r){return r.loadMaterial&&r.loadMaterial(t)});break;case"texture":i=this._invokeOne(function(r){return r.loadTexture&&r.loadTexture(t)});break;case"skin":i=this.loadSkin(t);break;case"animation":i=this._invokeOne(function(r){return r.loadAnimation&&r.loadAnimation(t)});break;case"camera":i=this.loadCamera(t);break;default:if(i=this._invokeOne(function(r){return r!=this&&r.getDependency&&r.getDependency(e,t)}),!i)throw new Error("Unknown type: "+e);break}this.cache.add(n,i)}return i}getDependencies(e){let t=this.cache.get(e);if(!t){let n=this,i=this.json[e+(e==="mesh"?"es":"s")]||[];t=Promise.all(i.map(function(r,a){return n.getDependency(e,a)})),this.cache.add(e,t)}return t}loadBuffer(e){let t=this.json.buffers[e],n=this.fileLoader;if(t.type&&t.type!=="arraybuffer")throw new Error("THREE.GLTFLoader: "+t.type+" buffer type is not supported.");if(t.uri===void 0&&e===0)return Promise.resolve(this.extensions[ft.KHR_BINARY_GLTF].body);let i=this.options;return new Promise(function(r,a){n.load(is.resolveURL(t.uri,i.path),r,void 0,function(){a(new Error('THREE.GLTFLoader: Failed to load buffer "'+t.uri+'".'))})})}loadBufferView(e){let t=this.json.bufferViews[e];return this.getDependency("buffer",t.buffer).then(function(n){let i=t.byteLength||0,r=t.byteOffset||0;return n.slice(r,r+i)})}loadAccessor(e){let t=this,n=this.json,i=this.json.accessors[e];if(i.bufferView===void 0&&i.sparse===void 0){let a=Rd[i.type],o=fa[i.componentType],c=i.normalized===!0,l=new o(i.count*a);return Promise.resolve(new At(l,a,c))}let r=[];return i.bufferView!==void 0?r.push(this.getDependency("bufferView",i.bufferView)):r.push(null),i.sparse!==void 0&&(r.push(this.getDependency("bufferView",i.sparse.indices.bufferView)),r.push(this.getDependency("bufferView",i.sparse.values.bufferView))),Promise.all(r).then(function(a){let o=a[0],c=Rd[i.type],l=fa[i.componentType],u=l.BYTES_PER_ELEMENT,h=u*c,d=i.byteOffset||0,f=i.bufferView!==void 0?n.bufferViews[i.bufferView].byteStride:void 0,p=i.normalized===!0,v,g;if(f&&f!==h){let m=Math.floor(d/f),_="InterleavedBuffer:"+i.bufferView+":"+i.componentType+":"+m+":"+i.count,w=t.cache.get(_);w||(v=new l(o,m*f,i.count*f/u),w=new Br(v,f/u),t.cache.add(_,w)),g=new zr(w,c,d%f/u,p)}else o===null?v=new l(i.count*c):v=new l(o,d,i.count*c),g=new At(v,c,p);if(i.sparse!==void 0){let m=Rd.SCALAR,_=fa[i.sparse.indices.componentType],w=i.sparse.indices.byteOffset||0,M=i.sparse.values.byteOffset||0,C=new _(a[1],w,i.sparse.count*m),S=new l(a[2],M,i.sparse.count*c);o!==null&&(g=new At(g.array.slice(),g.itemSize,g.normalized)),g.normalized=!1;for(let x=0,y=C.length;x<y;x++){let E=C[x];if(g.setX(E,S[x*c]),c>=2&&g.setY(E,S[x*c+1]),c>=3&&g.setZ(E,S[x*c+2]),c>=4&&g.setW(E,S[x*c+3]),c>=5)throw new Error("THREE.GLTFLoader: Unsupported itemSize in sparse BufferAttribute.")}g.normalized=p}return g})}loadTexture(e){let t=this.json,n=this.options,r=t.textures[e].source,a=t.images[r],o=this.textureLoader;if(a.uri){let c=n.manager.getHandler(a.uri);c!==null&&(o=c)}return this.loadTextureImage(e,r,o)}loadTextureImage(e,t,n){let i=this,r=this.json,a=r.textures[e],o=r.images[t],c=(o.uri||o.bufferView)+":"+a.sampler;if(this.textureCache[c])return this.textureCache[c];let l=this.loadImageSource(t,n).then(function(u){u.flipY=!1,u.name=a.name||o.name||"",u.name===""&&typeof o.uri=="string"&&o.uri.startsWith("data:image/")===!1&&(u.name=o.uri);let d=(r.samplers||{})[a.sampler]||{};return u.magFilter=bg[d.magFilter]||Ut,u.minFilter=bg[d.minFilter]||Mn,u.wrapS=xg[d.wrapS]||Rn,u.wrapT=xg[d.wrapT]||Rn,u.generateMipmaps=!u.isCompressedTexture&&u.minFilter!==It&&u.minFilter!==Ut,i.associations.set(u,{textures:e}),u}).catch(function(){return null});return this.textureCache[c]=l,l}loadImageSource(e,t){let n=this,i=this.json,r=this.options;if(this.sourceCache[e]!==void 0)return this.sourceCache[e].then(d=>d.clone());let a=i.images[e],o=self.URL||self.webkitURL,c=a.uri||"",l=!1,u;if(t.isKTX2Loader===!0&&a.bufferView!==void 0)u=n.getDependency("bufferView",a.bufferView).then(function(d){return new Promise(function(f,p){t.parse(d,f,p)})});else{if(a.bufferView!==void 0)c=n.getDependency("bufferView",a.bufferView).then(function(d){l=!0;let f=new Blob([d],{type:a.mimeType});return c=o.createObjectURL(f),c});else if(a.uri===void 0)throw new Error("THREE.GLTFLoader: Image "+e+" is missing URI and bufferView");u=Promise.resolve(c).then(function(d){return new Promise(function(f,p){let v=f;t.isImageBitmapLoader===!0&&(v=function(g){let m=new hn(g);m.needsUpdate=!0,f(m)}),t.load(is.resolveURL(d,r.path),v,void 0,p)})})}let h=u.then(function(d){return l===!0&&o.revokeObjectURL(c),Oi(d,a),d.userData.mimeType=a.mimeType||iM(a.uri),d}).catch(function(d){throw console.error("THREE.GLTFLoader: Couldn't load texture",c),d});return this.sourceCache[e]=h,h}assignTexture(e,t,n,i){let r=this;return this.getDependency("texture",n.index).then(function(a){if(!a)return null;if(n.texCoord!==void 0&&n.texCoord>0&&(a=a.clone(),a.channel=n.texCoord),r.extensions[ft.KHR_TEXTURE_TRANSFORM]){let o=n.extensions!==void 0?n.extensions[ft.KHR_TEXTURE_TRANSFORM]:void 0;if(o){let c=r.associations.get(a);a=r.extensions[ft.KHR_TEXTURE_TRANSFORM].extendTexture(a,o),r.associations.set(a,c)}}return i!==void 0&&(a.colorSpace=i),e[t]=a,a})}assignFinalMaterial(e){let t=e.geometry,n=e.material,i=t.attributes.tangent===void 0,r=t.attributes.color!==void 0,a=t.attributes.normal===void 0;if(e.isPoints){let o="PointsMaterial:"+n.uuid,c=this.cache.get(o);c||(c=new Vr,Nn.prototype.copy.call(c,n),c.color.copy(n.color),c.map=n.map,c.sizeAttenuation=!1,this.cache.add(o,c)),n=c}else if(e.isLine){let o="LineBasicMaterial:"+n.uuid,c=this.cache.get(o);c||(c=new Hr,Nn.prototype.copy.call(c,n),c.color.copy(n.color),c.map=n.map,this.cache.add(o,c)),n=c}if(i||r||a){let o="ClonedMaterial:"+n.uuid+":";i&&(o+="derivative-tangents:"),r&&(o+="vertex-colors:"),a&&(o+="flat-shading:");let c=this.cache.get(o);c||(c=n.clone(),r&&(c.vertexColors=!0),a&&(c.flatShading=!0),i&&(c.normalScale&&(c.normalScale.y*=-1),c.clearcoatNormalScale&&(c.clearcoatNormalScale.y*=-1)),this.cache.add(o,c),this.associations.set(c,this.associations.get(n))),n=c}e.material=n}getMaterialType(){return pn}loadMaterial(e){let t=this,n=this.json,i=this.extensions,r=n.materials[e],a,o={},c=r.extensions||{},l=[];if(c[ft.KHR_MATERIALS_UNLIT]){let h=i[ft.KHR_MATERIALS_UNLIT];a=h.getMaterialType(),l.push(h.extendParams(o,r,t))}else{let h=r.pbrMetallicRoughness||{};if(o.color=new Ve(1,1,1),o.opacity=1,Array.isArray(h.baseColorFactor)){let d=h.baseColorFactor;o.color.setRGB(d[0],d[1],d[2],Cn),o.opacity=d[3]}h.baseColorTexture!==void 0&&l.push(t.assignTexture(o,"map",h.baseColorTexture,jt)),o.metalness=h.metallicFactor!==void 0?h.metallicFactor:1,o.roughness=h.roughnessFactor!==void 0?h.roughnessFactor:1,h.metallicRoughnessTexture!==void 0&&(l.push(t.assignTexture(o,"metalnessMap",h.metallicRoughnessTexture)),l.push(t.assignTexture(o,"roughnessMap",h.metallicRoughnessTexture))),a=this._invokeOne(function(d){return d.getMaterialType&&d.getMaterialType(e)}),l.push(Promise.all(this._invokeAll(function(d){return d.extendMaterialParams&&d.extendMaterialParams(e,o)})))}r.doubleSided===!0&&(o.side=en);let u=r.alphaMode||Cd.OPAQUE;if(u===Cd.BLEND?(o.transparent=!0,o.depthWrite=!1):(o.transparent=!1,u===Cd.MASK&&(o.alphaTest=r.alphaCutoff!==void 0?r.alphaCutoff:.5)),r.normalTexture!==void 0&&a!==kn&&(l.push(t.assignTexture(o,"normalMap",r.normalTexture)),o.normalScale=new _e(1,1),r.normalTexture.scale!==void 0)){let h=r.normalTexture.scale;o.normalScale.set(h,h)}if(r.occlusionTexture!==void 0&&a!==kn&&(l.push(t.assignTexture(o,"aoMap",r.occlusionTexture)),r.occlusionTexture.strength!==void 0&&(o.aoMapIntensity=r.occlusionTexture.strength)),r.emissiveFactor!==void 0&&a!==kn){let h=r.emissiveFactor;o.emissive=new Ve().setRGB(h[0],h[1],h[2],Cn)}return r.emissiveTexture!==void 0&&a!==kn&&l.push(t.assignTexture(o,"emissiveMap",r.emissiveTexture,jt)),Promise.all(l).then(function(){let h=new a(o);return r.name&&(h.name=r.name),Oi(h,r),t.associations.set(h,{materials:e}),r.extensions&&ur(i,h,r),h})}createUniqueName(e){let t=Lt.sanitizeNodeName(e||"");return t in this.nodeNamesUsed?t+"_"+ ++this.nodeNamesUsed[t]:(this.nodeNamesUsed[t]=0,t)}loadGeometries(e){let t=this,n=this.extensions,i=this.primitiveCache;function r(o){return n[ft.KHR_DRACO_MESH_COMPRESSION].decodePrimitive(o,t).then(function(c){return vg(c,o,t)})}let a=[];for(let o=0,c=e.length;o<c;o++){let l=e[o],u=nM(l),h=i[u];if(h)a.push(h.promise);else{let d;l.extensions&&l.extensions[ft.KHR_DRACO_MESH_COMPRESSION]?d=r(l):d=vg(new Ft,l,t),l.mode===oi.TRIANGLE_STRIP?d=d.then(f=>Ad(f,_o)):l.mode===oi.TRIANGLE_FAN&&(d=d.then(f=>Ad(f,ia))),i[u]={primitive:l,promise:d},a.push(d)}}return Promise.all(a)}loadMesh(e){let t=this,n=this.json,i=this.extensions,r=n.meshes[e],a=r.primitives,o=[];for(let c=0,l=a.length;c<l;c++){let u=a[c].material===void 0?Qy(this.cache):this.getDependency("material",a[c].material);o.push(u)}return o.push(t.loadGeometries(a)),Promise.all(o).then(async function(c){let l=c.slice(0,c.length-1),u=c[c.length-1],h=[];for(let f=0,p=u.length;f<p;f++){let v=u[f],g=a[f],m,_=l[f];if(g.mode===oi.TRIANGLES||g.mode===oi.TRIANGLE_STRIP||g.mode===oi.TRIANGLE_FAN||g.mode===void 0){let w=r.isSkinnedMesh===!0,M=v.hasAttribute("skinIndex")&&v.hasAttribute("skinWeight");w&&M===!1&&console.warn("THREE.GLTFLoader: Missing skinIndex or skinWeight attributes. Skinning disabled."),m=w&&M?new za(v,_):new bt(v,_),m.isSkinnedMesh===!0&&m.normalizeSkinWeights()}else if(g.mode===oi.LINES)m=new Ha(v,_);else if(g.mode===oi.LINE_STRIP)m=new Qs(v,_);else if(g.mode===oi.LINE_LOOP)m=new Va(v,_);else if(g.mode===oi.POINTS)m=new Wa(v,_);else throw new Error("THREE.GLTFLoader: Primitive mode unsupported: "+g.mode);Object.keys(m.geometry.morphAttributes).length>0&&tM(m,r),m.name=t.createUniqueName(r.name||"mesh_"+e),Oi(m,r),g.extensions&&ur(i,m,g),t.assignFinalMaterial(m),h.push(m)}for(let f=0,p=h.length;f<p;f++)t.associations.set(h[f],{meshes:e,primitives:f});if(h.length===1)return r.extensions&&ur(i,h[0],r),h[0];let d=new mt;r.extensions&&ur(i,d,r),t.associations.set(d,{meshes:e});for(let f=0,p=h.length;f<p;f++)d.add(h[f]);return d})}loadCamera(e){let t,n=this.json.cameras[e],i=n[n.type];if(!i){console.warn("THREE.GLTFLoader: Missing camera parameters.");return}return n.type==="perspective"?t=new Zt(sa.radToDeg(i.yfov),i.aspectRatio||1,i.znear||1,i.zfar||2e6):n.type==="orthographic"&&(t=new ni(-i.xmag,i.xmag,i.ymag,-i.ymag,i.znear,i.zfar)),n.name&&(t.name=this.createUniqueName(n.name)),Oi(t,n),Promise.resolve(t)}loadSkin(e){let t=this.json.skins[e],n=[];for(let i=0,r=t.joints.length;i<r;i++)n.push(this._loadNodeShallow(t.joints[i]));return t.inverseBindMatrices!==void 0?n.push(this.getDependency("accessor",t.inverseBindMatrices)):n.push(null),Promise.all(n).then(function(i){let r=i.pop(),a=i,o=[],c=[];for(let l=0,u=a.length;l<u;l++){let h=a[l];if(h){o.push(h);let d=new $e;r!==null&&d.fromArray(r.array,l*16),c.push(d)}else console.warn('THREE.GLTFLoader: Joint "%s" could not be found.',t.joints[l])}return new Ga(o,c)})}loadAnimation(e){let t=this.json,n=this,i=t.animations[e],r=i.name?i.name:"animation_"+e,a=[],o=[],c=[],l=[],u=[];for(let h=0,d=i.channels.length;h<d;h++){let f=i.channels[h],p=i.samplers[f.sampler],v=f.target,g=v.node,m=i.parameters!==void 0?i.parameters[p.input]:p.input,_=i.parameters!==void 0?i.parameters[p.output]:p.output;v.node!==void 0&&(a.push(this.getDependency("node",g)),o.push(this.getDependency("accessor",m)),c.push(this.getDependency("accessor",_)),l.push(p),u.push(v))}return Promise.all([Promise.all(a),Promise.all(o),Promise.all(c),Promise.all(l),Promise.all(u)]).then(function(h){let d=h[0],f=h[1],p=h[2],v=h[3],g=h[4],m=[];for(let w=0,M=d.length;w<M;w++){let C=d[w],S=f[w],x=p[w],y=v[w],E=g[w];if(C===void 0)continue;C.updateMatrix&&C.updateMatrix();let b=n._createAnimationTracks(C,S,x,y,E);if(b)for(let A=0;A<b.length;A++)m.push(b[A])}let _=new tr(r,void 0,m);return Oi(_,i),_})}createNodeMesh(e){let t=this.json,n=this,i=t.nodes[e];return i.mesh===void 0?null:n.getDependency("mesh",i.mesh).then(function(r){let a=n._getNodeRef(n.meshCache,i.mesh,r);return i.weights!==void 0&&a.traverse(function(o){if(o.isMesh)for(let c=0,l=i.weights.length;c<l;c++)o.morphTargetInfluences[c]=i.weights[c]}),a})}loadNode(e){let t=this.json,n=this,i=t.nodes[e],r=n._loadNodeShallow(e),a=[],o=i.children||[];for(let l=0,u=o.length;l<u;l++)a.push(n.getDependency("node",o[l]));let c=i.skin===void 0?Promise.resolve(null):n.getDependency("skin",i.skin);return Promise.all([r,Promise.all(a),c]).then(function(l){let u=l[0],h=l[1],d=l[2];d!==null&&u.traverse(function(f){f.isSkinnedMesh&&f.bind(d,sM)});for(let f=0,p=h.length;f<p;f++)u.add(h[f]);if(u.userData.pivot!==void 0&&h.length>0){let f=u.userData.pivot,p=h[0];u.pivot=new q().fromArray(f),u.position.x-=f[0],u.position.y-=f[1],u.position.z-=f[2],p.position.set(0,0,0),delete u.userData.pivot}return u})}_loadNodeShallow(e){let t=this.json,n=this.extensions,i=this;if(this.nodeCache[e]!==void 0)return this.nodeCache[e];let r=t.nodes[e],a=r.name?i.createUniqueName(r.name):"",o=[],c=i._invokeOne(function(l){return l.createNodeMesh&&l.createNodeMesh(e)});return c&&o.push(c),r.camera!==void 0&&o.push(i.getDependency("camera",r.camera).then(function(l){return i._getNodeRef(i.cameraCache,r.camera,l)})),i._invokeAll(function(l){return l.createNodeAttachment&&l.createNodeAttachment(e)}).forEach(function(l){o.push(l)}),this.nodeCache[e]=Promise.all(o).then(function(l){let u;if(r.isBone===!0?u=new Gr:l.length>1?u=new mt:l.length===1?u=l[0]:u=new Ot,u!==l[0])for(let h=0,d=l.length;h<d;h++)u.add(l[h]);if(r.name&&(u.userData.name=r.name,u.name=a),Oi(u,r),r.extensions&&ur(n,u,r),r.matrix!==void 0){let h=new $e;h.fromArray(r.matrix),u.applyMatrix4(h)}else r.translation!==void 0&&u.position.fromArray(r.translation),r.rotation!==void 0&&u.quaternion.fromArray(r.rotation),r.scale!==void 0&&u.scale.fromArray(r.scale);if(!i.associations.has(u))i.associations.set(u,{});else if(r.mesh!==void 0&&i.meshCache.refs[r.mesh]>1){let h=i.associations.get(u);i.associations.set(u,{...h})}return i.associations.get(u).nodes=e,u}),this.nodeCache[e]}loadScene(e){let t=this.extensions,n=this.json.scenes[e],i=this,r=new mt;n.name&&(r.name=i.createUniqueName(n.name)),Oi(r,n),n.extensions&&ur(t,r,n);let a=n.nodes||[],o=[];for(let c=0,l=a.length;c<l;c++)o.push(i.getDependency("node",a[c]));return Promise.all(o).then(function(c){for(let u=0,h=c.length;u<h;u++){let d=c[u];d.parent!==null?r.add(ru(d)):r.add(d)}let l=u=>{let h=new Map;for(let[d,f]of i.associations)(d instanceof Nn||d instanceof hn)&&h.set(d,f);return u.traverse(d=>{let f=i.associations.get(d);f!=null&&h.set(d,f)}),h};return i.associations=l(r),r})}_createAnimationTracks(e,t,n,i,r){let a=[],o=e.name?e.name:e.uuid,c=[];function l(f){f.morphTargetInfluences&&c.push(f.name?f.name:f.uuid)}Ds[r.path]===Ds.weights?(l(e),e.isGroup&&e.children.forEach(l)):c.push(o);let u;switch(Ds[r.path]){case Ds.weights:u=es;break;case Ds.rotation:u=ts;break;case Ds.translation:case Ds.scale:u=Ts;break;default:n.itemSize===1?u=es:u=Ts;break}let h=i.interpolation!==void 0?Zy[i.interpolation]:js,d=this._getArrayFromAccessor(n);for(let f=0,p=c.length;f<p;f++){let v=new u(c[f]+"."+Ds[r.path],t.array,d,h);i.interpolation==="CUBICSPLINE"&&this._createCubicSplineTrackInterpolant(v),a.push(v)}return a}_getArrayFromAccessor(e){let t=e.array;if(e.normalized){let n=tf(t.constructor),i=new Float32Array(t.length);for(let r=0,a=t.length;r<a;r++)i[r]=t[r]*n;t=i}return t}_createCubicSplineTrackInterpolant(e){e.createInterpolant=function(n){let i=this instanceof ts?Qd:cu;return new i(this.times,this.values,this.getValueSize()/3,n)},e.createInterpolant.isInterpolantFactoryMethodGLTFCubicSpline=!0}};function rM(s,e,t){let n=e.attributes,i=new Pn;if(n.POSITION!==void 0){let o=t.json.accessors[n.POSITION],c=o.min,l=o.max;if(c!==void 0&&l!==void 0){if(i.set(new q(c[0],c[1],c[2]),new q(l[0],l[1],l[2])),o.normalized){let u=tf(fa[o.componentType]);i.min.multiplyScalar(u),i.max.multiplyScalar(u)}}else{console.warn("THREE.GLTFLoader: Missing min/max properties for accessor POSITION.");return}}else return;let r=e.targets;if(r!==void 0){let o=new q,c=new q;for(let l=0,u=r.length;l<u;l++){let h=r[l];if(h.POSITION!==void 0){let d=t.json.accessors[h.POSITION],f=d.min,p=d.max;if(f!==void 0&&p!==void 0){if(c.setX(Math.max(Math.abs(f[0]),Math.abs(p[0]))),c.setY(Math.max(Math.abs(f[1]),Math.abs(p[1]))),c.setZ(Math.max(Math.abs(f[2]),Math.abs(p[2]))),d.normalized){let v=tf(fa[d.componentType]);c.multiplyScalar(v)}o.max(c)}else console.warn("THREE.GLTFLoader: Missing min/max properties for accessor POSITION.")}}i.expandByVector(o)}s.boundingBox=i;let a=new Fn;i.getCenter(a.center),a.radius=i.min.distanceTo(i.max)/2,s.boundingSphere=a}function vg(s,e,t){let n=e.attributes,i=[];function r(a,o){return t.getDependency("accessor",a).then(function(c){s.setAttribute(o,c)})}for(let a in n){let o=ef[a]||a.toLowerCase();o in s.attributes||i.push(r(n[a],o))}if(e.indices!==void 0&&!s.index){let a=t.getDependency("accessor",e.indices).then(function(o){s.setIndex(o)});i.push(a)}return ht.workingColorSpace!==Cn&&"COLOR_0"in n&&console.warn(`THREE.GLTFLoader: Converting vertex colors from "srgb-linear" to "${ht.workingColorSpace}" not supported.`),Oi(s,e),rM(s,e,t),Promise.all(i).then(function(){return e.targets!==void 0?eM(s,e.targets,t):s})}var yg=(function(){var s="b9H79Tebbbe8Fv9Gbb9Gvuuuuueu9Giuuub9Geueu9Giuuueuixkbeeeddddillviebeoweuecj:Gdkr;Neqo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bb8A9TW79O9V9Wt9F9KW9J9V9KW9wWVtW949c919M9MWVbeY9TW79O9V9Wt9F9KW9J9V9KW69U9KW949c919M9MWVbdE9TW79O9V9Wt9F9KW9J9V9KW69U9KW949tWG91W9U9JWbiL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9p9JtblK9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9r919HtbvL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWVT949WboY9TW79O9V9Wt9F9KW9J9V9KWS9P2tWVJ9V29VVbrl79IV9Rbwq:VZkdbk:XYi5ud9:du8Jjjjjbcj;kb9Rgv8Kjjjjbc9:hodnalTmbcuhoaiRbbgrc;WeGc:Ge9hmbarcsGgwce0mbc9:hoalcufadcd4cbawEgDadfgrcKcaawEgqaraq0Egk6mbaicefhxcj;abad9Uc;WFbGcjdadca0EhmaialfgPar9Rgoadfhsavaoadz:jjjjbgzceVhHcbhOdndninaeaO9nmeaPax9RaD6mdamaeaO9RaOamfgoae6EgAcsfglc9WGhCabaOad2fhXaAcethQaxaDfhiaOaeaoaeao6E9RhLalcl4cifcd4hKazcj;cbfaAfhYcbh8AazcjdfhEaHh3incbh5dnawTmbaxa8Acd4fRbbh5kcbh8Eazcj;cbfhqinaih8Fdndndndna5a8Ecet4ciGgoc9:fPdebdkaPa8F9RaA6mrazcj;cbfa8EaA2fa8FaAz:jjjjb8Aa8FaAfhixdkazcj;cbfa8EaA2fcbaAz:kjjjb8Aa8FhixekaPa8F9RaK6mva8FaKfhidnaCTmbaPai9RcK6mbaocdtc:q:G:cjbfcj:G:cjbawEhaczhrcbhlinargoc9Wfghaqfhrdndndndndndnaaa8Fahco4fRbbalcoG4ciGcdtfydbPDbedvivvvlvkar9cb83bwar9cb83bbxlkarcbaiRbdai8Xbb9c:c:qj:bw9:9c:q;c1:I1e:d9c:b:c:e1z9:gg9cjjjjjz:dg8J9qE86bbaqaofgrcGfcbaicdfa8J9c8N1:NfghRbbag9cjjjjjw:dg8J9qE86bbarcVfcbaha8J9c8M1:NfghRbbag9cjjjjjl:dg8J9qE86bbarc7fcbaha8J9c8L1:NfghRbbag9cjjjjjd:dg8J9qE86bbarctfcbaha8J9c8K1:NfghRbbag9cjjjjje:dg8J9qE86bbarc91fcbaha8J9c8J1:NfghRbbag9cjjjj;ab:dg8J9qE86bbarc4fcbaha8J9cg1:NfghRbbag9cjjjja:dg8J9qE86bbarc93fcbaha8J9ch1:NfghRbbag9cjjjjz:dgg9qE86bbarc94fcbahag9ca1:NfghRbbai8Xbe9c:c:qj:bw9:9c:q;c1:I1e:d9c:b:c:e1z9:gg9cjjjjjz:dg8J9qE86bbarc95fcbaha8J9c8N1:NfgiRbbag9cjjjjjw:dg8J9qE86bbarc96fcbaia8J9c8M1:NfgiRbbag9cjjjjjl:dg8J9qE86bbarc97fcbaia8J9c8L1:NfgiRbbag9cjjjjjd:dg8J9qE86bbarc98fcbaia8J9c8K1:NfgiRbbag9cjjjjje:dg8J9qE86bbarc99fcbaia8J9c8J1:NfgiRbbag9cjjjj;ab:dg8J9qE86bbarc9:fcbaia8J9cg1:NfgiRbbag9cjjjja:dg8J9qE86bbarcufcbaia8J9ch1:NfgiRbbag9cjjjjz:dgg9qE86bbaiag9ca1:NfhixikaraiRblaiRbbghco4g8Ka8KciSg8KE86bbaqaofgrcGfaiclfa8Kfg8KRbbahcl4ciGg8La8LciSg8LE86bbarcVfa8Ka8Lfg8KRbbahcd4ciGg8La8LciSg8LE86bbarc7fa8Ka8Lfg8KRbbahciGghahciSghE86bbarctfa8Kahfg8KRbbaiRbeghco4g8La8LciSg8LE86bbarc91fa8Ka8Lfg8KRbbahcl4ciGg8La8LciSg8LE86bbarc4fa8Ka8Lfg8KRbbahcd4ciGg8La8LciSg8LE86bbarc93fa8Ka8Lfg8KRbbahciGghahciSghE86bbarc94fa8Kahfg8KRbbaiRbdghco4g8La8LciSg8LE86bbarc95fa8Ka8Lfg8KRbbahcl4ciGg8La8LciSg8LE86bbarc96fa8Ka8Lfg8KRbbahcd4ciGg8La8LciSg8LE86bbarc97fa8Ka8Lfg8KRbbahciGghahciSghE86bbarc98fa8KahfghRbbaiRbigico4g8Ka8KciSg8KE86bbarc99faha8KfghRbbaicl4ciGg8Ka8KciSg8KE86bbarc9:faha8KfghRbbaicd4ciGg8Ka8KciSg8KE86bbarcufaha8KfgrRbbaiciGgiaiciSgiE86bbaraifhixdkaraiRbwaiRbbghcl4g8Ka8KcsSg8KE86bbaqaofgrcGfaicwfa8Kfg8KRbbahcsGghahcsSghE86bbarcVfa8KahfghRbbaiRbeg8Kcl4g8La8LcsSg8LE86bbarc7faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarctfaha8KfghRbbaiRbdg8Kcl4g8La8LcsSg8LE86bbarc91faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc4faha8KfghRbbaiRbig8Kcl4g8La8LcsSg8LE86bbarc93faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc94faha8KfghRbbaiRblg8Kcl4g8La8LcsSg8LE86bbarc95faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc96faha8KfghRbbaiRbvg8Kcl4g8La8LcsSg8LE86bbarc97faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc98faha8KfghRbbaiRbog8Kcl4g8La8LcsSg8LE86bbarc99faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc9:faha8KfghRbbaiRbrgicl4g8Ka8KcsSg8KE86bbarcufaha8KfgrRbbaicsGgiaicsSgiE86bbaraifhixekarai8Pbw83bwarai8Pbb83bbaiczfhikdnaoaC9pmbalcdfhlaoczfhraPai9RcL0mekkaoaC6moaimexokaCmva8FTmvkaqaAfhqa8Ecefg8Ecl9hmbkdndndndnawTmbasa8Acd4fRbbgociGPlbedrbkaATmdaza8Afh8Fazcj;cbfhhcbh8EaEhaina8FRbbhraahocbhlinaoahalfRbbgqce4cbaqceG9R7arfgr86bbaoadfhoaAalcefgl9hmbkaacefhaa8Fcefh8FahaAfhha8Ecefg8Ecl9hmbxikkaATmeaza8Afhaazcj;cbfhhcbhoceh8EaYh8FinaEaofhlaa8Vbbhrcbhoinala8FaofRbbcwtahaofRbbgqVc;:FiGce4cbaqceG9R7arfgr87bbaladfhlaLaocefgofmbka8FaQfh8FcdhoaacdfhaahaQfhha8EceGhlcbh8EalmbxdkkaATmbaocl4h8Eaza8AfRbbhqcwhoa3hlinalRbbaotaqVhqalcefhlaocwfgoca9hmbkcbhhaEh8FaYhainazcj;cbfahfRbbhrcwhoaahlinalRbbaotarVhralaAfhlaocwfgoca9hmbkara8E94aq7hqcbhoa8Fhlinalaqao486bbalcefhlaocwfgoca9hmbka8Fadfh8FaacefhaahcefghaA9hmbkkaEclfhEa3clfh3a8Aclfg8Aad6mbkaXazcjdfaAad2z:jjjjb8AazazcjdfaAcufad2fadz:jjjjb8AaAaOfhOaihxaimbkc9:hoxdkcbc99aPax9RakSEhoxekc9:hokavcj;kbf8Kjjjjbaok:ysezu8Jjjjjbc;ae9Rgv8Kjjjjbc9:hodnalaeci9UgrcHf6mbcuhoaiRbbgwc;WeGc;Ge9hmbawcsGgDce0mbavc;abfcFecjez:kjjjb8Aav9cu83iUav9cu83i8Wav9cu83iyav9cu83iaav9cu83iKav9cu83izav9cu83iwav9cu83ibaialfc9WfhqaicefgwarfhldnaeTmbcmcsaDceSEhkcbhxcbhmcbhrcbhicbhoindnalaq9nmbc9:hoxikdndnawRbbgDc;Ve0mbavc;abfaoaDcu7gPcl4fcsGcitfgsydlhzasydbhHdndnaDcsGgsak9pmbavaiaPfcsGcdtfydbaxasEhDaxasTgOfhxxekdndnascsSmbcehOasc987asamffcefhDxekalcefhDal8SbbgscFeGhPdndnascu9mmbaDhlxekalcvfhlaPcFbGhPcrhsdninaD8SbbgOcFbGastaPVhPaOcu9kmeaDcefhDascrfgsc8J9hmbxdkkaDcefhlkcehOaPce4cbaPceG9R7amfhDkaDhmkavc;abfaocitfgsaDBdbasazBdlavaicdtfaDBdbavc;abfaocefcsGcitfgsaHBdbasaDBdlaocdfhoaOaifhidnadcd9hmbabarcetfgsaH87ebasclfaD87ebascdfaz87ebxdkabarcdtfgsaHBdbascwfaDBdbasclfazBdbxekdnaDcpe0mbavaiaqaDcsGfRbbgscl4gP9RcsGcdtfydbaxcefgOaPEhDavaias9RcsGcdtfydbaOaPTgzfgOascsGgPEhsaPThPdndnadcd9hmbabarcetfgHax87ebaHclfas87ebaHcdfaD87ebxekabarcdtfgHaxBdbaHcwfasBdbaHclfaDBdbkavaicdtfaxBdbavc;abfaocitfgHaDBdbaHaxBdlavaicefgicsGcdtfaDBdbavc;abfaocefcsGcitfgHasBdbaHaDBdlavaiazfgicsGcdtfasBdbavc;abfaocdfcsGcitfgDaxBdbaDasBdlaocifhoaiaPfhiaOaPfhxxekaxcbalRbbgsEgHaDc;:eSgDfhOascsGhAdndnascl4gCmbaOcefhzxekaOhzavaiaC9RcsGcdtfydbhOkdndnaAmbazcefhxxekazhxavaias9RcsGcdtfydbhzkdndnaDTmbalcefhDxekalcdfhDal8SbegPcFeGhsdnaPcu9kmbalcofhHascFbGhscrhldninaD8SbbgPcFbGaltasVhsaPcu9kmeaDcefhDalcrfglc8J9hmbkaHhDxekaDcefhDkasce4cbasceG9R7amfgmhHkdndnaCcsSmbaDhsxekaDcefhsaD8SbbglcFeGhPdnalcu9kmbaDcvfhOaPcFbGhPcrhldninas8SbbgDcFbGaltaPVhPaDcu9kmeascefhsalcrfglc8J9hmbkaOhsxekascefhskaPce4cbaPceG9R7amfgmhOkdndnaAcsSmbashlxekascefhlas8SbbgDcFeGhPdnaDcu9kmbascvfhzaPcFbGhPcrhDdninal8SbbgscFbGaDtaPVhPascu9kmealcefhlaDcrfgDc8J9hmbkazhlxekalcefhlkaPce4cbaPceG9R7amfgmhzkdndnadcd9hmbabarcetfgDaH87ebaDclfaz87ebaDcdfaO87ebxekabarcdtfgDaHBdbaDcwfazBdbaDclfaOBdbkavc;abfaocitfgDaOBdbaDaHBdlavaicdtfaHBdbavc;abfaocefcsGcitfgDazBdbaDaOBdlavaicefgicsGcdtfaOBdbavc;abfaocdfcsGcitfgDaHBdbaDazBdlavaiaCTaCcsSVfgicsGcdtfazBdbaiaATaAcsSVfhiaocifhokawcefhwaocsGhoaicsGhiarcifgrae6mbkkcbc99alaqSEhokavc;aef8Kjjjjbaok:clevu8Jjjjjbcz9Rhvdnalaecvf9pmbc9:skdnaiRbbc;:eGc;qeSmbcuskav9cb83iwaicefhoaialfc98fhrdnaeTmbdnadcdSmbcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcdtfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgiBdbalaiBdbawcefgwae9hmbxdkkcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcetfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgi87ebalaiBdbawcefgwae9hmbkkcbc99aoarSEk:Lvoeue99dud99eud99dndnadcl9hmbaeTmeindndnabcdfgd8Sbb:Yab8Sbbgi:Ygl:l:tabcefgv8Sbbgo:Ygr:l:tgwJbb;:9cawawNJbbbbawawJbbbb9GgDEgq:mgkaqaicb9iEalMgwawNakaqaocb9iEarMgqaqNMM:r:vglNJbbbZJbbb:;aDEMgr:lJbbb9p9DTmbar:Ohixekcjjjj94hikadai86bbdndnaqalNJbbbZJbbb:;aqJbbbb9GEMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkavad86bbdndnawalNJbbbZJbbb:;awJbbbb9GEMgw:lJbbb9p9DTmbaw:Ohdxekcjjjj94hdkabad86bbabclfhbaecufgembxdkkaeTmbindndnabclfgd8Ueb:Yab8Uebgi:Ygl:l:tabcdfgv8Uebgo:Ygr:l:tgwJb;:FSawawNJbbbbawawJbbbb9GgDEgq:mgkaqaicb9iEalMgwawNakaqaocb9iEarMgqaqNMM:r:vglNJbbbZJbbb:;aDEMgr:lJbbb9p9DTmbar:Ohixekcjjjj94hikadai87ebdndnaqalNJbbbZJbbb:;aqJbbbb9GEMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkavad87ebdndnawalNJbbbZJbbb:;awJbbbb9GEMgw:lJbbb9p9DTmbaw:Ohdxekcjjjj94hdkabad87ebabcwfhbaecufgembkkk:4ioiue99dud99dud99dnaeTmbcbhiabhlindndnal8Uebgv:YgoJ:ji:1Salcof8UebgrciVgw:Y:vgDNJbbbZJbbb:;avcu9kEMgq:lJbbb9p9DTmbaq:Ohkxekcjjjj94hkkalclf8Uebhvalcdf8UebhxalarcefciGcetfak87ebdndnax:YgqaDNJbbbZJbbb:;axcu9kEMgm:lJbbb9p9DTmbam:Ohxxekcjjjj94hxkabaiarciGgkfcd7cetfax87ebdndnav:YgmaDNJbbbZJbbb:;avcu9kEMgP:lJbbb9p9DTmbaP:Ohvxekcjjjj94hvkalarcufciGcetfav87ebdndnawaw2:ZgPaPMaoaoN:taqaqN:tamamN:tgoJbbbbaoJbbbb9GE:raDNJbbbZMgD:lJbbb9p9DTmbaD:Ohrxekcjjjj94hrkalakcetfar87ebalcwfhlaiclfhiaecufgembkkk9mbdnadcd4ae2gdTmbinababydbgecwtcw91:Yaece91cjjj98Gcjjj;8if::NUdbabclfhbadcufgdmbkkk:Tvirud99eudndnadcl9hmbaeTmeindndnabRbbgiabcefgl8Sbbgvabcdfgo8Sbbgrf9R:YJbbuJabcifgwRbbgdce4adVgDcd4aDVgDcl4aDVgD:Z:vgqNJbbbZMgk:lJbbb9p9DTmbak:Ohxxekcjjjj94hxkaoax86bbdndnaraif:YaqNJbbbZMgk:lJbbb9p9DTmbak:Ohoxekcjjjj94hokalao86bbdndnavaifar9R:YaqNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikabai86bbdndnaDadcetGadceGV:ZaqNJbbbZMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkawad86bbabclfhbaecufgembxdkkaeTmbindndnab8Vebgiabcdfgl8Uebgvabclfgo8Uebgrf9R:YJbFu9habcofgw8Vebgdce4adVgDcd4aDVgDcl4aDVgDcw4aDVgD:Z:vgqNJbbbZMgk:lJbbb9p9DTmbak:Ohxxekcjjjj94hxkaoax87ebdndnaraif:YaqNJbbbZMgk:lJbbb9p9DTmbak:Ohoxekcjjjj94hokalao87ebdndnavaifar9R:YaqNJbbbZMgk:lJbbb9p9DTmbak:Ohixekcjjjj94hikabai87ebdndnaDadcetGadceGV:ZaqNJbbbZMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkawad87ebabcwfhbaecufgembkkk9teiucbcbyd:K:G:cjbgeabcifc98GfgbBd:K:G:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik;LeeeudndnaeabVciGTmbabhixekdndnadcz9pmbabhixekabhiinaiaeydbBdbaiclfaeclfydbBdbaicwfaecwfydbBdbaicxfaecxfydbBdbaeczfheaiczfhiadc9Wfgdcs0mbkkadcl6mbinaiaeydbBdbaeclfheaiclfhiadc98fgdci0mbkkdnadTmbinaiaeRbb86bbaicefhiaecefheadcufgdmbkkabk;aeedudndnabciGTmbabhixekaecFeGc:b:c:ew2hldndnadcz9pmbabhixekabhiinaialBdbaicxfalBdbaicwfalBdbaiclfalBdbaiczfhiadc9Wfgdcs0mbkkadcl6mbinaialBdbaiclfhiadc98fgdci0mbkkdnadTmbinaiae86bbaicefhiadcufgdmbkkabkk83dbcj:Gdk8Kbbbbdbbblbbbwbbbbbbbebbbdbbblbbbwbbbbc:K:Gdkl8W:qbb",e="b9H79TebbbeKl9Gbb9Gvuuuuueu9Giuuub9Geueuixkbbebeeddddilve9Weeeviebeoweuecj:Gdkr;Neqo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bb8A9TW79O9V9Wt9F9KW9J9V9KW9wWVtW949c919M9MWVbdY9TW79O9V9Wt9F9KW9J9V9KW69U9KW949c919M9MWVblE9TW79O9V9Wt9F9KW9J9V9KW69U9KW949tWG91W9U9JWbvL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9p9JtboK9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9r919HtbrL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWVT949WbwY9TW79O9V9Wt9F9KW9J9V9KWS9P2tWVJ9V29VVbDl79IV9Rbqq:W9Dklbzik94evu8Jjjjjbcz9Rhbcbheincbhdcbhiinabcwfadfaicjuaead4ceGglE86bbaialfhiadcefgdcw9hmbkaeai86b:q:W:cjbaecitab8Piw83i:q:G:cjbaecefgecjd9hmbkk:JBl8Aud97dur978Jjjjjbcj;kb9Rgv8Kjjjjbc9:hodnalTmbcuhoaiRbbgrc;WeGc:Ge9hmbarcsGgwce0mbc9:hoalcufadcd4cbawEgDadfgrcKcaawEgqaraq0Egk6mbaialfgxar9RhodnadTgmmbavaoad;8qbbkaicefhPcj;abad9Uc;WFbGcjdadca0EhsdndndnadTmbaoadfhzcbhHinaeaH9nmdaxaP9RaD6miabaHad2fhOaPaDfhAasaeaH9RaHasfae6EgCcsfgocl4cifcd4hXavcj;cbfaoc9WGgQcetfhLavcj;cbfaQci2fhKavcj;cbfaQfhYcbh8Aaoc;ab6hEincbh3dnawTmbaPa8Acd4fRbbh3kcbh5avcj;cbfh8Eindndndndna3a5cet4ciGgoc9:fPdebdkaxaA9RaQ6mwdnaQTmbavcj;cbfa5aQ2faAaQ;8qbbkaAaCfhAxdkaQTmeavcj;cbfa5aQ2fcbaQ;8kbxekaxaA9RaX6moaoclVcbawEhraAaXfhocbhidnaEmbaxao9Rc;Gb6mbcbhlina8EalfhidndndndndndnaAalco4fRbbgqciGarfPDbedibledibkaipxbbbbbbbbbbbbbbbbpklbxlkaiaopbblaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLg8Fcdp:mea8FpmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9ogapxiiiiiiiiiiiiiiiip8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Nghcitpbi:q:G:cjbahRb:q:W:cjbghpsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spklbahaoclffagRb:q:W:cjbfhoxikaiaopbbwaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLpxssssssssssssssssp9ogapxssssssssssssssssp8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Nghcitpbi:q:G:cjbahRb:q:W:cjbghpsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spklbahaocwffagRb:q:W:cjbfhoxdkaiaopbbbpklbaoczfhoxekaiaopbbdaoRbbghcitpbi:q:G:cjbahRb:q:W:cjbghpsaoRbeggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpklbahaocdffagRb:q:W:cjbfhokdndndndndndnaqcd4ciGarfPDbedibledibkaiczfpxbbbbbbbbbbbbbbbbpklbxlkaiczfaopbblaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLg8Fcdp:mea8FpmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9ogapxiiiiiiiiiiiiiiiip8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Nghcitpbi:q:G:cjbahRb:q:W:cjbghpsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spklbahaoclffagRb:q:W:cjbfhoxikaiczfaopbbwaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLpxssssssssssssssssp9ogapxssssssssssssssssp8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Nghcitpbi:q:G:cjbahRb:q:W:cjbghpsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spklbahaocwffagRb:q:W:cjbfhoxdkaiczfaopbbbpklbaoczfhoxekaiczfaopbbdaoRbbghcitpbi:q:G:cjbahRb:q:W:cjbghpsaoRbeggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpklbahaocdffagRb:q:W:cjbfhokdndndndndndnaqcl4ciGarfPDbedibledibkaicafpxbbbbbbbbbbbbbbbbpklbxlkaicafaopbblaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLg8Fcdp:mea8FpmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9ogapxiiiiiiiiiiiiiiiip8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Nghcitpbi:q:G:cjbahRb:q:W:cjbghpsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spklbahaoclffagRb:q:W:cjbfhoxikaicafaopbbwaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLpxssssssssssssssssp9ogapxssssssssssssssssp8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Nghcitpbi:q:G:cjbahRb:q:W:cjbghpsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spklbahaocwffagRb:q:W:cjbfhoxdkaicafaopbbbpklbaoczfhoxekaicafaopbbdaoRbbghcitpbi:q:G:cjbahRb:q:W:cjbghpsaoRbeggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpklbahaocdffagRb:q:W:cjbfhokdndndndndndnaqco4arfPDbedibledibkaic8Wfpxbbbbbbbbbbbbbbbbpklbxlkaic8Wfaopbblaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLg8Fcdp:mea8FpmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9ogapxiiiiiiiiiiiiiiiip8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Ngicitpbi:q:G:cjbaiRb:q:W:cjbgipsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Ngqcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spklbaiaoclffaqRb:q:W:cjbfhoxikaic8Wfaopbbwaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLpxssssssssssssssssp9ogapxssssssssssssssssp8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Ngicitpbi:q:G:cjbaiRb:q:W:cjbgipsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Ngqcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spklbaiaocwffaqRb:q:W:cjbfhoxdkaic8Wfaopbbbpklbaoczfhoxekaic8WfaopbbdaoRbbgicitpbi:q:G:cjbaiRb:q:W:cjbgipsaoRbegqcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpklbaiaocdffaqRb:q:W:cjbfhokalc;abfhialcjefaQ0meaihlaxao9Rc;Fb0mbkkdnaiaQ9pmbaici4hlinaxao9RcK6mwa8EaifhqdndndndndndnaAaico4fRbbalcoG4ciGarfPDbedibledibkaqpxbbbbbbbbbbbbbbbbpkbbxlkaqaopbblaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLg8Fcdp:mea8FpmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9ogapxiiiiiiiiiiiiiiiip8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Nghcitpbi:q:G:cjbahRb:q:W:cjbghpsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spkbbahaoclffagRb:q:W:cjbfhoxikaqaopbbwaopbbbg8Fclp:mea8FpmbzeHdOiAlCvXoQrLpxssssssssssssssssp9ogapxssssssssssssssssp8Jg8Fp5b9cjF;8;4;W;G;ab9:9cU1:Nghcitpbi:q:G:cjbahRb:q:W:cjbghpsa8Fp5e9cjF;8;4;W;G;ab9:9cU1:Nggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPaaa8Fp9spkbbahaocwffagRb:q:W:cjbfhoxdkaqaopbbbpkbbaoczfhoxekaqaopbbdaoRbbghcitpbi:q:G:cjbahRb:q:W:cjbghpsaoRbeggcitpbi:q:G:cjbp9UpmbedilvorzHOACXQLpPpkbbahaocdffagRb:q:W:cjbfhokalcdfhlaiczfgiaQ6mbkkaohAaoTmoka8EaQfh8Ea5cefg5cl9hmbkdndndndnawTmbaza8Acd4fRbbglciGPlbedwbkaQTmdavcjdfa8Afhlava8Afpbdbh8Jcbhoinalavcj;cbfaofpblbg8KaYaofpblbg8LpmbzeHdOiAlCvXoQrLg8MaLaofpblbg8NaKaofpblbgypmbzeHdOiAlCvXoQrLg8PpmbezHdiOAlvCXorQLg8Fcep9Ta8Fpxeeeeeeeeeeeeeeeegap9op9Hp9rg8Fa8Jp9Ug8Jp9Abbbaladfgla8Ja8Fa8Fpmlvorlvorlvorlvorp9Ug8Jp9Abbbaladfgla8Ja8Fa8FpmwDqkwDqkwDqkwDqkp9Ug8Jp9Abbbaladfgla8Ja8Fa8FpmxmPsxmPsxmPsxmPsp9Ug8Jp9Abbbaladfgla8Ja8Ma8PpmwDKYqk8AExm35Ps8E8Fg8Fcep9Ta8Faap9op9Hp9rg8Fp9Ug8Jp9Abbbaladfgla8Ja8Fa8Fpmlvorlvorlvorlvorp9Ug8Jp9Abbbaladfgla8Ja8Fa8FpmwDqkwDqkwDqkwDqkp9Ug8Jp9Abbbaladfgla8Ja8Fa8FpmxmPsxmPsxmPsxmPsp9Ug8Jp9Abbbaladfgla8Ja8Ka8LpmwKDYq8AkEx3m5P8Es8Fg8Ka8NaypmwKDYq8AkEx3m5P8Es8Fg8LpmbezHdiOAlvCXorQLg8Fcep9Ta8Faap9op9Hp9rg8Fp9Ug8Jp9Abbbaladfgla8Ja8Fa8Fpmlvorlvorlvorlvorp9Ug8Jp9Abbbaladfgla8Ja8Fa8FpmwDqkwDqkwDqkwDqkp9Ug8Jp9Abbbaladfgla8Ja8Fa8FpmxmPsxmPsxmPsxmPsp9Ug8Jp9Abbbaladfgla8Ja8Ka8LpmwDKYqk8AExm35Ps8E8Fg8Fcep9Ta8Faap9op9Hp9rg8Fp9Ugap9Abbbaladfglaaa8Fa8Fpmlvorlvorlvorlvorp9Ugap9Abbbaladfglaaa8Fa8FpmwDqkwDqkwDqkwDqkp9Ugap9Abbbaladfglaaa8Fa8FpmxmPsxmPsxmPsxmPsp9Ug8Jp9AbbbaladfhlaoczfgoaQ6mbxikkaQTmeavcjdfa8Afhlava8Afpbdbh8Jcbhoinalavcj;cbfaofpblbg8KaYaofpblbg8LpmbzeHdOiAlCvXoQrLg8MaLaofpblbg8NaKaofpblbgypmbzeHdOiAlCvXoQrLg8PpmbezHdiOAlvCXorQLg8Fcep:nea8Fpxebebebebebebebebgap9op:bep9rg8Fa8Jp:oeg8Jp9Abbbaladfgla8Ja8Fa8Fpmlvorlvorlvorlvorp:oeg8Jp9Abbbaladfgla8Ja8Fa8FpmwDqkwDqkwDqkwDqkp:oeg8Jp9Abbbaladfgla8Ja8Fa8FpmxmPsxmPsxmPsxmPsp:oeg8Jp9Abbbaladfgla8Ja8Ma8PpmwDKYqk8AExm35Ps8E8Fg8Fcep:nea8Faap9op:bep9rg8Fp:oeg8Jp9Abbbaladfgla8Ja8Fa8Fpmlvorlvorlvorlvorp:oeg8Jp9Abbbaladfgla8Ja8Fa8FpmwDqkwDqkwDqkwDqkp:oeg8Jp9Abbbaladfgla8Ja8Fa8FpmxmPsxmPsxmPsxmPsp:oeg8Jp9Abbbaladfgla8Ja8Ka8LpmwKDYq8AkEx3m5P8Es8Fg8Ka8NaypmwKDYq8AkEx3m5P8Es8Fg8LpmbezHdiOAlvCXorQLg8Fcep:nea8Faap9op:bep9rg8Fp:oeg8Jp9Abbbaladfgla8Ja8Fa8Fpmlvorlvorlvorlvorp:oeg8Jp9Abbbaladfgla8Ja8Fa8FpmwDqkwDqkwDqkwDqkp:oeg8Jp9Abbbaladfgla8Ja8Fa8FpmxmPsxmPsxmPsxmPsp:oeg8Jp9Abbbaladfgla8Ja8Ka8LpmwDKYqk8AExm35Ps8E8Fg8Fcep:nea8Faap9op:bep9rg8Fp:oegap9Abbbaladfglaaa8Fa8Fpmlvorlvorlvorlvorp:oegap9Abbbaladfglaaa8Fa8FpmwDqkwDqkwDqkwDqkp:oegap9Abbbaladfglaaa8Fa8FpmxmPsxmPsxmPsxmPsp:oeg8Jp9AbbbaladfhlaoczfgoaQ6mbxdkkaQTmbcbhocbalcl4gl9Rc8FGhiavcjdfa8Afhrava8Afpbdbhainaravcj;cbfaofpblbg8JaYaofpblbg8KpmbzeHdOiAlCvXoQrLg8LaLaofpblbg8MaKaofpblbg8NpmbzeHdOiAlCvXoQrLgypmbezHdiOAlvCXorQLg8Faip:Rea8Falp:Tep9qg8Faap9rgap9Abbbaradfgraaa8Fa8Fpmlvorlvorlvorlvorp9rgap9Abbbaradfgraaa8Fa8FpmwDqkwDqkwDqkwDqkp9rgap9Abbbaradfgraaa8Fa8FpmxmPsxmPsxmPsxmPsp9rgap9Abbbaradfgraaa8LaypmwDKYqk8AExm35Ps8E8Fg8Faip:Rea8Falp:Tep9qg8Fp9rgap9Abbbaradfgraaa8Fa8Fpmlvorlvorlvorlvorp9rgap9Abbbaradfgraaa8Fa8FpmwDqkwDqkwDqkwDqkp9rgap9Abbbaradfgraaa8Fa8FpmxmPsxmPsxmPsxmPsp9rgap9Abbbaradfgraaa8Ja8KpmwKDYq8AkEx3m5P8Es8Fg8Ja8Ma8NpmwKDYq8AkEx3m5P8Es8Fg8KpmbezHdiOAlvCXorQLg8Faip:Rea8Falp:Tep9qg8Fp9rgap9Abbbaradfgraaa8Fa8Fpmlvorlvorlvorlvorp9rgap9Abbbaradfgraaa8Fa8FpmwDqkwDqkwDqkwDqkp9rgap9Abbbaradfgraaa8Fa8FpmxmPsxmPsxmPsxmPsp9rgap9Abbbaradfgraaa8Ja8KpmwDKYqk8AExm35Ps8E8Fg8Faip:Rea8Falp:Tep9qg8Fp9rgap9Abbbaradfgraaa8Fa8Fpmlvorlvorlvorlvorp9rgap9Abbbaradfgraaa8Fa8FpmwDqkwDqkwDqkwDqkp9rgap9Abbbaradfgraaa8Fa8FpmxmPsxmPsxmPsxmPsp9rgap9AbbbaradfhraoczfgoaQ6mbkka8Aclfg8Aad6mbkdnaCad2goTmbaOavcjdfao;8qbbkdnammbavavcjdfaCcufad2fad;8qbbkaCaHfhHc9:hoaAhPaAmbxlkkaeTmbaDalfhrcbhocuhlinaralaD9RglfaD6mdasaeao9Raoasfae6Eaofgoae6mbkaial9RhPkcbc99axaP9RakSEhoxekc9:hokavcj;kbf8Kjjjjbaokwbz:bjjjbkNsezu8Jjjjjbc;ae9Rgv8Kjjjjbc9:hodnalaeci9UgrcHf6mbcuhoaiRbbgwc;WeGc;Ge9hmbawcsGgDce0mbavc;abfcFecje;8kbav9cu83iUav9cu83i8Wav9cu83iyav9cu83iaav9cu83iKav9cu83izav9cu83iwav9cu83ibaialfc9WfhqaicefgwarfhldnaeTmbcmcsaDceSEhkcbhxcbhmcbhrcbhicbhoindnalaq9nmbc9:hoxikdndnawRbbgDc;Ve0mbavc;abfaoaDcu7gPcl4fcsGcitfgsydlhzasydbhHdndnaDcsGgsak9pmbavaiaPfcsGcdtfydbaxasEhDaxasTgOfhxxekdndnascsSmbcehOasc987asamffcefhDxekalcefhDal8SbbgscFeGhPdndnascu9mmbaDhlxekalcvfhlaPcFbGhPcrhsdninaD8SbbgOcFbGastaPVhPaOcu9kmeaDcefhDascrfgsc8J9hmbxdkkaDcefhlkcehOaPce4cbaPceG9R7amfhDkaDhmkavc;abfaocitfgsaDBdbasazBdlavaicdtfaDBdbavc;abfaocefcsGcitfgsaHBdbasaDBdlaocdfhoaOaifhidnadcd9hmbabarcetfgsaH87ebasclfaD87ebascdfaz87ebxdkabarcdtfgsaHBdbascwfaDBdbasclfazBdbxekdnaDcpe0mbavaiaqaDcsGfRbbgscl4gP9RcsGcdtfydbaxcefgOaPEhDavaias9RcsGcdtfydbaOaPTgzfgOascsGgPEhsaPThPdndnadcd9hmbabarcetfgHax87ebaHclfas87ebaHcdfaD87ebxekabarcdtfgHaxBdbaHcwfasBdbaHclfaDBdbkavaicdtfaxBdbavc;abfaocitfgHaDBdbaHaxBdlavaicefgicsGcdtfaDBdbavc;abfaocefcsGcitfgHasBdbaHaDBdlavaiazfgicsGcdtfasBdbavc;abfaocdfcsGcitfgDaxBdbaDasBdlaocifhoaiaPfhiaOaPfhxxekaxcbalRbbgsEgHaDc;:eSgDfhOascsGhAdndnascl4gCmbaOcefhzxekaOhzavaiaC9RcsGcdtfydbhOkdndnaAmbazcefhxxekazhxavaias9RcsGcdtfydbhzkdndnaDTmbalcefhDxekalcdfhDal8SbegPcFeGhsdnaPcu9kmbalcofhHascFbGhscrhldninaD8SbbgPcFbGaltasVhsaPcu9kmeaDcefhDalcrfglc8J9hmbkaHhDxekaDcefhDkasce4cbasceG9R7amfgmhHkdndnaCcsSmbaDhsxekaDcefhsaD8SbbglcFeGhPdnalcu9kmbaDcvfhOaPcFbGhPcrhldninas8SbbgDcFbGaltaPVhPaDcu9kmeascefhsalcrfglc8J9hmbkaOhsxekascefhskaPce4cbaPceG9R7amfgmhOkdndnaAcsSmbashlxekascefhlas8SbbgDcFeGhPdnaDcu9kmbascvfhzaPcFbGhPcrhDdninal8SbbgscFbGaDtaPVhPascu9kmealcefhlaDcrfgDc8J9hmbkazhlxekalcefhlkaPce4cbaPceG9R7amfgmhzkdndnadcd9hmbabarcetfgDaH87ebaDclfaz87ebaDcdfaO87ebxekabarcdtfgDaHBdbaDcwfazBdbaDclfaOBdbkavc;abfaocitfgDaOBdbaDaHBdlavaicdtfaHBdbavc;abfaocefcsGcitfgDazBdbaDaOBdlavaicefgicsGcdtfaOBdbavc;abfaocdfcsGcitfgDaHBdbaDazBdlavaiaCTaCcsSVfgicsGcdtfazBdbaiaATaAcsSVfhiaocifhokawcefhwaocsGhoaicsGhiarcifgrae6mbkkcbc99alaqSEhokavc;aef8Kjjjjbaok:clevu8Jjjjjbcz9Rhvdnalaecvf9pmbc9:skdnaiRbbc;:eGc;qeSmbcuskav9cb83iwaicefhoaialfc98fhrdnaeTmbdnadcdSmbcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcdtfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgiBdbalaiBdbawcefgwae9hmbxdkkcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcetfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgi87ebalaiBdbawcefgwae9hmbkkcbc99aoarSEk;Toio97eue97aec98Ghedndnadcl9hmbaeTmecbhdinababpbbbgicKp:RecKp:Sep;6eglaicwp:RecKp:Sep;6ealp;Geaiczp:RecKp:Sep;6egvp;Gep;Kep;Legopxbbbbbbbbbbbbbbbbp:2egralpxbbbjbbbjbbbjbbbjgwp9op9rp;Keglpxbb;:9cbb;:9cbb;:9cbb;:9calalp;Meaoaop;Meavaravawp9op9rp;Keglalp;Mep;Kep;Kep;Jep;Negvp;Mepxbbn0bbn0bbn0bbn0grp;KepxFbbbFbbbFbbbFbbbp9oaipxbbbFbbbFbbbFbbbFp9op9qalavp;Mearp;Kecwp:RepxbFbbbFbbbFbbbFbbp9op9qaoavp;Mearp;Keczp:RepxbbFbbbFbbbFbbbFbp9op9qpkbbabczfhbadclfgdae6mbxdkkaeTmbcbhdinabczfgDaDpbbbgipxbbbbbbFFbbbbbbFFgwp9oabpbbbgoaipmbediwDqkzHOAKY8AEgvczp:Reczp:Sep;6eglaoaipmlvorxmPsCXQL358E8FpxFubbFubbFubbFubbp9op;6eavczp:Sep;6egvp;Gealp;Gep;Kep;Legipxbbbbbbbbbbbbbbbbp:2egralpxbbbjbbbjbbbjbbbjgqp9op9rp;Keglpxb;:FSb;:FSb;:FSb;:FSalalp;Meaiaip;Meavaravaqp9op9rp;Keglalp;Mep;Kep;Kep;Jep;Negvp;Mepxbbn0bbn0bbn0bbn0grp;KepxFFbbFFbbFFbbFFbbp9oaiavp;Mearp;Keczp:Rep9qgialavp;Mearp;KepxFFbbFFbbFFbbFFbbp9oglpmwDKYqk8AExm35Ps8E8Fp9qpkbbabaoawp9oaialpmbezHdiOAlvCXorQLp9qpkbbabcafhbadclfgdae6mbkkk;2ileue97euo97dnaec98GgiTmbcbheinabcKfpx:ji:1S:ji:1S:ji:1S:ji:1SabpbbbglabczfgvpbbbgopmlvorxmPsCXQL358E8Fgrczp:Segwpxibbbibbbibbbibbbp9qp;6egDp;NegqaDaDp;MegDaDp;KealaopmbediwDqkzHOAKY8AEgDczp:Reczp:Sep;6eglalp;MeaDczp:Sep;6egoaop;Mearczp:Reczp:Sep;6egrarp;Mep;Kep;Kep;Lepxbbbbbbbbbbbbbbbbp:4ep;Jep;Mepxbbn0bbn0bbn0bbn0gDp;KepxFFbbFFbbFFbbFFbbgkp9oaqaop;MeaDp;Keczp:Rep9qgoaqalp;MeaDp;Keakp9oaqarp;MeaDp;Keczp:Rep9qgDpmwDKYqk8AExm35Ps8E8Fglp5eawclp:RegqpEi:T:j83ibavalp5baqpEd:T:j83ibabcwfaoaDpmbezHdiOAlvCXorQLgDp5eaqpEe:T:j83ibabaDp5baqpEb:T:j83ibabcafhbaeclfgeai6mbkkkuee97dnadcd4ae2c98GgeTmbcbhdinababpbbbgicwp:Recwp:Sep;6eaicep:SepxbbjFbbjFbbjFbbjFp9opxbbjZbbjZbbjZbbjZp:Uep;Mepkbbabczfhbadclfgdae6mbkkk:Sodw97euaec98Ghedndnadcl9hmbaeTmecbhdinabpxbbuJbbuJbbuJbbuJabpbbbgicKp:TeglaicYp:Tep9qgvcdp:Teavp9qgvclp:Teavp9qgop;6ep;Negvaicwp:RecKp:SegraipxFbbbFbbbFbbbFbbbgwp9ogDp:Uep;6ep;Mepxbbn0bbn0bbn0bbn0gqp;Kecwp:RepxbFbbbFbbbFbbbFbbp9oavaDarp:Xeaiczp:RecKp:Segip:Uep;6ep;Meaqp;Keawp9op9qavaDaraip:Uep:Xep;6ep;Meaqp;Keczp:RepxbbFbbbFbbbFbbbFbp9op9qavaoalcep:Rep9oalpxebbbebbbebbbebbbp9op9qp;6ep;Meaqp;KecKp:Rep9qpkbbabczfhbadclfgdae6mbxdkkaeTmbcbhdinabczfgkpxbFu9hbFu9hbFu9hbFu9habpbbbglakpbbbgrpmlvorxmPsCXQL358E8Fgvczp:TegqavcHp:Tep9qgicdp:Teaip9qgiclp:Teaip9qgicwp:Teaip9qgop;6ep;NegialarpmbediwDqkzHOAKY8AEgDpxFFbbFFbbFFbbFFbbglp9ograDczp:Segwp:Ueavczp:Reczp:SegDp:Xep;6ep;Mepxbbn0bbn0bbn0bbn0gvp;Kealp9oaiarawaDp:Uep:Xep;6ep;Meavp;Keczp:Rep9qgwaiaoaqcep:Rep9oaqpxebbbebbbebbbebbbp9op9qp;6ep;Meavp;Keczp:ReaiaDarp:Uep;6ep;Meavp;Kealp9op9qgipmwDKYqk8AExm35Ps8E8FpkbbabawaipmbezHdiOAlvCXorQLpkbbabcafhbadclfgdae6mbkkk9teiucbcbydj:G:cjbgeabcifc98GfgbBdj:G:cjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaikkxebcj:Gdklz:zbb",t=new Uint8Array([0,97,115,109,1,0,0,0,1,4,1,96,0,0,3,3,2,0,0,5,3,1,0,1,12,1,0,10,22,2,12,0,65,0,65,0,65,0,252,10,0,0,11,7,0,65,0,253,15,26,11]),n=new Uint8Array([32,0,65,2,1,106,34,33,3,128,11,4,13,64,6,253,10,7,15,116,127,5,8,12,40,16,19,54,20,9,27,255,113,17,42,67,24,23,146,148,18,14,22,45,70,69,56,114,101,21,25,63,75,136,108,28,118,29,73,115]);if(typeof WebAssembly!="object")return{supported:!1};var i=WebAssembly.validate(t)?o(e):o(s),r,a=WebAssembly.instantiate(i,{}).then(function(m){r=m.instance,r.exports.__wasm_call_ctors()});function o(m){for(var _=new Uint8Array(m.length),w=0;w<m.length;++w){var M=m.charCodeAt(w);_[w]=M>96?M-97:M>64?M-39:M+4}for(var C=0,w=0;w<m.length;++w)_[C++]=_[w]<60?n[_[w]]:(_[w]-60)*64+_[++w];return _.buffer.slice(0,C)}function c(m,_,w,M,C,S,x){var y=m.exports.sbrk,E=M+3&-4,b=y(E*C),A=y(S.length),D=new Uint8Array(m.exports.memory.buffer);D.set(S,A);var B=_(b,M,C,A,S.length);if(B==0&&x&&x(b,E,C),w.set(D.subarray(b,b+M*C)),y(b-y(0)),B!=0)throw new Error("Malformed buffer data: "+B)}var l={NONE:"",OCTAHEDRAL:"meshopt_decodeFilterOct",QUATERNION:"meshopt_decodeFilterQuat",EXPONENTIAL:"meshopt_decodeFilterExp",COLOR:"meshopt_decodeFilterColor"},u={ATTRIBUTES:"meshopt_decodeVertexBuffer",TRIANGLES:"meshopt_decodeIndexBuffer",INDICES:"meshopt_decodeIndexSequence"},h=[],d=0;function f(m){var _={object:new Worker(m),pending:0,requests:{}};return _.object.onmessage=function(w){var M=w.data;_.pending-=M.count,_.requests[M.id][M.action](M.value),delete _.requests[M.id]},_}function p(m){for(var _="self.ready = WebAssembly.instantiate(new Uint8Array(["+new Uint8Array(i)+"]), {}).then(function(result) { result.instance.exports.__wasm_call_ctors(); return result.instance; });self.onmessage = "+g.name+";"+c.toString()+g.toString(),w=new Blob([_],{type:"text/javascript"}),M=URL.createObjectURL(w),C=h.length;C<m;++C)h[C]=f(M);for(var C=m;C<h.length;++C)h[C].object.postMessage({});h.length=m,URL.revokeObjectURL(M)}function v(m,_,w,M,C){for(var S=h[0],x=1;x<h.length;++x)h[x].pending<S.pending&&(S=h[x]);return new Promise(function(y,E){var b=new Uint8Array(w),A=++d;S.pending+=m,S.requests[A]={resolve:y,reject:E},S.object.postMessage({id:A,count:m,size:_,source:b,mode:M,filter:C},[b.buffer])})}function g(m){var _=m.data;self.ready.then(function(w){if(!_.id)return self.close();try{var M=new Uint8Array(_.count*_.size);c(w,w.exports[_.mode],M,_.count,_.size,_.source,w.exports[_.filter]),self.postMessage({id:_.id,count:_.count,action:"resolve",value:M},[M.buffer])}catch(C){self.postMessage({id:_.id,count:_.count,action:"reject",value:C})}})}return{ready:a,supported:!0,useWorkers:function(m){p(m)},decodeVertexBuffer:function(m,_,w,M,C){c(r,r.exports.meshopt_decodeVertexBuffer,m,_,w,M,r.exports[l[C]])},decodeIndexBuffer:function(m,_,w,M){c(r,r.exports.meshopt_decodeIndexBuffer,m,_,w,M)},decodeIndexSequence:function(m,_,w,M){c(r,r.exports.meshopt_decodeIndexSequence,m,_,w,M)},decodeGltfBuffer:function(m,_,w,M,C,S){c(r,r.exports[u[C]],m,_,w,M,r.exports[l[S]])},decodeGltfBufferAsync:function(m,_,w,M,C){return h.length>0?v(m,_,w,u[M],l[C]):a.then(function(){var S=new Uint8Array(m*_);return c(r,r.exports[u[M]],S,m,_,w,r.exports[l[C]]),S})}}})();var Po={tex:0},wg=s=>{Po.tex=s},aM=s=>{let e=s.image;if(!e||!Po.tex||Math.max(e.width,e.height)<=Po.tex)return;let t=Po.tex/Math.max(e.width,e.height),n=document.createElement("canvas");n.width=Math.max(1,e.width*t|0),n.height=Math.max(1,e.height*t|0),n.getContext("2d",{willReadFrequently:!1}).drawImage(e,0,0,n.width,n.height),s.image=n,s.needsUpdate=!0},uu=async s=>{let e=await sf.parseAsync(tg(s),"");if(Po.tex){let t=new Set;e.scene.traverse(n=>{if(n.isMesh)for(let i of["map","normalMap","roughnessMap","metalnessMap","aoMap","emissiveMap"]){let r=n.material[i];r&&!t.has(r.source)&&(t.add(r.source),aM(r))}})}return e},sf=new au;sf.setMeshoptDecoder(yg);sf.register(s=>(s.textureLoader=new ti(s.options.manager),{name:"KIG_img"}));function rf(s){let e=new Ft;for(let t in s.attributes){let n=s.attributes[t],i=n.itemSize,r=new Float32Array(n.count*i);for(let a=0;a<n.count;a++)for(let o=0;o<i;o++)r[a*i+o]=n.getComponent(a,o);e.setAttribute(t,new At(r,i))}return s.index&&e.setIndex(s.index.clone()),e}var as=class{constructor(){this.p=[],this.n=[],this.u=[],this.t=[],this.i=[],this.k=0}q(e,t,n,i,r,a){let o=t[0]-e[0],c=t[1]-e[1],l=t[2]-e[2],u=i[0]-e[0],h=i[1]-e[1],d=i[2]-e[2],f=c*d-l*h,p=l*u-o*d,v=o*h-c*u,g=Math.hypot(f,p,v)||1;for(let[_,w]of[[e,0],[t,1],[n,2],[i,3]])this.p.push(..._),this.n.push(f/g,p/g,v/g),this.u.push(r[w*2],r[w*2+1]),this.t.push(...a);let m=this.k;this.i.push(m,m+1,m+2,m,m+2,m+3),this.k+=4}tri(e,t,n,i,r){this.q(e,t,n,n,[...i,i[4],i[5]],r)}geo(){let e=new Ft;return e.setAttribute("position",new gt(this.p,3)),e.setAttribute("normal",new gt(this.n,3)),e.setAttribute("uv",new gt(this.u,2)),e.setAttribute("aTint",new gt(this.t,3)),e.setIndex(this.i),e}},Eg=s=>()=>(s=s*16807%2147483647)/2147483647,Mg={white:[1.25,1.27,1.28],grey:[.92,.93,.94],dark:[.52,.5,.48],old:[.72,.66,.58],tile:[1,1,1],blue:[.42,.62,.95]};function Tg(s,e){let t=new mt,n=new as,i=new as,r=new as,a=new as,o=new as,c=new as,l=Eg(11),u=S=>S.map((y,E)=>{let b=S[(E+1)%S.length];return[y,b,Math.hypot(b[0]-y[0],b[1]-y[1])]});for(let S of s.buildings){let x=S.p;if(x.length<3)continue;let y=x.reduce((Re,ie)=>Re+ie[0],0)/x.length,E=x.reduce((Re,ie)=>Re+ie[1],0)/x.length,b=S.axis||[1,0],A=Math.hypot(...b)||1;if(b=[b[0]/A,b[1]/A],x.length===4){let Re=u(x)[0],ie=[(Re[1][0]-Re[0][0])/Re[2],(Re[1][1]-Re[0][1])/Re[2]];b=Math.abs(ie[0]*b[0]+ie[1]*b[1])>.707?ie:[-ie[1],ie[0]]}let D=[-b[1],b[0]],B=1e9,I=-1e9,z=1e9,V=-1e9;for(let Re of x){let ie=(Re[0]-y)*b[0]+(Re[1]-E)*b[1],he=(Re[0]-y)*D[0]+(Re[1]-E)*D[1];B=Math.min(B,ie),I=Math.max(I,ie),z=Math.min(z,he),V=Math.max(V,he)}let O=(Re,ie,he)=>[y+b[0]*Re+D[0]*ie,he,E+b[1]*Re+D[1]*ie],Y=S.t==="shed",K=.9+l()*.2,Z=S.h*(Y?1:.94+l()*.12),Q=Math.max(1,S.n||1),fe=(V-z)/Q,Te=Y?Math.min(fe/2*.24,Math.max(.8,S.r-S.h)):Math.min(fe/2*.6,2.4),ne=(Mg[S.c]||Mg.grey).map(Re=>Re*K),me=Y?[K,K*.99,K*.96]:[[1,.97,.9],[.95,.98,1],[1.02,.93,.8],[.86,.95,.9]][l()*4|0].map(Re=>Re*K),Ee=Y?i:r,ze=S.c==="tile"&&!Y?a:n,ye=Y?.5:.7,Ie=(Re,ie,he,ge)=>{let Ce=Math.hypot(he-Re,ge-ie);Ee.q(O(Re,ie,-.15),O(he,ge,-.15),O(he,ge,Z),O(Re,ie,Z),[0,0,Ce,0,Ce,Z,0,Z],me)},yt=b[0]*D[1]-b[1]*D[0];if(Ie(I,z,B,z),Ie(B,V,I,V),Ie(B,z,B,V),Ie(I,V,I,z),S.roof==="flat"){ze.q(O(B,V,Z+.02),O(I,V,Z+.02),O(I,z,Z+.02),O(B,z,Z+.02),[0,0,I-B,0,I-B,V-z,0,V-z],ne);continue}for(let Re=0;Re<Q;Re++){let ie=z+fe*Re,he=ie+fe,ge=(ie+he)/2,Ce=Z+Te,we=Te/(fe/2),Ze=Re===0?ye:0,Ue=Re===Q-1?ye:0,st=I-B+2*ye,P=Math.hypot(fe/2,Te),W=!Y&&S.roof==="hip"?Math.min(fe/2,(I-B)/2):0,L=B-ye,ue=I+ye;ze.q(O(ue,ie-Ze,Z-Ze*we),O(L,ie-Ze,Z-Ze*we),O(L+W,ge,Ce),O(ue-W,ge,Ce),[st,0,0,0,W,P,st-W,P],ne),ze.q(O(L,he+Ue,Z-Ue*we),O(ue,he+Ue,Z-Ue*we),O(ue-W,ge,Ce),O(L+W,ge,Ce),[0,0,st,0,st-W,P,W,P],ne),W?(ze.tri(O(L,ie-Ze,Z-Ze*we),O(L,he+Ue,Z-Ue*we),O(L+W,ge,Ce),[0,0,fe,0,fe/2,P],ne),ze.tri(O(ue,he+Ue,Z-Ue*we),O(ue,ie-Ze,Z-Ze*we),O(ue-W,ge,Ce),[0,0,fe,0,fe/2,P],ne)):(Ee.tri(O(B,ie,Z),O(B,he,Z),O(B,ge,Ce),[0,Z,fe,Z,fe/2,Ce],me),Ee.tri(O(I,he,Z),O(I,ie,Z),O(I,ge,Ce),[0,Z,fe,Z,fe/2,Ce],me))}let Ge=Y?4.5:2.2,it=Y?-.105:-.112;Math.hypot(y-20,E-40)<420&&c.q(O(B-Ge,V+Ge,it),O(I+Ge,V+Ge,it),O(I+Ge,z-Ge,it),O(B-Ge,z-Ge,it),[0,0,I-B,0,I-B,V-z,0,V-z],Y?[1.05,1.1,1.2]:[1,1,1])}let h={alley:-.1,service:-.088,kig:-.076,main:-.064},d=[];for(let S of s.roads){let x=S.l;if(x.length<2)continue;let y=S.w/2,E=h[S.t]??-.09,b=0,A=x.map((B,I)=>{let z=x[Math.max(0,I-1)],V=x[Math.min(x.length-1,I+1)],O=Math.hypot(V[0]-z[0],V[1]-z[1])||1;return[-(V[1]-z[1])/O,(V[0]-z[0])/O]}),D=S.t==="main"||S.t==="kig"?1:0;for(let B=0;B<x.length-1;B++){let I=x[B],z=x[B+1],V=Math.hypot(z[0]-I[0],z[1]-I[1]),O=A[B],Y=A[B+1];o.q([I[0]+O[0]*y,E,I[1]+O[1]*y],[z[0]+Y[0]*y,E,z[1]+Y[1]*y],[z[0]-Y[0]*y,E,z[1]-Y[1]*y],[I[0]-O[0]*y,E,I[1]-O[1]*y],[y,b,y,b+V,-y,b+V,-y,b],[y,D,0]),S.median&&d.push([I,z,O,Y,1.1,V]),b+=V}}let f=new as;for(let[S,x,y,E,b,A]of d){let D=(Q,fe)=>[[S[0]+y[0]*Q,fe,S[1]+y[1]*Q],[x[0]+E[0]*Q,fe,x[1]+E[1]*Q]],[B,I]=D(b,.06),[z,V]=D(-b,.06);f.q(B,I,V,z,[b,0,b,A,-b,A,-b,0],[1,1,1]);let[O,Y]=D(b,-.1),[K,Z]=D(-b,-.1);c.q(O,Y,I,B,[0,0,A,0,A,.2,0,.2],[1.3,1.4,1.5]),c.q(Z,K,z,V,[0,0,A,0,A,.2,0,.2],[1.3,1.4,1.5])}let p=(S,x,y=!0,E=0)=>{if(!S.k)return;let b=new bt(S.geo(),x);return b.receiveShadow=!0,b.castShadow=y,b.renderOrder=E,t.add(b),b};p(n,e.roofCtx),p(i,e.wallCtx),p(r,e.houseCtx),p(a,e.tileCtx),p(o,e.road,!1),p(c,e.soilCtx,!1);let v=e.grassT;p(f,v,!1);let g=new vi(14e3,14e3,24,24);g.rotateX(-Math.PI/2);let m=g.attributes.uv,_=g.attributes.position;for(let S=0;S<m.count;S++)m.setXY(S,_.getX(S),_.getZ(S));let w=new bt(g,e.grass);w.position.y=-.13,w.receiveShadow=!0,t.add(w),t.userData.ground=w;let M=new ti().load(la(_d("tex/1k/water_n_n.webp")?"tex/1k/water_n_n.webp":"tex/512/water_n_n.webp"));M.wrapS=M.wrapT=Rn;let C=Ei(new pn({color:1845794,roughness:.08,metalness:0}),{key:"water",uniforms:{tW:{value:M}},frag:S=>S.replace("#include <common>",`#include <common>
uniform sampler2D tW;`).replace("#include <clearcoat_normal_fragment_begin>",`{ vec2 q=vWP.xz*.12; vec3 a=texture2D(tW,q+uTime*vec2(.012,.007)).xyz*2.-1.,b=texture2D(tW,q*2.7-uTime*vec2(.02,.013)).xyz*2.-1.; vec3 w=normalize(vec3((a.x+b.x)*.16,1.,(a.y+b.y)*.16)); normal=normalize((viewMatrix*vec4(w,0.)).xyz); float gz=smoothstep(.52,.62,texture2D(uNoise,vWP.xz*.011).r); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.045,.09,.02),gz); roughnessFactor=mix(roughnessFactor,.8,gz); }
#include <clearcoat_normal_fragment_begin>`)});for(let S of s.water){let x=new ei(S.map(b=>new _e(b[0],-b[1]))),y=new Kr(x);y.rotateX(-Math.PI/2);let E=new bt(y,C);E.position.y=-.1,t.add(E)}for(let S of s.fields)if(S.t==="pond"){let x=new ei(S.p.map(b=>new _e(b[0],-b[1]))),y=new Kr(x);y.rotateX(-Math.PI/2);let E=new bt(y,C);E.position.y=-.11,t.add(E)}return{root:t,med:d}}var Sg=(s,e,t)=>{let n=!1;for(let i=0,r=t.length-1;i<t.length;r=i++)t[i][1]>e!=t[r][1]>e&&s<(t[r][0]-t[i][0])*(e-t[i][1])/(t[r][1]-t[i][1])+t[i][0]&&(n=!n);return n},lu=class{constructor(e){this.tier=e,this.types={},this.root=new mt,this.items=[],this.last=new q(1e9,0,0),this.dry=!0,this.m=new $e}async load(e,t){await Promise.all(e.map(async n=>{try{let i=await uu(_d(`veg/${n}.glb`)?`veg/${n}.glb`:`vegm/${n}.glb`),r=[];i.scene.updateMatrixWorld(!0),i.scene.traverse(a=>{if(a.isMesh){let o=rf(a.geometry);o.applyMatrix4(a.matrixWorld),r.push({ge:o,mat:a.material})}}),this.types[n]=this.prep(n,r)}catch(i){console.warn("veg",n,i)}t&&t()}))}prep(e,t){return t.map(({ge:n,mat:i})=>{let r=i.name.startsWith("leaf"),a=new Ft;for(let d of["position","normal","uv"])n.attributes[d]&&a.setAttribute(d,n.attributes[d]);a.setIndex(n.index);let o=n.attributes.color||n.attributes.color_0,c=a.attributes.position.count,l=new Float32Array(c*4);for(let d=0;d<c;d++)l[d*4]=o?o.getX(d):0,l[d*4+1]=o?o.getY(d):.5,l[d*4+2]=o?o.getZ(d):1,l[d*4+3]=1;a.setAttribute("aVC",new At(l,4));let u=new pn({map:i.map,normalMap:r?null:i.normalMap,color:i.color,roughness:r?.62:.9,metalness:0,side:r?en:On,alphaTest:r?.42:0});r&&(u.alphaToCoverage=!1),u.name=e+(r?"_leaf":"_bark"),u.map&&(u.map.anisotropy=4),r&&u.map&&(u.map.premultiplyAlpha=!0,u.map.needsUpdate=!0);let h=e.includes("flower");return Ei(u,{leaf:1,key:"veg"+(r?"l":"b")+(u.map?1:0)+(u.normalMap?1:0),cap:new tt(0,0,0,-1),uniforms:{uLeafTint:{value:r?h?new Ve(1.1,1,1.02):new Ve(.86,.78,.84):new Ve(1,1,1)},uLeafTr:{value:r?1:0}},frag:r?d=>d.replace("#include <map_fragment>",`#include <map_fragment>
diffuseColor.rgb/=max(diffuseColor.a,.04);`).replace("float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;","float faceDirection = 1.0;").replace("#include <normal_fragment_begin>","vec3 normal=normalize(vNormal); vec3 nonPerturbedNormal=normal;").replace("#include <alphatest_fragment>","{ float mp=max(0.,log2(max(length(dFdx(vMapUv)),length(dFdy(vMapUv)))*1024.)); diffuseColor.a*=1.+mp*.22; if(diffuseColor.a<.42) discard; }"):null}),{g:a,m:u,leaf:r,depth:r?ua({leaf:1,map:u.map,alphaTest:.42}):ua({leaf:1})}})}pool(e,t,n){let i=this.types[e];if(!i)return null;let r=e+(n?"c":"");return this.pools||={},this.pools[r]?this.pools[r]:this.pools[r]=i.filter(a=>a.leaf||!e.includes("far")).map(a=>{let o=new Zi(a.g,a.m,t);return o.count=0,o.castShadow=n,o.receiveShadow=!0,o.customDepthMaterial=a.depth,o.frustumCulled=!1,this.root.add(o),o})}add(e,t,n,i,r=0,a){this.items.push({type:e,x:t,z:n,y:r,s:i,r:a??(t*12.9+n*78.2)%6.283})}update(e,t){if(this.film&&!this.force||(this.force=0,!t&&this.last.distanceToSquared(e)<(this.orbit?9:64)))return;this.last.copy(e);let n=this.film?"film":this.tier,i={film:110,high:48,med:17,low:62}[n],r={film:420,high:340,med:150,low:130}[n],a={film:190,high:150,med:58,low:40}[n],o={},c=(p,v,g,m)=>{let _=this.pool(p,g,m);if(!_)return;let w=p+(m?"c":""),M=o[w]||0;if(M>=g)return;o[w]=M+1;let C=Math.cos(v.r)*v.s,S=Math.sin(v.r)*v.s;this.m.set(C,0,S,v.x,0,v.s*(v.sy||1),0,v.y,-S,0,C,v.z,0,0,0,1);for(let x of _)x.setMatrixAt(M,this.m)},l=[],u=this.film?null:this.orbit,h=u?Math.min(30,5+u.distanceTo(e)*.3):0;for(let p of this.items){if(p.hidden)continue;if(u&&(p.type[0]==="t"||p.type[0]==="p")){let g=u.x-e.x,m=u.z-e.z,_=Math.hypot(g,m)||1,w=p.x-e.x,M=p.z-e.z,C=(w*g+M*m)/_,S=Math.abs(w*m-M*g)/_,x=12*p.s;if(Math.hypot(w,M)<h&&x>e.y-14)continue;if(C>0&&C<_*.9&&S<5+C*.34){let y=e.y+(u.y-5-e.y)*(C/_);if(x>y*.8)continue}}let v=Math.hypot(p.x-e.x,p.z-e.z,(e.y-5)*.8);p.d=v,l.push(p)}l.sort((p,v)=>p.d-v.d);let d=0,f={film:30,high:14,med:2,low:9}[n];for(let p of l){let v=p.type;v==="tree_flower"&&!this.dry&&(v="tree_a"),v.startsWith("tree")||v==="palm"?p.d<i&&d<f?(d++,c(v+"_hi",p,64,!0)):p.d<r?c(v+"_lo",p,900,p.d<a):c("canopy_far",p,{film:3e3,high:3e3,med:1e3,low:600}[n],!1):p.d<(v==="grass_tuft"?55:120)&&c(v,p,v==="grass_tuft"?2600:420,v!=="grass_tuft"&&p.d<60)}for(let p in this.pools)for(let v of this.pools[p])v.count=o[p]||0,v.instanceMatrix.needsUpdate=!0}};function Ag(s,e,t){let n=Eg(5);for(let[i,r,a]of e.trees){let o=n(),c=o<.5?"tree_a":o<.8?"tree_b":o<.9?"tree_flower":"palm";s.add(c,i,r,a*(c==="palm"?.95:.9)*(.85+n()*.3),-.12)}for(let i of e.woods){let r=1e9,a=-1e9,o=1e9,c=-1e9;for(let u of i.p)r=Math.min(r,u[0]),a=Math.max(a,u[0]),o=Math.min(o,u[1]),c=Math.max(c,u[1]);let l=Math.min(420,(a-r)*(c-o)*(i.d||1)/100);for(let u=0;u<l;u++){let h=r+n()*(a-r),d=o+n()*(c-o);Sg(h,d,i.p)&&s.add(n()<.7?"tree_a":"tree_b",h,d,.8+n()*.6,-.12)}}for(let[i,r,,,,a]of t)for(let o=4;o<a;o+=9)s.add(n()<.5?"tree_flower":"tree_b",i[0]+(r[0]-i[0])*o/a,i[1]+(r[1]-i[1])*o/a,.62+n()*.15,0);for(let i of e.fields)if(i.t!=="pond"){let r=1e9,a=-1e9,o=1e9,c=-1e9;for(let u of i.p)r=Math.min(r,u[0]),a=Math.max(a,u[0]),o=Math.min(o,u[1]),c=Math.max(c,u[1]);let l=Math.min(160,(a-r)*(c-o)/60);for(let u=0;u<l;u++){let h=r+n()*(a-r),d=o+n()*(c-o);Sg(h,d,i.p)&&s.add(n()<.6?"shrub_a":"shrub_b",h,d,.9+n()*.9,-.12)}}}var oM=new tt(.02,.03,.045,0),hu=class{constructor(e){this.tier=e,this.lib={},this.root=new mt,this.in=new mt,this.out=new mt,this.lampG=new mt,this.root.add(this.in,this.out,this.lampG),this.em=[],this.mix=[]}mat(e){if(e.userData.k)return e;let t=e.name||"";return/lamp/.test(t)&&(e.emissive=new Ve(t==="lamp_tail"?16720401:t==="lamp_head"?16773590:16771528),e.userData.lamp=t),e.transparent&&(e.opacity=Math.max(e.opacity,.22),e.depthWrite=!1),Ei(e,{key:"glb"+[!!e.map,!!e.normalMap,!!e.roughnessMap,e.vertexColors,e.transparent,e.isMeshPhysicalMaterial,!!e.alphaTest].join(),transparent:e.transparent,cap:oM}),e.userData.lamp&&this.em.push(e),e}async load(e,t){await Promise.all(e.map(async n=>{try{let i=await uu(`prop/${n}.glb`);i.scene.traverse(r=>{r.isMesh&&(r.castShadow=!r.material.transparent,r.receiveShadow=!0,r.material=this.mat(r.material))}),i.scene.updateMatrixWorld(!0),this.lib[n]=this.merge(i.scene,n)}catch(i){console.warn("prop",n,i)}t&&t()}))}merge(e,t){let n=/^(wheel|mast|fork$)/,i=new mt,r=new Map,a=c=>{let l=null;for(;c;)n.test(c.name)&&(l=l||c),c=c.parent;return l},o=new Map;e.traverse(c=>{if(!c.isMesh)return;let l=["forklift","truck_cont"].includes(t)?a(c):null,u=(l?l.uuid:"")+"|"+c.material.uuid;r.has(u)||r.set(u,{a:l,m:c.material,g:[],cast:c.castShadow});let h=rf(c.geometry),d=l?l.matrixWorld.clone().invert().multiply(c.matrixWorld):c.matrixWorld;if(h.applyMatrix4(d),h.attributes.uv||h.setAttribute("uv",new At(new Float32Array(h.attributes.position.count*2),2)),!h.attributes.color)h.setAttribute("color",new At(new Float32Array(h.attributes.position.count*3).fill(1),3));else if(h.attributes.color.itemSize===4){let f=h.attributes.color,p=new Float32Array(f.count*3);for(let v=0;v<f.count;v++)p[v*3]=f.getX(v),p[v*3+1]=f.getY(v),p[v*3+2]=f.getZ(v);h.setAttribute("color",new At(p,3))}for(let f in h.attributes)["position","normal","uv","color"].includes(f)||h.deleteAttribute(f);h.index||h.setIndex([...Array(h.attributes.position.count).keys()]),r.get(u).g.push(h)});for(let{a:c,m:l,g:u,cast:h}of r.values()){l.vertexColors=!0;let d=new bt(u.length>1?pg(u):u[0],l);if(d.castShadow=h,d.receiveShadow=!0,c){if(!o.has(c)){let f=new mt;f.name=c.name,c.matrixWorld.decompose(f.position,f.quaternion,f.scale),o.set(c,f),i.add(f)}o.get(c).add(d)}else i.add(d)}return i.updateMatrixWorld(!0),i}many(e,t,n=this.in,i=!0){let r=this.lib[e];if(!r||!t.length)return;let a=new $e,o=new un,c=new q(0,1,0);r.traverse(l=>{if(!l.isMesh)return;let u=new Zi(l.geometry,l.material,t.length);t.forEach(([h,d,f,p=0,v=1],g)=>{a.compose(new q(h,d,f),o.setFromAxisAngle(c,p),new q(v,v,v)).multiply(l.matrixWorld),u.setMatrixAt(g,a)}),u.castShadow=i&&l.castShadow&&!(n===this.in&&this.tier!=="high"),u.receiveShadow=!0,u.computeBoundingSphere(),n.add(u)})}one(e,t,n,i,r=0,a=this.out){let o=this.lib[e];if(!o)return null;let c=o.clone(!0);return c.position.set(t,n,i),c.rotation.y=r,a.add(c),c}lamps(e){for(let t of this.em)t.emissiveIntensity=t.userData.lamp==="lamp_em"?6+e*9:t.userData.lamp==="lamp_head"?.2+e*7:.1+e*1.6}async chars(e){let t=async n=>{let i=await uu(`char/${n}.glb`);return i.scene.traverse(r=>{r.isMesh&&(r.castShadow=!0,r.receiveShadow=!0,r.frustumCulled=!1,r.material=this.mat(r.material))}),e&&e(),i};try{let[n,i,r]=await Promise.all(["worker","npc_a","npc_b"].map(t));this.ch={worker:n,npc_a:i,npc_b:r}}catch(n){console.warn("char",n)}}actor(e,t=this.out){let n=this.ch?.[e];if(!n)return null;let i=ru(n.scene);t.add(i);let r=new ho(i),a={};for(let c of n.animations)a[c.name]=r.clipAction(c);let o={o:i,mx:r,A:a,cur:null,play(c,l=.25,u=1){let h=a[c]||a.idle;h.timeScale=u,this.cur!==h&&(h.reset().fadeIn(l).play(),this.cur&&this.cur.fadeOut(l),this.cur=h)},once(c){let l=a[c];l&&(l.reset(),l.setLoop(Dl),l.clampWhenFinished=!0,l.fadeIn(.2).play(),this.cur&&this.cur.fadeOut(.2),this.cur=l,this.busy=l.getClip().duration)}};return this.mix.push(o),o}},pa=class{constructor(e,t,n=!0){this.p=e.map(r=>new q(r[0],0,r[1])),this.s=t,this.d=0,this.L=[0];let i=n?e.length:e.length-1;this.loop=n;for(let r=0;r<i;r++)this.L.push(this.L[r]+this.p[r].distanceTo(this.p[(r+1)%e.length]));this.T=this.L[i]}step(e,t,n=6){this.d=(this.d+this.s*e)%this.T;let i=0;for(;this.L[i+1]<this.d;)i++;let r=this.p[i],a=this.p[(i+1)%this.p.length],o=(this.d-this.L[i])/(this.L[i+1]-this.L[i]);t.position.x=r.x+(a.x-r.x)*o,t.position.z=r.z+(a.z-r.z)*o;let l=Math.atan2(a.x-r.x,a.z-r.z)-t.rotation.y;l=Math.atan2(Math.sin(l),Math.cos(l)),t.rotation.y+=l*(1-Math.exp(-e*n))}};function Rg(){let e=new lo;e.setAttribute("position",new gt([-.5,0,0,.5,0,0,.5,1,0,-.5,1,0],3)),e.setIndex([0,1,2,0,2,3]);let t=new Float32Array(2600*4);for(let r=0;r<2600*4;r++)t[r]=Math.random();e.setAttribute("aS",new bi(t,4)),e.instanceCount=2600;let n=new fn({transparent:!0,depthWrite:!1,uniforms:{uTime:Fe.uTime,uRain:Fe.uRain,uFogCol:Fe.uFogCol,uCapK:Fe.uCapK,uOpt:{value:22}},vertexShader:"attribute vec4 aS; uniform float uTime,uRain,uOpt; varying float vA; varying vec2 vQ; void main(){ vQ=position.xy; vec3 B=vec3(26.,18.,26.); vec3 c=cameraPosition; float sp=13.+aS.w*4.; vec3 p=vec3(aS.x,fract(aS.y-uTime*sp/B.y),aS.z)*B; p.xz=mod(p.xz-c.xz,B.xz)-B.xz*.5+c.xz; p.y=mod(p.y-c.y,B.y)-B.y*.45+c.y; vec3 v=normalize(p-c); vec3 sd=normalize(cross(v,vec3(0.,1.,0.))); float L=.42+.3*aS.w; float d=distance(p,c); vec3 q=p+sd*position.x*(.004+d*.0011)+vec3(.05,1.,.02)*position.y*L; vA=smoothstep(.6,2.5,d)*smoothstep(14.,7.,d)*step(aS.w,uRain); if(p.x>.5&&p.x<41.&&p.z>21.5&&p.z<82.5&&p.y<15.5||p.x>18.5&&p.x<40.&&p.z>uOpt-5.&&p.z<22.&&p.y<(uOpt<17.5?15.5:10.3)||p.y<0.) vA=0.; gl_Position=projectionMatrix*viewMatrix*vec4(q,1.); }",fragmentShader:"varying float vA; varying vec2 vQ; uniform vec3 uFogCol; uniform float uCapK; void main(){ float a=vA*(1.-abs(vQ.x)*2.)*vQ.y*(1.-vQ.y)*4.; gl_FragColor=vec4(uFogCol*1.9+uCapK*.16,a*.62); }"}),i=new bt(e,n);return i.frustumCulled=!1,i.renderOrder=8,i.visible=!1,i}function Cg(s,e){if(e.length<s.bytes)throw new Error("loadGI: gi.bin truncated");let[t,n,i]=s.dim,r=t*n*i,a=s.suns.length,o=3+a,c=Object.fromEntries(s.channels.map(x=>[x.name,x])),l=t,u=n*o,h=new Uint8Array(r*o*4),d=x=>x<0?0:x>255?255:x+.5|0,f=c.lamp.offset,p=(x,y)=>{for(let E=0,b=0;E<i;E++)for(let A=0;A<n;A++){let D=(E*l*u+(A+x*n)*l)*4;for(let B=0;B<t;B++,b++,D+=4)y(b,D)}},v=x=>{let y=x.fmt==="rgb8"?3:4,E=x.offset;return(b,A)=>{let D=E+b*y;h[A]=e[D],h[A+1]=e[D+1],h[A+2]=e[D+2],h[A+3]=y===4?e[D+3]:255}};p(0,v(c.sky)),p(1,v(c.lamp)),p(2,v(c.lampDir));for(let x=0;x<a;x++){let y=c["sun"+x];y.fmt==="rgba8"?p(3+x,v(y)):p(3+x,(E,b)=>{let A=e[y.offset+E*2],D=e[y.offset+E*2+1],B=((D>>4)-7)/7*.6*A,I=((D&15)-7)/7*.4*A,z=A-I*.5,V=A+I*.5;h[b]=d(z+B*.5),h[b+1]=d(V),h[b+2]=d(z-B*.5),h[b+3]=e[f+E*4+3]})}let g=new Js(h,l,u,i);g.format=bn,g.type=gn,g.minFilter=g.magFilter=Ut,g.generateMipmaps=!1,g.unpackAlignment=1,g.needsUpdate=!0;let m=new Uint8Array(r*8);for(let x=0;x<r;x++){let y=c.cell.offset+x*4,E=c.sides.offset+x*3;for(let b=0;b<4;b++)m[x*8+b]=e[y+b];for(let b=0;b<3;b++)m[x*8+4+b]=e[E+b]}let _=new Js(m,t*2,n,i);_.format=bn,_.type=gn,_.minFilter=_.magFilter=It,_.generateMipmaps=!1,_.unpackAlignment=1,_.needsUpdate=!0;let w=x=>new q(...x),M={tGiVol:{value:g},tGiCell:{value:_},uGiMin:{value:w(s.min)},uGiStep:{value:new q(s.size[0]/t,s.size[1]/n,s.size[2]/i)},uGiDim:{value:w(s.dim)},uGiScale:{value:new tt(o,s.skyScale,s.lampScale,s.groundLum)},uGiA:{value:0},uGiB:{value:0},uGiMix:{value:0},uGiSunScale:{value:new _e(1,1)},uGiOpenSun:{value:new q},uSunColor:{value:new Ve(0,0,0)},uLampOn:{value:0},uGiStrength:{value:1}},C=s.suns.map(x=>w(x.dir).normalize()),S={meta:s,textures:{vol:g,cell:_},uniforms:M,suns:C,setLayers(x,y,E){let b=s.suns[x],A=s.suns[y];return!b||!A||(M.uGiA.value=x,M.uGiB.value=y,M.uGiMix.value=E,M.uGiSunScale.value.set(b.scale,A.scale),M.uGiOpenSun.value.set(...b.open).lerp(w(A.open),E)),S},setSun(x){if(C.length<2)return S.setLayers(0,0,0);let y=1e9,E=0,b=0,A=new q,D=x.clone().normalize(),B=new q;for(let I=0;I+1<C.length;I++){B.copy(C[I+1]).sub(C[I]);let z=Math.min(1,Math.max(0,A.copy(D).sub(C[I]).dot(B)/Math.max(B.lengthSq(),1e-9))),V=A.copy(C[I]).addScaledVector(B,z).normalize().distanceToSquared(D);V<y&&(y=V,E=I,b=z)}return S.setLayers(E,E+1,b)},dispose(){g.dispose(),_.dispose()}};return S.setLayers(0,0,0)}var Pg=`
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
`;var af={kolom:{t:"Kolom WF 300",p:["{n} batang, tinggi 12 m","Level +1,00 sampai +13,00","Jarak as 6 m, bentang 21 m"]},kuda:{t:"Kuda-kuda WF 250",p:["Bentang 21 m","Kemiringan 14\xB0","Level +13,00 sampai +15,87"]},gording:{t:"Gording CNP 125",p:["Jarak 1,2 m","Panjang 32 m","Elevasi +13,14"]},atap:{t:"Penutup atap",p:["\xB1758 m\xB2, 2 sisi","Kemiringan 14\xB0","Bubungan +16,08"]},dinding:{t:"Dinding 15 cm",p:["Tinggi 6 m","Pintu 6 \xD7 5 m di as B"]},clad:{t:"Cladding",p:["+6,00 sampai bidang atap","Lapis 6,00 \xB7 9,45 \xB7 12,00"]},kanopi:{t:"Sosoran 21 \xD7 5 m",p:["Tepi bawah +9,45","Rangka double L 50 \xD7 50"]},pintu:{t:"Pintu geser 2 daun",p:["Bukaan 6 \xD7 5 m"]},dak:{t:"Dak mezzanine B7",p:["12 \xD7 24 m, lantai +4,00","Multiplek 18 mm di atas hollow","Balok WF 200, kolom grid 6 m"]},leger:{t:"Leger CNP 125",p:["Isian besi \xD812","Tinggi 0,8 m, +12,20 ke +13,00"]},tali:{t:"Tali angin \xD816",p:["Silang, 4 pasang per trafe","Trafe A\u2013B, B\u2013C, D\u2013E, F\u2013G"]},trek:{t:"Trekstang \xD812",p:["Di 1/3 bentang gording"]},talang:{t:"Talang lembah",p:["Panjang 32 m","Lebar \xB10,44 m"]},pedestal:{t:"Pedestal beton",p:["0,45 \xD7 0,30 m","Tinggi 2 m, \u22121,00 ke +1,00"]}},Lg=new Set(["kolom","leger","kuda","gording","trek","tali","talang","atap","dinding","clad","girt","kanopi","pintu","dak","pedestal"]),du=["kolom","kuda","gording","atap","dinding","clad","dak","kanopi","pintu","leger","tali","trek","talang","pedestal"],cM=`#cls{position:absolute;inset:0;pointer-events:none;overflow:hidden;z-index:3}
.cl{position:absolute;left:0;top:0;will-change:transform;opacity:0;transition:opacity .3s}
.cl.on{opacity:1}
.cld{position:absolute;left:-5px;top:-5px;width:10px;height:10px;border-radius:50%;background:var(--c);box-shadow:0 0 0 2px rgba(17,19,18,.55),0 0 14px var(--c)}
.cll{position:absolute;left:0;top:0;overflow:visible;width:1px;height:1px}
.cll line{stroke:rgba(241,242,238,.85);stroke-width:1.2;stroke-dasharray:240;stroke-dashoffset:240;transition:stroke-dashoffset .45s cubic-bezier(.22,1,.36,1)}
.cl.on .cll line{stroke-dashoffset:0}
.clb{position:absolute;left:0;top:0;padding:8px 12px 9px;border-radius:10px;background:rgba(17,19,18,.86);border:1px solid rgba(241,242,238,.12);white-space:nowrap;opacity:0;transform:translateY(6px);transition:transform .42s cubic-bezier(.22,1,.36,1) .14s,opacity .3s .14s}
.cl.on .clb{opacity:1;transform:none}
.clt{display:block;font-size:13.5px;font-weight:500;color:#f1f2ee;line-height:18px}
.clt::before{content:'';display:inline-block;width:3px;height:13px;border-radius:2px;background:var(--c);margin-right:8px;vertical-align:-2px}
.clp{display:block;margin-top:2px;padding-left:11px;font-size:12.5px;line-height:17px;color:#b9beb8;font-variant-numeric:tabular-nums;min-height:17px}
.cw{display:inline-block;white-space:pre;animation:cwi .42s cubic-bezier(.22,1,.36,1) calc(var(--d,0ms) + var(--i)*38ms) both}
@keyframes cwi{from{transform:translateY(8px);opacity:0;filter:blur(3px)}}
.cout .cw{animation:cwo .2s ease-in calc(var(--i)*20ms) both}
@keyframes cwo{to{transform:translateY(-6px);opacity:0;filter:blur(3px)}}
#pins.hlo{opacity:0;pointer-events:none}
@media(max-width:600px){.clt{font-size:12.5px}.clp{font-size:11.5px}.clb{padding:7px 10px 8px}}
@media(prefers-reduced-motion:reduce){.cw,.clb,.cll line,.cl{transition:none!important;animation:none!important}}`,of=s=>s.split(/(\s+)/).filter(Boolean).map((e,t)=>`<span class="cw" style="--i:${t}">${e.replace(/</g,"&lt;")}</span>`).join(""),lM=(s,e)=>{s.classList.add("cout"),setTimeout(()=>{s.classList.remove("cout"),s.innerHTML=of(e)},230)};function Ig({cam:s,root:e,reg:t,CATS:n,S:i,pick:r,phone:a}){if(!document.getElementById("clcss")){let S=document.createElement("style");S.id="clcss",S.textContent=cM,document.head.appendChild(S)}let o=document.createElement("div");o.id="cls",e.appendChild(o);let c=new q,l=()=>a()?2:3,u=[],h=!1,d=0,f=0,p=S=>(t.cats[S]||[]).filter(x=>!t.items[x].opt||t.items[x].opt===i.opt).length,v=S=>af[S].p.map(x=>x.replace("{n}",p(S))),g=()=>{let S=document.createElement("div");return S.className="cl",S.innerHTML='<svg class="cll"><line x1="0" y1="0" x2="0" y2="0"/></svg><i class="cld"></i><div class="clb"><b class="clt"></b><span class="clp"></span></div>',o.appendChild(S),{e:S,ln:S.querySelector("line"),b:S.querySelector(".clb"),t:S.querySelector(".clt"),p:S.querySelector(".clp"),c:null,a:null,pg:0,tn:0,st:"idle"}},m=S=>(c.copy(S).project(s),{x:(c.x+1)/2*innerWidth,y:(1-c.y)/2*innerHeight,ok:c.z<1&&Math.abs(c.x)<.86&&c.y<.8&&c.y>-.72}),_=(S,x,y)=>{let E=(t.cats[S]||[]).filter(B=>!t.items[B].opt||t.items[B].opt===i.opt),b=innerWidth*(x+.5)/y,A=null,D=1e9;for(let B of E){let I=t.items[B];if(!I.c)continue;let z=new q(...I.c),V=m(z);if(!V.ok)continue;let O=Math.abs(V.x-b)+Math.abs(V.y-innerHeight*.45)*.6+s.position.distanceTo(z)*4;if(O>=D)continue;let Y=r(V.x,V.y);!Y||!Y.it||Y.it.cat!==S||(A=z,D=O)}return A},w=()=>new Set(u.map(S=>S.c).filter(Boolean)),M=(S,x)=>{let y=w();for(let E=0;E<du.length;E++){let b=du[(d+E)%du.length];if(y.has(b)||!af[b]||!p(b))continue;let A=_(b,x,l());if(A)return d=(d+E+1)%du.length,S.c=b,S.a=A,S.pg=0,S.tn=0,S.e.style.setProperty("--c",n[b]?n[b].c:"#ee7d33"),S.t.classList.remove("cout"),S.p.classList.remove("cout"),S.t.style.setProperty("--d","160ms"),S.p.style.setProperty("--d","300ms"),S.t.innerHTML=of(af[b].t),S.p.innerHTML=of(v(b)[0]),S.e.classList.add("on"),S.st="show",!0}return S.c=null,S.st="idle",!1},C=S=>{S.e.classList.remove("on"),S.st="gone",S.tn=0};return{set(S){if(S===h)return;h=S;let x=document.getElementById("pins");if(x&&x.classList.toggle("hlo",h),h)f=0;else for(let y of u)C(y),y.c=null,y.st="idle"},tick(S){if(!h||e.classList.contains("off")){o.style.display="none";return}o.style.display="";let x=l();for(;u.length<3;)u.push(g());f+=S,u.forEach((y,E)=>{if(E>=x){y.st!=="idle"&&(C(y),y.c=null,y.st="idle");return}if(y.tn+=S,y.st==="idle"&&f>E*.9)M(y,E);else if(y.st==="show"){let K=v(y.c);y.tn>2.5&&(y.tn=0,y.pg++,y.pg>=K.length?C(y):(y.p.style.setProperty("--d","0ms"),lM(y.p,K[y.pg])))}else y.st==="gone"&&y.tn>.45&&(y.c=null,M(y,E));if(!y.a)return;let b=m(y.a);if(!b.ok&&y.st==="show"){C(y);return}let A=E===1?-1:1,D=E===2?1:-1,B=A*30,I=D*58;y.e.style.transform=`translate(${b.x.toFixed(1)}px,${b.y.toFixed(1)}px)`,y.ln.setAttribute("x2",B),y.ln.setAttribute("y2",I);let z=y.b.offsetWidth,V=y.b.offsetHeight,O=A>0?B:B-z,Y=52;b.x+O+z>innerWidth-Y&&(O=-z-30),b.x+O<Y&&(O=30),O=Math.max(Y-b.x,Math.min(innerWidth-Y-z-b.x,O)),y.b.style.left=O+"px",y.b.style.top=(D<0?I-V:I)+"px"})}}}var je=(s,e=document)=>e.querySelector(s),uM=s=>{let e=document.createElement("template");return e.innerHTML=s.trim(),e.content.firstChild},hM={orbit:'<circle cx="12" cy="12" r="3.2"/><path d="M3 12c0-3 4-5 9-5s9 2 9 5-4 5-9 5c-2 0-3.6-.3-5-.8M7 13.4l-.4 3 3 .6"/>',fp:'<path d="M2.5 12S6 5.8 12 5.8 21.5 12 21.5 12 18 18.2 12 18.2 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="2.8"/>',tp:'<circle cx="12" cy="5" r="2.2"/><path d="M12 8v6M12 9.4l-3.8 2.2M12 9.4l3.8 2.2M12 14l-2.6 6M12 14l2.6 6"/>',sec:'<path d="M4 8l8-4 8 4v8l-8 4-8-4zM4 8l8 4 8-4M12 12v8"/><path d="M2.5 13.5l19-7" stroke-dasharray="2.5 2.2"/>',spec:'<path d="M5 4h9l5 5v11H5zM14 4v5h5M8.5 13h7M8.5 16.5h4.5"/>',build:'<path d="M4 20h16M6 20V9h5v11M11 12h7v8M6 9l2.5-4L11 9"/>',time:'<circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6L7 7M17 17l1.4 1.4M18.4 5.6L17 7M7 17l-1.4 1.4"/>',layer:'<path d="M12 4l8 4.2-8 4.2-8-4.2zM4 12.2l8 4.2 8-4.2M4 16l8 4.2 8-4.2"/>',dwg:'<path d="M4 5h16v14H4zM4 15h16M14 15v4M7 12V8.5h6V12"/>',ruler:'<path d="M3.5 15.5l12-12 5 5-12 12zM7 12l2 2M10 9l2.6 2.6M13 6l2 2"/>',eks:'<path d="M12 3.5v17M4 6.5h6v11H4zM14 6.5h6v11h-6zM4 13l6-6M4 17l6-6"/>'},Ai=(s,e)=>`<button class="ib glass" data-k="${s}" aria-label="${e}"><svg viewBox="0 0 24 24">${hM[s]}</svg><span>${e}</span></button>`,cf=["","Layout plan","Rencana pondasi","Rencana kolom","Rencana atap","Tampak utara","Tampak timur","Potongan A-A","Potongan B-B"],lf={"Layout Plan":1,"Renc. Pondasi":2,"Renc. Kolom":3,"Renc. Atap":4,"Tampak Utara":5,"Tampak Timur":6,"Potongan A-A":7,"Potongan B-B":8},dM=[[16.08,"+16.08 bubungan"],[13,"+13.00 ujung kolom"],[6,"+6.00 dinding"],[1,"+1.00 pedestal"],[0,"\xB10.00 lantai"],[-1,"\u22121.00"],[-1.4,"\u22121.40 dasar pondasi"],[-5.4,"\u22125.40 dasar strauss"]];function Dg(s){let{S:e,rig:t,cam:n,reg:i,CATS:r,SEC:a,U:o}=s,c=(N,X,k)=>new q(N,X,k),l=je("#card"),u=je("#hint"),h=je("#pins"),d=je("#ui"),f=null,p=[],v,g=(N,X=4200)=>{u.textContent=N,u.classList.remove("o"),clearTimeout(v),v=setTimeout(()=>u.classList.add("o"),X)};je("#rl").innerHTML=Ai("orbit","Terbang")+Ai("fp","Orang pertama")+Ai("tp","Orang ketiga"),je("#rr").innerHTML=Ai("sec","Section")+Ai("spec","Spek")+Ai("build","Tahap bangun")+Ai("eks","Sebelum & sesudah")+Ai("time","Waktu & cuaca")+Ai("layer","Tampilan")+Ai("dwg","Gambar kerja")+Ai("ruler","Ukur"),s.touch&&document.body.classList.add("touch");let m=N=>{l.innerHTML=N,l.classList.remove("hid"),document.body.classList.add("co"),l.scrollTop=0,l.querySelectorAll("input[type=range]").forEach(_);let X=je(".x",l);X&&(X.onclick=w)},_=N=>{let X=()=>N.style.setProperty("--p",(N.value-N.min)/(N.max-N.min)*100+"%");N.addEventListener("input",X),X()},w=()=>{l.classList.add("hid"),document.body.classList.remove("co");let N=f;f=null,N==="spec"&&(e.spec=!1,e.focus=null),N==="sec"&&(s.setSection(null),t.fly([70,27,-34],[27,4,27],1.6,40)),(N==="build"||N==="eks")&&s.setStage(2),(z||e.hl)&&setTimeout(O,0),e.sel&&(e.sel=0),N==="ruler"&&Ge(),s.applyVis(),me(),C()},M=(N,X)=>`<div class="ct"><div><h2>${N}</h2>${X?`<small>${X}</small>`:""}</div><button class="x" aria-label="Tutup">\xD7</button></div>`,C=()=>{document.querySelectorAll("#rl .ib").forEach(N=>N.classList.toggle("on",N.dataset.k===e.mode)),document.querySelectorAll("#rr .ib").forEach(N=>N.classList.toggle("on",N.dataset.k===f)),document.body.classList.toggle("walk",e.mode!=="orbit"),je("#sub").textContent=e.mode==="orbit"?"PT Sanwe Indo Perkasa, Kawasan Industri Gresik":e.mode==="fp"?"Orang pertama":"Orang ketiga"},S=N=>"<dl>"+N.map(([X,k])=>`<dt>${X}</dt><dd>${k}</dd>`).join("")+"</dl>",x=N=>(N||[]).filter(X=>lf[X]).map(X=>`<button class="chip" data-sh="${lf[X]}">${cf[lf[X]]}</button>`).join(""),y=()=>l.querySelectorAll("[data-sh]").forEach(N=>N.onclick=()=>Ue(+N.dataset.sh)),E={sec(){e.mode!=="orbit"&&s.setMode("orbit");let N=e.sec||"aa",X=(k,H)=>{s.setSection(k,null,H);let G=a[k];m(M("Potongan "+G.n,"Geser bidang potong, atau ketuk elemen untuk spek")+`<div class="row"><div class="seg">${Object.keys(a).map(Oe=>`<button data-q="${Oe}" class="${Oe===k?"on":""}">${a[Oe].n}</button>`).join("")}</div><button class="chip" data-sh="${G.sheet}">Gambar asli</button><button class="chip" id="spx">${e.spec?"Warna mati":"Warna struktur"}</button></div><label class="sl"><span>Posisi</span><input type="range" min="${G.min}" max="${G.max}" step=".05" value="${e.secPos[k]}" aria-label="Posisi potongan"><b></b></label>`);let $=je("input",l),ae=je("label b",l),le=()=>{ae.textContent=(+$.value).toFixed(2)+" m"};le(),$.oninput=()=>{le(),s.setSection(k,+$.value),me()},l.querySelectorAll("[data-q]").forEach(Oe=>Oe.onclick=()=>X(Oe.dataset.q,1)),je("#spx").onclick=()=>{e.spec=!e.spec,s.applyVis(),X(k)},y(),me()};X(N,1)},spec(){e.spec=!0,e.focus=null,s.applyVis(),fe(),me(),O();let N=je("#hlt",l);N&&(N.onclick=()=>{e.hl=!e.hl,e.hl?w():(s.applyVis(),fe()),O()})},build(N={}){e.sec&&s.setSection(null),e.mode!=="orbit"&&s.setMode("orbit");let X=s.RMIN,k=[...s.RENOV,[0,"Strauss & pondasi","Strauss \xD830 sampai \u22125,40, pondasi plat 2 \xD7 2 m"],[.1,"Pedestal, sloof, lantai","Pedestal +1,00, sloof, lantai kerja"],[.2,"Kolom WF 300","Kolom tiap 6 m, as B sampai G"],[.31,"Leger & kuda-kuda","Kuda-kuda WF 250 bentang 21 m"],[.47,"Gording, trekstang, tali angin","Gording CNP 125"],[.6,"Penutup atap","Atap seng gelombang"],[.71,"Dinding 6 m","Dinding bata 6 m, dinding eksisting diganti"],[.76,"Cladding","Cladding seng di atas dinding"],[.82,"Pintu & kanopi","Pintu geser 6 \xD7 5 m, sosoran 21 \xD7 5 m"],[.94,"Selesai","Gudang baru 21 \xD7 30 m"]];m(M("Tahap renovasi & bangun",'<span id="stn"></span>')+`<p id="sts" style="margin:2px 0 12px;color:#9ba29d;font-size:13px;line-height:18px;min-height:36px"></p><div class="row"><button class="chip on" id="ply">Putar</button><div class="seg" id="bph"><button data-v="${X}">Bongkar</button><button data-v="0">Bangun</button></div></div><label class="sl"><span>Tahap</span><input type="range" min="${X}" max="1" step=".002" value="${N.v??X}" aria-label="Tahap renovasi dan pembangunan"><b></b></label>`);let H=je("input",l),G=()=>{let $=+H.value,ae=[...k].reverse().find(le=>$>=le[0]);je("#stn").textContent=ae[1],je("#sts").textContent=ae[2]||"",je("label b",l).textContent=Math.round(($-X)/(1-X)*100)+"%",l.querySelectorAll("#bph button").forEach(le=>le.classList.toggle("on",$<0==+le.dataset.v<0)),s.setStage($>=.999?2:$)};H.oninput=()=>{b=0,G(),je("#ply").textContent="Putar"},je("#ply").onclick=()=>{b=b?0:1,b&&+H.value>=.999&&(H.value=X),je("#ply").textContent=b?"Jeda":"Putar"},l.querySelectorAll("#bph button").forEach($=>$.onclick=()=>{H.value=$.dataset.v,G(),Q(H)}),B=()=>{H.value=Math.min(1,+H.value+0),G(),Q(H)},b=N.play??1,je("#ply").textContent=b?"Jeda":"Putar",A=H,D=()=>{G(),Q(H)},t.fly([14,34,-22],[31,2,34],1.8,36),G()},eks(){e.sec&&s.setSection(null),e.mode!=="orbit"&&s.setMode("orbit"),m(M("Sebelum & sesudah","Area A6 di tapak gudang baru")+'<div class="row"><div class="seg" id="ba"><button data-s="e">Eksisting</button><button data-s="b">Baru</button></div></div><p id="bat" style="margin:10px 0 12px;color:#9ba29d;font-size:13px;line-height:18px;min-height:36px"></p><div class="row"><button class="chip" id="brv">Putar renovasi</button></div>');let N=X=>{s.setStage(X==="e"?s.RMIN:2),l.querySelectorAll("#ba button").forEach(k=>k.classList.toggle("on",k.dataset.s===X)),je("#bat").textContent=X==="e"?"Tangki 500 m\xB3 (cincin \xD88,64 m) dan 120 m\xB3 (\xD86,14 m) di kolam slab K.350, platform pengisian, sosoran lama":"Gudang 21 \xD7 30 m dan sosoran 21 \xD7 5 m menggantikan area A6",me(),C()};l.querySelectorAll("#ba button").forEach(X=>X.onclick=()=>N(X.dataset.s)),je("#brv").onclick=()=>{f="build",E.build({v:s.RMIN,play:1}),me(),C()},N("e"),t.fly([14,34,-22],[31,2,34],1.8,36)},time(){let N=G=>G<5.6?"Subuh":G<10?"Pagi":G<14.6?"Siang":G<17.3?"Sore":G<18.4?"Senja":"Malam";m(M("Waktu & cuaca","Posisi matahari dihitung untuk Gresik")+`<div class="row"><div class="seg" id="ssn"><button data-s="kemarau">Kemarau</button><button data-s="hujan">Hujan</button></div></div><div class="row sc">${[["Pagi",6.6],["Siang",12.2],["Sore",16.6],["Senja",17.75],["Malam",19.5]].map(([G,$])=>`<button class="chip" data-h="${$}">${G}</button>`).join("")}<button class="chip" id="day">Putar sehari</button></div><label class="sl"><span>Jam</span><input type="range" min="4.8" max="22" step=".05" value="${e.hour}" aria-label="Jam"><b></b></label>`);let X=je("input",l),k=()=>{let G=+X.value;je("label b",l).textContent=`${String(G|0).padStart(2,"0")}.${String(Math.round(G%1*60)%60).padStart(2,"0")}`,l.querySelectorAll("[data-h]").forEach($=>$.classList.toggle("on",$.textContent===N(G))),Q(X)},H=()=>l.querySelectorAll("[data-s]").forEach(G=>G.classList.toggle("on",G.dataset.s===e.season));k(),H(),X.oninput=()=>{I=null,s.setHour(+X.value),k()},l.querySelectorAll("[data-h]").forEach(G=>G.onclick=()=>{I={a:e.hour,b:+G.dataset.h,t:0,d:2.2,f:$=>{X.value=$,k()}}}),l.querySelectorAll("[data-s]").forEach(G=>G.onclick=()=>{s.setSeason(G.dataset.s),H()}),je("#day").onclick=()=>{I={a:5.2,b:20.5,t:0,d:22,lin:1,f:G=>{X.value=G,k()}}}},layer(){let N=(H,G)=>`<button class="chip ${e.vis[H]?"on":""}" data-v="${H}">${G}</button>`;m(M("Tampilan","Opsi, lingkungan, dan lapisan")+`<div class="row">${K()}</div><div class="row"><div class="seg"><button data-o="P" class="${e.opt==="P"?"on":""}">Sosoran: potongan</button><button data-o="D" class="${e.opt==="D"?"on":""}">denah</button></div></div><small style="display:block;color:var(--dim);margin-top:8px;font-size:12.5px">${e.opt==="P"?"Kanopi gantung +9.45 tanpa kolom as A, sesuai Potongan B-B.":"Kolom di as A dan atap utama menerus 35 m, sesuai denah."}</small><div class="row"><div class="seg" id="bkw"><button data-b="open" class="${e.back==="open"?"on":""}">Terbuka ke B7</button><button data-b="gap" class="${e.back==="gap"?"on":""}">Bukaan 6 m</button><button data-b="closed" class="${e.back==="closed"?"on":""}">Tertutup</button></div></div><small style="display:block;color:var(--dim);margin-top:8px;font-size:12.5px">Tembok belakang as G: ${e.back==="open"?"bata dan cladding dibuang, tinggal kolom dan kuda-kuda":e.back==="gap"?"bata 6 m dibuang, cladding atas tetap":"bata dan cladding utuh"}. B7 berisi rak dan dak mezzanine 12 \xD7 24 m.</small><div class="row"><div class="seg"><button data-c="osm" class="${e.ctx==="osm"?"on":""}">Lokasi asli</button><button data-c="maket" class="${e.ctx==="maket"?"on":""}">Maket netral</button></div></div><div class="row sc">${N("atap","Atap")}${N("dinding","Dinding")}${N("eks","Eksisting")}${N("isi","Isi gudang")}${N("veg","Tanaman")}</div><label class="sl"><span>Urai</span><input type="range" min="0" max="1" step=".01" value="${e.explode}" aria-label="Urai lapisan"><b></b></label><small style="display:block;color:var(--dim);margin-top:10px;font-size:11.5px">Data peta \xA9 OpenStreetMap contributors. Material dan langit CC0: ambientCG, Poly Haven. Karakter: Microsoft Rocketbox (MIT).</small>`);let X=je("input",l),k=je("label b",l);k.textContent=Math.round(e.explode*100)+"%",X.oninput=()=>{e.mode!=="orbit"&&s.setMode("orbit"),e.sec&&s.setSection(null),+X.value>.02&&e.explode<=.02&&t.fly([70,27,-14],[29.5,10,36],1.6,40),s.setExplode(+X.value),k.textContent=Math.round(X.value*100)+"%",me()},l.querySelectorAll("[data-o]").forEach(H=>H.onclick=()=>{s.setOpt(H.dataset.o),E.layer()}),l.querySelectorAll("[data-c]").forEach(H=>H.onclick=()=>{s.setCtx(H.dataset.c),E.layer()}),l.querySelectorAll("[data-b]").forEach(H=>H.onclick=()=>{s.setBack(H.dataset.b),E.layer()}),Z(()=>E.layer()),l.querySelectorAll("[data-v]").forEach(H=>H.onclick=()=>{e.vis[H.dataset.v]=e.vis[H.dataset.v]?0:1,s.applyVis(),E.layer()})},dwg(){Ue(1),f=null},ruler(){Ge(),m(M("Ukur jarak","Ketuk dua titik pada model")+'<dl id="mr"></dl>')}},b=0,A,D,B,I=null,z=null,V=0,O=()=>{z||(z=Ig({cam:n,root:d,reg:i,CATS:r,S:e,pick:s.pick,phone:()=>innerWidth<600})),z.set(Y())},Y=()=>!!e.hl&&!e.spec&&!e.sec&&f!=="build"&&f!=="eks"&&!e.tour,K=()=>`<button class="chip ${e.hl?"on":""}" id="hlt" style="--c:#ee7d33"><i></i>Highlight material & spek</button>`,Z=N=>{let X=je("#hlt",l);X&&(X.onclick=()=>{e.hl=!e.hl,s.applyVis(),O(),N&&N()})},Q=N=>N.style.setProperty("--p",(N.value-N.min)/(N.max-N.min)*100+"%"),fe=()=>{let N=Object.keys(r).filter(X=>i.cats[X]&&i.cats[X].some(k=>!i.items[k].opt||i.items[k].opt===e.opt)&&X!=="girt");if(!e.focus)m(M("Spek struktur","Pilih komponen, atau ketuk langsung di model")+`<div class="row">${K()}</div><div class="row sc">${N.map(X=>`<button class="chip" data-c="${X}" style="--c:${r[X].c}"><i></i>${r[X].n}</button>`).join("")}</div>`);else{let X=e.focus,k=s.stats(X),H=k.L[0],G=H.rows.filter(ae=>!/^(Grid|Posisi|Panjang as)$/.test(ae[0]));G.push(["Jumlah",k.n+(X==="tali"?" batang":" unit")]),k.len&&G.push(["Total panjang",k.len.toFixed(1)+" m (hitung model)"]),m(M(r[X].n,(H.src||[]).join(", "))+S(G)+`<div class="row sc">${x(H.src)}</div><div class="row sc">${N.map(ae=>`<button class="chip ${ae===X?"on":""}" data-c="${ae}" style="--c:${r[ae].c}"><i></i>${r[ae].n}</button>`).join("")}</div>`),y();let $=je(".chip.on[data-c]",l);$&&$.parentElement.scrollTo({left:$.offsetLeft-60})}l.querySelectorAll("[data-c]").forEach(X=>X.onclick=()=>{let k=X.dataset.c;e.spec=!0,s.focusCat(e.focus===k?null:k),fe(),me()})},Te=N=>{let X=r[N.cat]||s.SITECATS[N.cat];m(M(N.name,X?X.n:"")+S(N.rows||[])+`<div class="row sc">${x(N.src)}${r[N.cat]&&N.cat!=="girt"?`<button class="chip" id="all" style="--c:${r[N.cat].c}"><i></i>Sorot semua</button>`:""}</div>`),y();let k=je("#all");k&&(k.onclick=()=>{e.sel=0,e.spec=!0,f="spec",s.focusCat(N.cat),fe(),C(),me()})},ne=N=>{if(f===N){w();return}f&&w(),f=N,E[N](),C(),f&&me()};je("#rr").onclick=N=>{let X=N.target.closest(".ib");X&&(R(),ne(X.dataset.k))},je("#rl").onclick=N=>{let X=N.target.closest(".ib");if(!X)return;R();let k=X.dataset.k;k!=="orbit"&&["sec","build"].includes(f)&&w(),k!=="orbit"&&(l.classList.add("hid"),document.body.classList.remove("co"),f&&f!=="spec"&&(f=null)),s.setMode(k),C(),me(),k!=="orbit"&&g(s.touch?"Joystick untuk jalan, geser layar untuk melihat":"WASD jalan, Shift lari, Spasi lompat, klik layar untuk kunci mouse",5200)},addEventListener("keydown",N=>{N.target.tagName!=="INPUT"&&(N.code==="KeyV"&&(s.setMode(e.mode==="fp"?"tp":"fp"),C()),N.code==="Escape"&&(je("#sheet").classList.contains("on")?je("#sheet").classList.remove("on"):e.tour?R():(f||!l.classList.contains("hid"))&&w()))});function me(){h.innerHTML="",p=[];let N=(k,H,G={})=>{let $=uM(`<div class="pin ${G.lv?"lv":""}"><button style="--c:${G.c||"#f4b740"}">${G.c?"<i></i>":""}${H}</button></div>`);h.appendChild($);let ae=$.firstChild;G.f?ae.onclick=G.f:ae.style.pointerEvents="none",p.push({e:$,b:ae,p:k,pri:G.pri||0,w:0})};if(e.tour)return;if(f==="eks"&&e.stage<0){for(let[k,H]of[[c(32.2,13.3,26.3),"Tangki 500 m\xB3"],[c(32.2,7.9,43.6),"Tangki 120 m\xB3"],[c(30.5,8.9,18.4),"Platform pengisian"],[c(22.5,7.2,38),"Sosoran lama"],[c(36.6,1.8,35.3),"Pit collecting"]])N(k,H,{pri:6});return}let X=e.opt==="D";if(e.sec){let k=e.sec,H=e.secPos[k];if(k!=="dn")for(let[$,ae]of dM)N(k==="aa"?c(41.6,$,H):c(H,$,X?15.4:16.2),ae,{lv:1,pri:$===16.08||$===13||$===0?9:5});let G=k==="aa"?[["kuda",c(34,Rt(34)-.12,H)],["gording",c(37.5,Rt(37.5)+.1,H)],["kolom",c(19,8,H)],["strauss",c(40.6,-3.6,H)],["pondasi",c(19,-1.2,H)],["atap",c(25,Rt(25)+.2,H)]]:k==="bb"?[["leger",c(19,12.6,43)],["kolom",c(19,7,46)],["tali",c(24.2,14.2,37)],["kuda",c(22,Rt(22)-.1,40)],[X?"gording":"kanopi",X?c(24,Rt(24),30):c(H,9.9,18.6)]]:[["kolom",c(40,H,34)],["dinding",c(40,H,43)],["pintu",c(23,H,X?17:22)]];for(let[$,ae]of G)N(ae,r[$].n,{c:r[$].c,pri:7,f:()=>{f="sec",e.spec=!0,s.focusCat($);let le=s.stats($),Oe=le.L[0];m(M(r[$].n,(Oe.src||[]).join(", "))+S([...Oe.rows,["Jumlah",le.n+" unit"]])+`<div class="row sc"><button class="chip on" id="bk">Kembali ke potongan</button>${x(Oe.src)}</div>`),y(),je("#bk").onclick=()=>{e.focus=null,e.spec=!1,s.applyVis(),E.sec()}}})}else if(e.spec&&!e.focus&&e.explode<.02||e.explode>.02){let k=X?17:22,H=e.explode,G=ae=>r[ae].lift*H,$={kolom:c(40,8+G("kolom"),34),leger:c(40,12.6+G("leger"),43),kuda:c(34,Rt(34)+G("kuda"),k),gording:c(37.5,Rt(37.5)+G("gording"),27),trek:c(33,Rt(33)+G("trek"),24),tali:c(37.4,Rt(37.4)+G("tali"),37),pedestal:c(40,.7,28),kanopi:X?null:c(33,10+G("kanopi"),18),talang:c(41.2,13.1+G("talang"),49),atap:H>.02?c(35,Rt(35)+G("atap"),30):null,pondasi:H>.02?c(41,-1.2+G("pondasi"),46):null,strauss:H>.02?c(40.6,-4+G("strauss"),28):null,sloof:H>.02?c(40,-.2+G("sloof"),37):null,dinding:H>.02?c(33,3+G("dinding"),k):null,clad:H>.02?c(28,10+G("clad"),k):null};for(let ae in $)$[ae]&&N($[ae],r[ae].n,{c:r[ae].c,pri:5,f:()=>{e.spec=H<.02,f="spec",C(),s.focusCat(ae),fe(),me()}})}else if(!f&&e.mode==="orbit"&&e.stage>1.5){let k=(H,G,$,ae,le)=>()=>{t.fly(H,G,1.8),m(M($,ae)+(le?'<div class="row"><button class="chip on" id="wk">Masuk, orang pertama</button><button class="chip" id="wk3">Orang ketiga</button></div>':"")),le&&(je("#wk").onclick=()=>{l.classList.add("hid"),document.body.classList.remove("co"),s.setMode("fp",le),C(),me()},je("#wk3").onclick=()=>{l.classList.add("hid"),document.body.classList.remove("co"),s.setMode("tp",le),C(),me()})};N(c(29.5,16.4,40),"Gudang baru, 630 m\xB2",{pri:10,f:k([56,22,4],[29.5,6,34],"Gudang baru","21.00 \xD7 30.00 m, tinggi kolom 12 m di atas pedestal +1.00, bubungan +16.08",[23.5,18.5,Math.PI+.1])}),N(c(35,X?15:10.6,19),"Sosoran, 105 m\xB2",{pri:9,f:k([44,8,1],[31,6,20],"Sosoran baru",X?"21.00 \xD7 5.00 m, kolom as A (versi denah)":"21.00 \xD7 5.00 m, kanopi gantung +9.45 (versi potongan)",[31,9,Math.PI])}),N(c(10,15.8,40),"A1 eksisting",{pri:4,f:k([-14,24,8],[10,6,40],"A1, gudang eksisting","18 \xD7 36 m",[14.7,18,Math.PI])}),N(c(10,15.8,70),"A5 eksisting",{pri:2}),N(c(29.5,16.2,67),"B7",{pri:2}),N(c(32,3,0),"Gerbang",{pri:6,f:()=>{s.doorsAPI.toggle("g"),t.fly([33,3.4,-13],[31,2.4,8],1.6)}}),N(c(7,4.2,17),"A2",{pri:3,f:k([13,7,1],[8,2,16],"A2, bangunan eksisting","6 \xD7 10 m + 5 \xD7 5 m")}),N(c(15.5,3.2,4),"B3 Parkir",{pri:3,f:k([21,5,14],[15.5,1,4],"B3, parkir","8.30 \xD7 6.00 m, 1 mobil dan motor")}),N(c(8.6,3.4,2.6),"B2 Toilet",{pri:1}),N(c(23.6,3.6,3),"A3 Pos",{pri:3}),N(c(37.3,3.9,15.5),"B5",{pri:1})}}let Ee=c(0,0,0),ze=[];function ye(){{let G=performance.now(),$=V?Math.min(.25,(G-V)/1e3):0;V=G,z&&(z.set(Y()),z.tick($))}if(d.classList.contains("off")&&!e.tour)return;let N=innerWidth,X=innerHeight;ze.length=0;let k=t.mode==="orbit"?t.r:0,H=n.position.y<10&&!e.sec&&!e.spec;for(let G of p.slice().sort(($,ae)=>ae.pri-$.pri)){if(H&&G.pri<6&&!G.lv){G.e.style.opacity=0,G.b.style.visibility="hidden";continue}Ee.copy(G.p).project(n);let $=Ee.z<1&&Math.abs(Ee.x)<.97&&Math.abs(Ee.y)<.95,ae=(Ee.x+1)/2*N,le=(1-Ee.y)/2*X;if(G.e.classList.contains("lv")&&($=Ee.z<1&&Math.abs(Ee.y)<.95,G.w||(G.w=G.b.offsetWidth||90),ae=Math.max(60,Math.min(N-64-G.w,ae))),$&&!e.sec&&!e.spec&&e.explode<.02&&(k>190||k<14)&&($=!1),$){G.w||(G.w=G.b.offsetWidth||90);let ct=G.e.classList.contains("lv"),ve=ct?[ae,le-11,ae+G.w,le+11]:[ae-G.w/2,le-48,ae+G.w/2,le];(ve[0]<4||ve[2]>N-4||ve[1]<64)&&($=!1),$&&(ve[0]<58||ve[2]>N-58)&&le>X*.22&&le<X*.72&&!ct&&($=!1);for(let Ye of ze)$&&ve[0]<Ye[2]+4&&ve[2]>Ye[0]-4&&ve[1]<Ye[3]+2&&ve[3]>Ye[1]-2&&($=!1);$&&ze.push(ve)}G.e.style.opacity=$?1:0,G.b.style.visibility=$?"visible":"hidden",$&&(G.e.style.transform=`translate(${ae.toFixed(1)}px,${le.toFixed(1)}px)`)}it()}let Ie=[],yt=je("#meas"),Ge=()=>{Ie=[],yt.innerHTML="";let N=je("#mr");N&&(N.innerHTML="")};function it(){if(!Ie.length)return;let N=Ie.map(X=>(Ee.copy(X).project(n),[(Ee.x+1)/2*innerWidth,(1-Ee.y)/2*innerHeight,Ee.z<1]));yt.innerHTML=(N[1]&&N[0][2]&&N[1][2]?`<line x1="${N[0][0]}" y1="${N[0][1]}" x2="${N[1][0]}" y2="${N[1][1]}" stroke="#f4b740" stroke-width="2"/>`:"")+N.filter(X=>X[2]).map(X=>`<circle cx="${X[0]}" cy="${X[1]}" r="5" fill="#f4b740" stroke="#111" stroke-width="1.5"/>`).join("")}t.onTap=(N,X)=>{if(e.tour){R();return}if(e.mode!=="orbit"&&!s.touch&&document.pointerLockElement!==s.canvas&&s.canvas.requestPointerLock){try{let G=s.canvas.requestPointerLock();G&&G.catch&&G.catch(()=>{})}catch{}return}let k=document.pointerLockElement===s.canvas,H=s.pick(k?innerWidth/2:N,k?innerHeight/2:X);if(f==="ruler"){if(!H)return;if(Ie.length>1&&(Ie=[]),Ie.push(H.p.clone()),Ie.length===2){let G=Ie[0].distanceTo(Ie[1]),$=Ie[1].clone().sub(Ie[0]);je("#mr").innerHTML=`<dt>Jarak</dt><dd>${G.toFixed(2)} m</dd><dt>Mendatar</dt><dd>${Math.hypot($.x,$.z).toFixed(2)} m</dd><dt>Tegak</dt><dd>${Math.abs($.y).toFixed(2)} m</dd>`}return}if(!H||!H.it){e.sel&&(s.select(0),f||w());return}if(H.dyn&&s.doorsAPI.toggle(H.dyn),e.sel===H.id){s.select(0),f==="spec"?fe():f||w();return}if(s.select(H.id),Te(H.it),f==="sec"||f==="layer"||f==="time"||f==="build"){let G=f,$=je(".x",l);$.onclick=()=>{s.select(0),E[G]()}}else f==="spec"&&(je(".x",l).onclick=()=>{s.select(0),fe()})};let Re=je("#sheet"),ie=je("img",Re),he={x:0,y:0,s:1},ge=new Map,Ce=0;je(".tb",Re).innerHTML=cf.slice(1).map((N,X)=>`<button class="chip" data-i="${X+1}">${N}</button>`).join("");let we=()=>ie.style.transform=`translate(${he.x}px,${he.y}px) scale(${he.s})`,Ze=()=>{let N=Re.clientWidth,X=Re.clientHeight-130;he.s=Math.min((N-24)/ie.naturalWidth,X/ie.naturalHeight),he.x=(N-ie.naturalWidth*he.s)/2,he.y=62+(X-ie.naturalHeight*he.s)/2,we()};ie.onload=Ze;function Ue(N){Ce=N,Re.classList.add("on"),ie.src=`assets/dwg/${N}.webp`,je("h4",Re).textContent=cf[N],Re.querySelectorAll(".tb .chip").forEach(X=>X.classList.toggle("on",+X.dataset.i===N)),ie.complete&&Ze()}je(".tb",Re).onclick=N=>{let X=N.target.closest("[data-i]");X&&Ue(+X.dataset.i)},je(".x",Re).onclick=()=>Re.classList.remove("on"),Re.addEventListener("pointerdown",N=>{N.target.closest("button")||(ge.set(N.pointerId,[N.clientX,N.clientY]),Re.setPointerCapture(N.pointerId))}),Re.addEventListener("pointermove",N=>{let X=ge.get(N.pointerId);if(!X)return;let k=N.clientX-X[0],H=N.clientY-X[1];if(ge.size===1)he.x+=k,he.y+=H;else{let G=[...ge].find(([le])=>le!==N.pointerId)[1],$=Math.hypot(X[0]-G[0],X[1]-G[1]),ae=Math.hypot(N.clientX-G[0],N.clientY-G[1]);st((N.clientX+G[0])/2,(N.clientY+G[1])/2,ae/Math.max($,1))}ge.set(N.pointerId,[N.clientX,N.clientY]),we()});let st=(N,X,k)=>{let H=Math.max(.12,Math.min(5,he.s*k));k=H/he.s,he.x=N-(N-he.x)*k,he.y=X-(X-he.y)*k,he.s=H,we()};for(let N of["pointerup","pointercancel"])Re.addEventListener(N,X=>ge.delete(X.pointerId));Re.addEventListener("wheel",N=>{N.preventDefault(),st(N.clientX,N.clientY,Math.exp(-N.deltaY*.0013))},{passive:!1});let P=je("#joy"),W=je("i",P),L=null,ue=N=>{let X=P.getBoundingClientRect(),k=(N.clientX-X.left-X.width/2)/44,H=(N.clientY-X.top-X.height/2)/44,G=Math.hypot(k,H);G>1&&(k/=G,H/=G),t.joy.x=k,t.joy.y=H,W.style.transform=`translate(${k*38}px,${H*38}px)`};P.addEventListener("pointerdown",N=>{L=N.pointerId,P.setPointerCapture(L),ue(N)}),P.addEventListener("pointermove",N=>{N.pointerId===L&&ue(N)});for(let N of["pointerup","pointercancel"])P.addEventListener(N,()=>{L=null,t.joy.x=t.joy.y=0,W.style.transform=""});je("#bRun").onclick=N=>{t.run=!t.run,N.currentTarget.classList.toggle("on",t.run)},je("#bJmp").onclick=()=>t.jump();let pe=je("#film"),Me=je("div",pe),oe=Math.PI,He=[{d:8,t:["01","Kawasan","Kawasan Industri Gresik, di selatan Telaga Ngipik"],h:[16.2,16.6],a:[[150,70,-130],[26,4,30]],b:[[88,38,-62],[27,4,30]],fov:34},{d:7,t:["02","Gerbang dan halaman","Gerbang geser 10 m, parkir, pos, dan utilitas di muka tapak"],h:[16.6,16.8],a:[[36,2.2,-17],[30,4,12]],b:[[31,2.6,1.5],[28.5,5,22]],fov:46},{d:7,t:["03","Sosoran","21 \xD7 5 m, kanopi rangka double L di elevasi +9.45"],h:[16.8,16.9],a:[[43,4,6],[30,8,20]],b:[[22,2.4,10],[32,8.5,20]],fov:48},{d:8,t:["04","Di dalam gudang","Bentang bebas 21 m tanpa kolom tengah, as B sampai G"],h:[15.2,15.4],a:[[23.4,1.8,19],[26,3.2,40]],b:[[29.6,2.1,28],[28,5.4,50]],fov:58},{d:8,t:["05","Struktur","Kolom WF 300, kuda-kuda WF 250, gording CNP 125 tiap 1.20 m"],h:[15.4,15.6],a:[[64,22,2],[29,8,37]],b:[[54,13,10],[29,9,38]],fov:40,on:()=>{e.spec=!0,s.applyVis()},off:()=>{e.spec=!1,s.applyVis()}},{d:8,t:["06","Potongan A-A","Pondasi plat 2 \xD7 2 m di atas strauss \xD830 sampai \u22125.40"],h:[15.4,15.6],a:[[38,10,-14],[29.5,6,31.5]],b:[[27,4,-10],[29.5,5,31.5]],fov:44,on:()=>s.setSection("aa",31.5),off:()=>s.setSection(null)},{d:8,t:["07","Musim hujan","Permukaan basah, genangan, dan talang lembah di as barat"],h:[14.5,14.8],a:[[48,12,-12],[27,4,20]],b:[[36,5,0],[25,4,22]],fov:42,on:()=>s.setSeason("hujan"),off:()=>s.setSeason("kemarau")},{d:11,t:["08","Siang ke malam","Lampu high-bay dan lampu fasad menyala"],h:[16.9,19.4],a:[[60,20,-22],[28,5,26]],b:[[30,7,-20],[28.5,5.5,22]],fov:40}],xe=-1,De=0,U,R=()=>{if(!e.tour)return;let N=He[xe];N&&N.off&&N.off(),e.tour=!1,pe.classList.remove("on"),Me.classList.add("o"),d.classList.remove("off"),J=0,s.setHour(U.h),s.setSeason(U.s),t.tween=null,t.fly([88,46,-52],[26,3,34],1.6,38),je("#bTour").classList.remove("on"),C(),setTimeout(me,50)},J=0,de=()=>{f&&w(),l.classList.add("hid"),e.mode!=="orbit"&&s.setMode("orbit"),e.explode&&s.setExplode(0),s.select(0),U={h:e.hour,s:e.season},e.tour=!0,xe=-1,De=0,me(),pe.classList.add("on"),d.classList.add("off"),ce()},ce=()=>{let N=He[xe];if(N&&N.off&&N.off(),xe++,xe>=He.length){xe=He.length-1,R();return}De=0;let X=He[xe];X.on&&X.on(),Me.classList.add("o"),setTimeout(()=>{je("b",Me).textContent=X.t[0],je("h3",Me).textContent=X.t[1],je("p",Me).textContent=X.t[2],Me.classList.remove("o")},450),s.post.snap=1};je("#bTour").onclick=()=>e.tour?R():de(),pe.addEventListener("click",R);let Se=N=>N*N*(3-2*N),Ae=(N,X)=>{let k=innerWidth/innerHeight,H=X*.7+Se(X)*.3,G=c(...N.a[0]).lerp(c(...N.b[0]),H),$=c(...N.a[1]).lerp(c(...N.b[1]),H),ae=k<1?1.28:1;N.a[0][1]>5&&G.sub($).multiplyScalar(ae).add($);let le=G.clone().sub($),Oe=le.length();t.tween=null,t.tgt.copy($),t.g.tgt.copy($),t.r=t.g.r=Oe,t.pol=t.g.pol=Math.acos(le.y/Oe),t.az=t.g.az=Math.atan2(le.x,le.z),n.fov=k<1?Math.min(74,N.fov*1.38):N.fov,s.setHour(N.h[0]+(N.h[1]-N.h[0])*Se(X))},re=N=>{J=e.tour?innerWidth/innerHeight<1?.07:.11:0;let X=s.post.f.uBar;if(X.value+=(J-X.value)*(1-Math.exp(-N*4)),X.value<5e-4&&(X.value=0),e.tour){let k=He[xe];De+=N;let H=Math.min(1,De/k.d);Ae(k,H);let G=Math.min(1,De/.5,(k.d-De)/.5+.02);s.post.f.uFade.value=Math.max(0,Math.min(1,G)),De>=k.d&&ce()}else s.post.f.uFade.value+=(1-s.post.f.uFade.value)*Math.min(1,N*5);if(I){I.t=Math.min(1,I.t+N/I.d);let k=I.a+(I.b-I.a)*(I.lin?I.t:Se(I.t));s.setHour(k),I.f&&f==="time"&&I.f(k),I.t>=1&&(I=null)}if(b&&f==="build"&&(A.value=Math.min(1,+A.value+N/26),D(),+A.value>=.999)){b=0;let k=je("#ply");k&&(k.textContent="Ulang")}};return C(),{tour:re,pins:ye,refresh(){C(),me()},start(){d.classList.remove("off"),me(),C(),t.fly([62,24,-33],[28,4,27],3.4,40),g(s.touch?"Geser untuk memutar, cubit untuk zoom, ketuk elemen untuk spek":"Seret untuk memutar, roda untuk zoom, klik elemen untuk spek",6e3)},startTour:de,stopTour:R,TOUR:He,tourPose:Ae,film:pe,open:E,togg:ne,close:w,mkPins:me}}var Fg={a6:{n:"Eksisting A6, dibongkar",c:"#ffb08a"},alat:{n:"Alat bongkar",c:"#ffd23f"}},uf=-.62,hf=[[-.62,"Kondisi eksisting","Tangki 500 m\xB3 dan 120 m\xB3 di kolam penampung area A6"],[-.56,"Kosongkan halaman","Palet, IBC, drum, dan truk dipindahkan"],[-.5,"Kuras kolam penampung","Air dipompa keluar, pipa diputus"],[-.445,"Bongkar platform pengisian","Atap, dek, dan kolom baja dilepas"],[-.39,"Bongkar sosoran lama","Atap seng, gording, dan kolom pipa di sisi gudang A1"],[-.335,"Potong tangki 500 m\xB3","Cincin \xD88,64 m dipotong per lapis, diangkat mobile crane"],[-.235,"Potong tangki 120 m\xB3","Cincin \xD86,14 m, empat lapis pelat"],[-.165,"Bongkar dinding kolam dan pit","Pit collecting 3 \xD7 6 m dan buffer tank ikut dibongkar"],[-.1,"Pecah slab K.350","Slab beton 25 cm dan cincin pondasi tangki dipecah breaker"],[-.055,"Urug dan padatkan","Tanah urug dipadatkan roller, siap untuk strauss"]],pu={x:32.2,z:26.3,rr:4.321,r:4,h:11},mu={x:32.2,z:43.6,rr:3.072,r:2.75,h:6},Ng={x0:26.3,x1:38.3,z0:21,z1:52,fl:-.04,wt:1.25,wl:.32},fu=[[35.3,38,32.3,38.3],[36.6,38,46.3,51.7]],En=T(0,1,0),kg=(()=>{let s=(o,c,l,u,h)=>({x0:o,x1:c,z0:l,z1:u,y0:0,y1:h}),e=[];for(let o of[pu,mu]){let c=o.rr*.86;e.push(s(o.x-c,o.x+c,o.z-c,o.z+c,12))}let{x0:t,x1:n,z0:i,z1:r,wt:a}=Ng;e.push(s(t-.02,t+.3,i,r,a),s(n-.3,n+.02,i,r,a),s(t,n,i-.02,i+.3,a),s(t,n,r-.3,r+.02,a));for(let o of[27.5,33.5])for(let c of[16.2,20.6])e.push(s(o-.15,o+.15,c-.15,c+.15,8));for(let o of[22.3,28.3,34.3,40.3,46.3,51.8])e.push(s(25.7,26,o-.12,o+.12,6));return e.push(s(24.6,27.2,16.3,20.7,2),s(22.8,24.1,16.8,19.4,1.4),s(23.2,25.8,38.2,43),s(21.3,24,24.3,32.5,3.2),s(39.85,40.15,16.8,52.2,2.8)),e.push(s(18.9,19.1,27.85,58,13),s(19,40,52.1,52.3,13)),e})();function Ug(s){let e=new ri,t=Math.PI,n=(P,W,L,ue,pe,Me=["Foto lapangan","Layout A6 (layar CAD)"])=>s.add({cat:P,opt:"",name:W,qty:1,rows:L,src:Me,c:ue,box:pe}),i=(P,W,L,ue=3,pe=0)=>e.set({key:P+"~",id:W,t:L,kind:ue,base:pe,F:null}),r=(P,W)=>Array.from({length:W},(L,ue)=>[Math.cos(ue/W*t*2)*P,Math.sin(ue/W*t*2)*P]),a=(P,W,L,ue,pe,Me,oe=40,He=!1)=>e.extrude(P,r(ue,oe),T(W,pe,L),T(W,Me,L),T(1,0,0),T(0,0,1),He,!0),o=(P,W,L,ue,pe,Me)=>{T().subVectors(L,W).cross(T().subVectors(pe,W)).dot(Me)<0?e.quad(P,W,pe,ue,L):e.quad(P,W,L,ue,pe)},c=(P,W,L,ue,pe,Me,oe,He)=>{for(let xe=0;xe<oe;xe++){let De=xe/oe*t*2,U=(xe+1)/oe*t*2;o(P,T(W+Math.cos(De)*pe,ue,L+Math.sin(De)*pe),T(W+Math.cos(U)*pe,ue,L+Math.sin(U)*pe),T(W+Math.cos(U)*Me,ue,L+Math.sin(U)*Me),T(W+Math.cos(De)*Me,ue,L+Math.sin(De)*Me),He)}},l=(P,W,L,ue,pe,Me,oe,He,xe)=>{for(let De=0;De<He;De++){let U=Me+(oe-Me)*De/He,R=Me+(oe-Me)*(De+1)/He;e.rod(P,T(W+Math.cos(U)*ue,pe,L+Math.sin(U)*ue),T(W+Math.cos(R)*ue,pe,L+Math.sin(R)*ue),xe,5)}},u=(P,W,L,ue,pe,Me)=>o(P,T(W,Me,L),T(ue,Me,L),T(ue,Me,pe),T(W,Me,pe),En),h=(P,W,L,ue,pe,Me)=>{let oe=T().crossVectors(ue,L).normalize();oe.y<0&&oe.negate(),e.ribs(P,W,L,ue,oe,pe,()=>0,()=>Me,.2,.03,.008),e.F=null},{x0:d,x1:f,z0:p,z1:v,fl:g,wt:m,wl:_}=Ng,w=(P,W)=>{let L=n("a6",W.name,W.rows,[P.x,P.h+2,P.z],[P.x-P.rr,g,P.z-P.rr,P.x+P.rr,P.h+1.8,P.z+P.rr]);i("a6k",L,-.095+W.j,3,g-.01),a("concrete",P.x,P.z,P.rr,g-.02,.55,56,!0);let ue=Math.round(P.h/1.57),pe=P.h/ue,Me=.55,oe=Me+P.h;i("tank",L,W.t0-.012,4),a("rustS",P.x,P.z,P.r+.05,Me,Me+.1,48);for(let H=0;H<ue;H++){i("tank",L,W.t0+(ue-1-H)*W.dt,4);let G=Me+H*pe,$=G+pe;a(W.mat,P.x,P.z,P.r,G,$,56),H<ue-1&&a(W.mat,P.x,P.z,P.r+.007,$-.012,$+.012,56),H===W.ring&&(a("rustS",P.x,P.z,P.r+.075,$-.05,$+.05,56),c("rustS",P.x,P.z,$+.05,P.r,P.r+.075,56,En),c("rustS",P.x,P.z,$-.05,P.r,P.r+.075,56,T(0,-1,0)))}i("tank",L,W.t0-.006,4),a("rustS",P.x,P.z,P.r+.045,oe-.12,oe,56),c("rustS",P.x,P.z,oe,P.r-.02,P.r+.045,56,En),i("tankr",L,W.t0-.006,4);let He=T(P.x,oe+W.rise,P.z);for(let H=0;H<40;H++){let G=H/40*t*2,$=(H+1)/40*t*2,ae=T(P.x+Math.cos(G)*(P.r-.02),oe,P.z+Math.sin(G)*(P.r-.02)),le=T(P.x+Math.cos($)*(P.r-.02),oe,P.z+Math.sin($)*(P.r-.02));T().subVectors(le,ae).cross(T().subVectors(He,ae)).y>0?e.tri(W.mat,ae,le,He):e.tri(W.mat,ae,He,le)}i("tank",L,W.t0-.006,4);let xe=W.lad+.32,De=W.lad+t*2-(W.full?.32:1.9),U=P.r-.1;for(let H=xe;H<=De+.001;H+=(De-xe)/Math.max(1,Math.round((De-xe)*U/1.6)))e.rod("ladY",T(P.x+Math.cos(H)*U,oe,P.z+Math.sin(H)*U),T(P.x+Math.cos(H)*U,oe+1.1,P.z+Math.sin(H)*U),.022,5);for(let H of[oe+.55,oe+1.1])l("ladY",P.x,P.z,U,H,xe,De,Math.max(6,Math.round((De-xe)*9)),.02);let R=T(Math.cos(W.lad),0,Math.sin(W.lad)),J=T(-R.z,0,R.x),de=(H,G,$)=>T(P.x+R.x*(P.r+$)+J.x*H,G,P.z+R.z*(P.r+$)+J.z*H);for(let H of[-.22,.22])e.rod("ladY",de(H,Me,.22),de(H,oe+1.1,.22),.028,6);for(let H=Me+.3;H<oe;H+=.3)e.rod("ladY",de(-.22,H,.22),de(.22,H,.22),.014,5);for(let H of[-.22,.22])for(let G of[Me+2,oe-.4])e.rod("ladY",de(H,G,.02),de(H,G,.22),.02,5);let ce=H=>{let G=de(0,H,.62),$=[];for(let ae=0;ae<=8;ae++){let le=-t*.62+t*1.24*ae/8;$.push(T(G.x+(R.x*Math.cos(le)+J.x*Math.sin(le))*.42,H,G.z+(R.z*Math.cos(le)+J.z*Math.sin(le))*.42))}return $},Se=[];for(let H=Me+2.4;H<oe+.9;H+=.9){let G=ce(H);Se.push(G);for(let $=0;$<8;$++)e.rod("ladY",G[$],G[$+1],.016,5)}for(let H of[0,2,4,6,8])e.rod("ladY",Se[0][H],Se[Se.length-1][H],.014,4);i("a6p",L,-.505+W.j,3,g);let Ae=W.lad-.5,re=T(Math.cos(Ae),0,Math.sin(Ae)),N=(H,G=.14)=>T(P.x+re.x*(P.r+G),H,P.z+re.z*(P.r+G));e.rod("pvc",N(1.35),N(oe+.35),.05,8),e.rod("pvc",N(oe+.35),T(P.x+re.x*(P.r-.6),oe+.35,P.z+re.z*(P.r-.6)),.05,8),e.rod("pvc",N(1.35),T(d+.2,1.35,N(1.35).z),.05,8),e.rod("pvc",T(d+.2,1.35,N(1.35).z),T(d+.2,m+.2,N(1.35).z),.05,8);let X=T(Math.cos(W.out),0,Math.sin(W.out)),k=T(P.x+X.x*(P.r+.05),.5,P.z+X.z*(P.r+.05));if(e.rod("rustP",k,T(k.x+X.x*2.2,.5,k.z+X.z*2.2),.085,8),e.rod("rustS",T(k.x+X.x*.4,.5,k.z+X.z*.4),T(k.x+X.x*.46,.5,k.z+X.z*.46),.16,10,!0),W.mh!=null){i("tank",L,W.t0+(ue-1)*W.dt,4);let H=T(Math.cos(W.mh),0,Math.sin(W.mh)),G=T(P.x+H.x*P.r,1.25,P.z+H.z*P.r);e.rod("rustS",T(G.x-H.x*.05,1.25,G.z-H.z*.05),T(G.x+H.x*.32,1.25,G.z+H.z*.32),.34,18,!0),e.rod(W.mat,T(G.x+H.x*.32,1.25,G.z+H.z*.32),T(G.x+H.x*.37,1.25,G.z+H.z*.37),.45,20,!0)}return L};w(pu,{name:"Tangki bahan baku 500 m\xB3",rows:[["Kapasitas","500 m\xB3"],["Cincin pondasi","\xD88,64 m"],["Badan","\xB1\xD88,0 \xD7 11 m, dua susun (estimasi foto)"],["Status","dibongkar untuk gudang baru"]],mat:"tankR",t0:-.322,dt:.012,ring:3,rise:.32,lad:t*1.04,out:-t/2,mh:t*.62,full:!1,j:0}),w(mu,{name:"Tangki produk 120 m\xB3",rows:[["Kapasitas","120 m\xB3"],["Cincin pondasi","\xD86,14 m"],["Badan","\xB1\xD85,5 \xD7 6 m (estimasi foto)"],["Status","dibongkar untuk gudang baru"]],mat:"tankW",t0:-.225,dt:.012,ring:-1,rise:.22,lad:-t/2,out:t*.8,mh:null,full:!0,j:.006});let M=n("a6","Kolam penampung A6",[["Luas","\xB112 \xD7 31 m"],["Lantai","slab beton 25 cm K.350"],["Dinding","\xB11,6 m, cat biru mengelupas"],["Status","dibongkar, diurug"]],[d+1,m+.6,p+2],[d,g,p,f,m+.1,v]),C=.3,S=0,x=(P,W,L,ue)=>{let pe=Math.hypot(L-P,ue-W),Me=Math.max(1,Math.round(pe/3.4));for(let oe=0;oe<Me;oe++){let He=oe/Me,xe=(oe+1)/Me,De=P+(L-P)*He,U=P+(L-P)*xe,R=W+(ue-W)*He,J=W+(ue-W)*xe;i("a6w",M,-.165+S++*.0016,3,g-.1);let de=Math.min(De,U),ce=Math.max(De,U),Se=Math.min(R,J),Ae=Math.max(R,J);if(P===L){let re=P===d?d:f-C;e.cbx("bundW",re,g-.1,Se,re+C,m,Ae,.02),e.cbx("concrete",re-.04,m,Se,re+C+.04,m+.08,Ae,.015)}else{let re=W===p?p:v-C;e.cbx("bundW",de,g-.1,re,ce,m,re+C,.02),e.cbx("concrete",de,m,re-.04,ce,m+.08,re+C+.04,.015)}}};x(d,p,f,p),x(f,p,f,v),x(f,v,d,v),x(d,v,d,p);let y=d+C,E=f-C,b=p+C,A=v-C,D=[...new Set([y,E,...fu.flatMap(P=>[P[0],P[1]])])].filter(P=>P>=y&&P<=E).sort((P,W)=>P-W),B=[...new Set([b,A,...fu.flatMap(P=>[P[2],P[3]]),...Array.from({length:10},(P,W)=>b+(W+1)*3).filter(P=>P<A)])].sort((P,W)=>P-W);for(let P=0;P<B.length-1;P++)for(let W=0;W<D.length-1;W++){let L=(D[W]+D[W+1])/2,ue=(B[P]+B[P+1])/2;fu.some(pe=>L>pe[0]&&L<pe[1]&&ue>pe[2]&&ue<pe[3])||(i("a6s",M,-.1+(ue-p)/31*.035,3,g-.01),u("floorOld",D[W],B[P],D[W+1],B[P+1],g))}let I=n("a6","Pit collecting dan buffer tank",[["Collecting","3 \xD7 \xB16 m"],["Buffer tank","\xB11,5 \xD7 5,5 m"],["Konstruksi","beton bertulang, lapisan mild steel"],["Status","dibongkar"]],[36.6,1,35.3],[35.3,g-1.6,32.3,38,m,51.7]);for(let[P,W,L,ue]of fu){i("a6w",I,-.152+L*2e-4,3,g-1.6);let pe=g-.55;e.bx("rustS",P,pe,L,P+.02,g,ue),e.bx("rustS",W-.02,pe,L,W,g,ue),e.bx("rustS",P,pe,L,W,g,L+.02),e.bx("rustS",P,pe,ue-.02,W,g,ue),u("rustS",P,L,W,ue,pe);for(let[Me,oe,He,xe]of[[P-.2,P,L-.2,ue+.2],[W,W+.2,L-.2,ue+.2],[P,W,L-.2,L],[P,W,ue,ue+.2]])e.cbx("concrete",Me,g-.02,He,oe,g+.18,xe,.01)}i("air",M,-.5,3,g+.03),u("pond",y,b,E,A,_);let z=n("a6","Platform pengisian",[["Ukuran","\xB16 \xD7 4,4 m, atap \xB18,4 \xD7 7,1 m"],["Dek","+4,2 m, pelat bordes"],["Rangka","WF 150, cat biru"],["Status","dibongkar"]],[30.5,8.8,18.4],[26.3,0,14.9,34.7,8.3,22]),V=[27.5,33.5],O=[16.2,20.6],Y=P=>7.15+(P-14.9)*.085,K=4.2;i("plat",z,-.1,3,-.06);for(let P of V)for(let W of O)e.cbx("concrete",P-.25,-.05,W-.25,P+.25,.22,W+.25,.02);i("plat",z,-.424,3,0);for(let P of V)for(let W of O)e.ibeam("steelB",T(P,.22,W),T(P,Y(W)-.1,W),.15,.15,.007,.01,T(1,0,0));for(let P of O)e.rod("steelB",T(V[1],.4,P),T(V[1],K-.2,P===O[0]?O[1]:O[0]),.02,5);i("plat",z,-.43,4);for(let P of O)e.ibeam("steelB",T(V[0]-.1,K-.08,P),T(V[1]+.1,K-.08,P),.15,.1,.006,.009,En);for(let P of[27.5,29.5,31.5,33.5])e.ibeam("steelB",T(P,K-.1,O[0]),T(P,K-.1,O[1]),.12,.08,.005,.008,En);e.cbx("steelOld",27.3,K,16,33.7,K+.06,20.8,.01);for(let P of[28.1,30.9])for(let W of[17.3,19.4])e.rod("rustP",T(P,K+.06,W),T(P,K+.6,W),.07,8),e.rod("rustS",T(P-.2,K+.6,W),T(P+.2,K+.6,W),.06,8);e.rod("rustP",T(30.5,K+.45,20.4),T(30.5,K+.45,23.2),.08,8),e.rod("rustP",T(30.5,K+.45,23.2),T(30.5,m+.3,23.2),.08,8),i("plat",z,-.433,3,K);let Z=(P,W)=>{let L=P.distanceTo(W),ue=Math.max(1,Math.round(L/1.5));for(let pe=0;pe<=ue;pe++){let Me=T().lerpVectors(P,W,pe/ue);e.rod("ladY",Me,T(Me.x,Me.y+1.1,Me.z),.022,5)}for(let pe of[.5,1.1])e.rod("ladY",T(P.x,P.y+pe,P.z),T(W.x,W.y+pe,W.z),.022,5)};Z(T(27.35,K+.06,20.75),T(27.35,K+.06,16.05)),Z(T(27.35,K+.06,16.05),T(33.65,K+.06,16.05)),Z(T(33.65,K+.06,16.05),T(33.65,K+.06,20.75)),i("plat",z,-.43,3,0);for(let P of[28.2,28.65])e.rod("steelB",T(P,0,15.75),T(P,K+1,15.75),.025,6);for(let P=.3;P<K+.9;P+=.3)e.rod("steelB",T(28.2,P,15.75),T(28.65,P,15.75),.014,5);i("plat",z,-.437,4);for(let P of O)e.ibeam("steelB",T(26.4,Y(P)-.02,P),T(34.6,Y(P)-.02,P),.15,.1,.006,.009,En);for(let P of[27.5,30.5,33.5])e.cbeam("steelB",T(P,Y(14.9)+.08,14.9),T(P,Y(22)+.08,22),.15,.065,.02,.003,En);i("plat",z,-.44,4);for(let P=15.1;P<22;P+=1.15)e.cbeam("galv",T(26.3,Y(P)+.2,P),T(34.7,Y(P)+.2,P),.1,.05,.015,.002,En);i("plat",z,-.445,4);{let P=T(0,Y(22)-Y(14.9),7.1).normalize();h("zincOld",T(26.3,Y(14.9)+.26,14.9),T(1,0,0),P,8.4,7.1/P.z)}let Q=n("a6","Sosoran lama sisi gudang A1",[["Ukuran","\xB17 \xD7 30 m"],["Tinggi","\xB16,4 m ke 5,6 m"],["Rangka","kolom pipa, kasau WF, atap seng"],["Status","dibongkar"]],[22.5,7.2,30],[19,0,22,26.3,6.6,52]),fe=[22.3,28.3,34.3,40.3,46.3,51.8],Te=P=>6.42-(P-19.1)*.125,ne=Math.hypot(7.1,.89);i("sos",Q,-.1,3,-.06);for(let P of fe)e.cbx("concrete",25.6,-.05,P-.25,26.1,.12,P+.25,.02);i("sos",Q,-.34,3,0);for(let P of fe)e.rod("steelW",T(25.85,.12,P),T(25.85,Te(25.85)-.12,P),.1,10,!0);i("sos",Q,-.345,4),e.cbeam("steelW",T(25.85,Te(25.85)-.1,22),T(25.85,Te(25.85)-.1,52),.2,.075,.02,.003,En,-1),e.cbx("zincW",26.08,Te(26.1)-.3,22,26.28,Te(26.1)-.1,52,.01);for(let P of[28.3,46.3])e.rod("pvc",T(26.18,.1,P+.4),T(26.18,Te(26.1)-.2,P+.4),.055,8);i("sos",Q,-.35,4);for(let P of fe)e.ibeam("steelW",T(19.12,Te(19.12)-.1,P),T(26.15,Te(26.15)-.1,P),.2,.1,.005,.008,En);i("sos",Q,-.355,4);for(let P=19.5;P<26.1;P+=1.05)e.cbeam("galv",T(P,Te(P)+.02,22),T(P,Te(P)+.02,52),.1,.05,.015,.002,En);for(let P=0;P<5;P++){i("sos",Q,-.39+(4-P)*.006,4);let W=22+P*6,L=T(7.1,-.89,0).normalize();h("zincW",T(19.05,Te(19.05)+.1,W),T(0,0,1),L,6,ne+.1)}i("sos",Q,-.098,3,-.06);for(let P=22;P<52;P+=6)u("paving",19,P,d,Math.min(52,P+6),-.03);u("floorOld",f,p,40,v,-.02);let me=n("a6","Dinding eksisting A1, B7, dan pagar timur",[["A1 sisi timur","pintu geser eksisting 5,5 \xD7 4,8 m"],["Pagar","panel beton pracetak + bata"],["Status","diganti dinding gudang baru"]],[19.3,9,40],[18.8,0,22,19.2,13.3,58]);i("eksw",me,.705,3,0);let Ee=Rt(Mt.x0)+Mt.slope*9,ze=P=>Ee-Mt.slope*Math.abs(P-10),ye=(P,W,L,ue,pe,Me,oe)=>{e.wall("plasterOld",P,W,L,ue,.15,-.02,6,pe);let He=Math.hypot(L-P,ue-W),xe=T((L-P)/He,0,(ue-W)/He),De=T().crossVectors(xe,En).dot(Me)<0,U=De?T(L,0,ue):T(P,0,W),R=De?xe.clone().negate():xe;U.addScaledVector(Me,.08),e.ribs("zincOld",U,R,En,Me,He,()=>5.92,J=>oe(U.x+R.x*J,U.z+R.z*J),.25,.03,.008),e.F=null,e.bx("galv",Math.min(P,L)-.08,5.96,Math.min(W,ue)-.08,Math.max(P,L)+.08,5.98,Math.max(W,ue)+.08)};ye(19,22,19,58,[{s0:.35,s1:5.85,y0:-.2,y1:4.8}],T(1,0,0),()=>ze(19)-.05),ye(19,52.2,40,52.2,[],T(0,0,-1),P=>Rt(P)+.05),e.cbx("doorP",19.18,0,25.4,19.3,4.85,30.9,.01);for(let P=.55;P<4.8;P+=.6)e.bx("frame",19.3,P,25.45,19.32,P+.03,30.85);e.bx("galv",19.2,4.85,22,19.32,4.95,31.6),e.wall("concrete",40,16.8,40,52.2,.12,-.1,2.05);for(let P=16.8;P<=52.3;P+=2.4)e.cbx("concrete",39.88,-.1,P-.1,40.12,2.1,P+.1,.01);e.wall("brickE",40,16.8,40,52.2,.13,2.05,2.85),e.cbx("concrete",39.9,2.85,16.8,40.1,2.92,52.2,.01);let Ie=n("a6","Palet, IBC, dan drum",[["Isi","palet kayu, IBC 1.000 L, drum 200 L"],["Status","dipindahkan sebelum bongkar"]],[25.8,2.6,18.5],[22.8,0,16.3,27.2,2.1,20.7]),yt=11,Ge=()=>(yt=yt*16807%2147483647)/2147483647,it=(P,W,L,ue)=>{let[pe,Me]=ue?[1,1.2]:[1.2,1],oe=pe/2,He=Me/2;if(ue){for(let xe of[-He+.05,0,He-.05])e.bx("wood",P-oe,W+.022,L+xe-.05,P+oe,W+.122,L+xe+.05);for(let xe of[-oe+.05,-oe*.5,0,oe*.5,oe-.05])e.bx("wood",P+xe-.05,W+.122,L-He,P+xe+.05,W+.144,L+He);for(let xe of[-oe+.05,0,oe-.05])e.bx("wood",P+xe-.05,W,L-He,P+xe+.05,W+.022,L+He)}else{for(let xe of[-oe+.05,0,oe-.05])e.bx("wood",P+xe-.05,W+.022,L-He,P+xe+.05,W+.122,L+He);for(let xe of[-He+.05,-He*.5,0,He*.5,He-.05])e.bx("wood",P-oe,W+.122,L+xe-.05,P+oe,W+.144,L+xe+.05);for(let xe of[-He+.05,0,He-.05])e.bx("wood",P-oe,W,L+xe-.05,P+oe,W+.022,L+xe+.05)}},Re=(P,W,L,ue)=>{for(let pe=0;pe<L;pe++)it(P+(Ge()-.5)*.08,pe*.146,W+(Ge()-.5)*.08,ue)};i("isi",Ie,-.56,3,0);for(let[P,W,L,ue]of[[25.3,16.9,9,0],[26.6,16.95,12,0],[25.35,18.15,13,1],[26.6,18.2,7,0],[25.4,19.45,10,0],[26.6,19.6,14,1],[25.1,23.1,6,0],[25.1,24.35,9,1]])Re(P,W,L,ue);i("isi",Ie,-.552,3,0);for(let P of[17.4,18.75]){e.bx("galv",23.45-.6,0,P-.5,23.45+.6,.14,P+.5),e.cbx("ibc",23.45-.55,.14,P-.47,23.45+.55,1.12,P+.47,.05),e.cbx("ibcY",23.45-.55,.82,P-.47,23.45+.55,1.12,P+.47,.05),e.rod("ibc",T(23.45,1.12,P),T(23.45,1.2,P),.16,12,!0);for(let L of[-.58,-.29,0,.29,.58])e.rod("galv",T(23.45+L,.14,P-.5),T(23.45+L,1.16,P-.5),.012,4),e.rod("galv",T(23.45+L,.14,P+.5),T(23.45+L,1.16,P+.5),.012,4);for(let L of[.5,.85,1.16])e.rod("galv",T(23.45-.6,L,P-.5),T(23.45+.6,L,P-.5),.012,4),e.rod("galv",T(23.45-.6,L,P+.5),T(23.45+.6,L,P+.5),.012,4),e.rod("galv",T(23.45-.6,L,P-.5),T(23.45-.6,L,P+.5),.012,4),e.rod("galv",T(23.45+.6,L,P-.5),T(23.45+.6,L,P+.5),.012,4)}i("isi",Ie,-.548,3,0);for(let P=0;P<4;P++)for(let W=0;W<4;W++){if(P===3&&W>1)continue;let L=23.55+P*.62+(Ge()-.5)*.06,ue=38.6+W*.62+(Ge()-.5)*.06;a(W%3===2?"drumG":"drumB",L,ue,.29,0,.88,16,!0),a("rustS",L,ue,.3,.3,.33,16),a("rustS",L,ue,.3,.58,.61,16)}e.cbx("tarp",22.9,0,41.3,25.6,1.15,42.9,.12),Re(24.9,44.2,5,0),e.bx("steelOld",23,0,43.4,23.9,.35,44.9);let ie=(P,W,L)=>e.set({key:"alat~",id:P,t:W,kind:5,base:L,F:null}),he=(P,W,L)=>e.rod("tyre",T(P-(L?.27:0),.52,W-(L?0:.27)),T(P+(L?.27:0),.52,W+(L?0:.27)),.52,14,!0),ge=(P,W,L,ue,pe,Me,oe,He)=>{ie(P,oe,He),e.cbx("machY",W-1.25,.85,L-5,W+1.25,1.55,L+4.6,.04),e.cbx("machY",W-1.2,.7,L+4.6,W+1.2,3,L+6.4,.08),e.cbx("glass",W-1.05,1.9,L+6.38,W+1.05,2.85,L+6.42,.01);for(let de of[-3.9,-2.6,2.4,3.7])for(let ce of[-1,1])he(W+ce*1.05,L+de,!0);for(let de of[-4.2,3.2]){e.bx("machY",W-3.1,.62,de+L-.15,W+3.1,.85,de+L+.15);for(let ce of[-1,1])e.bx("frame",W+ce*3-.08,0,L+de-.08,W+ce*3+.08,.62,L+de+.08),e.cbx("steelOld",W+ce*3-.35,-.01,L+de-.35,W+ce*3+.35,.07,L+de+.35,.01)}let xe=T(W,2.7,L-1.4);e.cbx("machY",W-1.1,1.55,L-3,W+1.1,2.6,L-.3,.06),e.cbx("steelOld",W-1.05,1.6,L-4.6,W+1.05,2.5,L-3,.05),e.cbx("machY",W+.45,1.55,L-.8,W+1.15,3,L+.6,.05);let De=T(ue,Me,pe),U=T().subVectors(De,xe),R=U.length();U.normalize();let J=de=>T().copy(xe).addScaledVector(U,R*de);e.plate("machY",J(0),J(.42),.85,.95,En),e.plate("machY",J(.4),J(.72),.7,.78,En),e.plate("machY",J(.7),J(1),.55,.62,En),e.rod("steelOld",T(W,1.9,L+.1),J(.28),.13,8),e.rod("frame",T(ue,Me-.3,pe),T(ue,Me-3.4,pe),.018,4),e.cbx("machY",ue-.25,Me-4,pe-.2,ue+.25,Me-3.4,pe+.2,.03)},Ce=n("alat","Mobile crane 50 t",[["Tugas","angkat potongan dinding tangki"],["Posisi","bekas sosoran lama"]],[22.6,9,33],[20.5,0,28,25,8,41]);ge(Ce,22.6,34.6,pu.x-1,pu.z+.5,18.5,-.336,-.232),ge(Ce,22.6,34.6,mu.x-1,mu.z-.5,12.5,-.232,-.17);let we=n("alat","Excavator + breaker",[["Tugas","pecah dinding kolam, pit, dan slab K.350"]],[31,4,36],[28,g,34,36,4.5,38]);{ie(we,-.172,-.035);let P=30.2,W=36.2,L=g;e.cbx("tyre",P-1.9,L,W-1.5,P+1.9,L+.8,W-.9,.15),e.cbx("tyre",P-1.9,L,W+.9,P+1.9,L+.8,W+1.5,.15),e.cbx("steelOld",P-1,L+.8,W-1,P+1,L+1,W+1,.02),e.cbx("machY",P-1.6,L+1,W-1.15,P+1.1,L+2.05,W+1.15,.06),e.cbx("steelOld",P-1.75,L+1,W-1.1,P-1.2,L+2,W+1.1,.05),e.cbx("machY",P+.2,L+2.05,W-1.1,P+1.05,L+3.15,W-.1,.05),e.cbx("glass",P+1.04,L+2.25,W-1.05,P+1.07,L+3.05,W-.15,.01);let ue=T(P+1,L+1.8,W+.4),pe=T(P+3.8,L+4.4,W+.4),Me=T(P+5.3,L+1.9,W+.4);e.plate("machY",ue,pe,.4,.55,T(0,0,1)),e.plate("machY",pe,Me,.32,.42,T(0,0,1)),e.rod("frame",Me,T(Me.x+.1,L+.35,Me.z),.13,8),e.rod("steelOld",T(P+1.1,L+1.3,W+.4),T().lerpVectors(ue,pe,.55),.09,6)}let Ze=n("alat","Dump truck",[["Tugas","angkut puing beton dan potongan baja"]],[35.6,4,46],[34.3,g,42.3,36.9,3.5,50]);{ie(Ze,-.172,-.035);let P=35.6,W=46,L=g;e.cbx("steelOld",P-1.1,L+.7,W-3.6,P+1.1,L+1,W+2.6,.02),e.cbx("machY",P-1.15,L+.75,W-4.8,P+1.15,L+3,W-3.55,.08),e.cbx("glass",P-1,L+2,W-4.82,P+1,L+2.8,W-4.78,.01),e.cbx("steelOld",P-1.2,L+1,W-3.3,P+1.2,L+2.4,W+2.6,.04),e.cbx("soil",P-1.05,L+2.2,W-3.1,P+1.05,L+2.65,W+2.4,.3);for(let ue of[-3.9,.9,2])for(let pe of[-1,1]){let Me=P+pe*1;e.rod("tyre",T(Me-.25,L+.5,W+ue),T(Me+.25,L+.5,W+ue),.5,14,!0)}}let Ue=n("alat","Roller pemadat",[["Tugas","padatkan tanah urug lapis 20 cm"]],[30,3,34],[28.5,0,31.5,31.5,3,37]);{ie(Ue,-.058,-.004);let P=30,W=34.5,L=-.04;e.rod("steelOld",T(P-1.05,L+.75,W-1.6),T(P+1.05,L+.75,W-1.6),.75,18,!0),e.cbx("machY",P-.9,L+.5,W-1,P+.9,L+1.6,W+1.8,.08);for(let ue of[-1,1])e.rod("tyre",T(P+ue*.75-.22,L+.62,W+1.3),T(P+ue*.75+.22,L+.62,W+1.3),.62,14,!0);for(let[ue,pe]of[[-.7,.2],[.7,.2],[-.7,1.6],[.7,1.6]])e.rod("frame",T(P+ue,L+1.6,W+pe),T(P+ue,L+2.8,W+pe),.04,6);e.cbx("machY",P-.85,L+2.8,W+.05,P+.85,L+2.9,W+1.75,.02)}let st=n("a6","Tanah urug",[["Material","tanah urug dipadatkan per 20 cm"],["Lanjut","strauss \xD830, pondasi plat"]],[30,1,37],[19,-.1,22,40,0,52]);return e.set({key:"urug~",id:st,t:-.062,kind:5,base:-.001,F:null}),u("soil",19,22,40,52.1,-.045),e.done()}var Lo={x0:27.6,x1:39.85,z0:57.6,z1:81.85,y:4,cx:[27.7,33.7,39.25],cz:[57.7,63.7,69.7,75.7,81.3],st:{z0:79.05,z1:80.15,x1:27.6}},Og={n:"Dak mezzanine B7",c:"#7ee0b6",lift:4.5},Bg=(()=>{let s=[],e=(n,i,r,a,o,c)=>({x0:n,x1:i,z0:r,z1:a,y0:o,y1:c});for(let n of Lo.cx)for(let i of Lo.cz)s.push(e(n-.12,n+.12,i-.12,i+.12,0,4));let t=Lo.st;return s.push(e(t.x1-5.8,t.x1,t.z0-.05,t.z1+.05,0,4.1)),s})();function zg(s){let e=new ri,t=T(0,1,0),n=T(1,0,0),i=T(0,0,1),{x0:r,x1:a,z0:o,z1:c,y:l,cx:u,cz:h}=Lo,d=s.add({cat:"dak",opt:"",name:"Dak mezzanine B7",qty:1,rows:[["Ukuran","12 \xD7 24 m"],["Elevasi lantai","+4,00 m"],["Lantai","multiplek 18 mm di atas hollow 50\xD7100 @60 cm"],["Balok","WF 200\xD7100, anak balok WF 150 @2 m"],["Kolom","WF 200\xD7200, grid 6 m"],["Tangga","baja, lebar 1,1 m, 22 anak tangga"]],src:["Usulan, permintaan Bam"],c:[33.7,5.4,69.7],box:[r,0,o,a,5.1,c]}),f=(b,A=1,D=0)=>e.set({key:"dak~",id:d,t:b,kind:A,base:D,F:null}),p=l-.018,v=p-.1,g=v,m=g-.1;f(.88,0,0);for(let b of u)for(let A of h)e.cbx("concrete",b-.25,-.02,A-.25,b+.25,.1,A+.25,.02),e.bx("steelOld",b-.15,.1,A-.15,b+.15,.12,A+.15);f(.885,1,1);for(let b of u)for(let A of h)e.ibeam("steel",T(b,.12,A),T(b,g-.2,A),.2,.2,.008,.012,n);f(.895,1,4);for(let b of u)e.ibeam("steel",T(b,m,o-.05),T(b,m,c+.05),.2,.1,.0055,.008,t);for(let b of h)e.ibeam("steel",T(r-.05,m,b),T(a+.05,m,b),.2,.1,.0055,.008,t);for(let b=o+2;b<c-.4;b+=2)h.some(A=>Math.abs(A-b)<.5)||e.ibeam("steel",T(r,g-.075,b),T(a,g-.075,b),.15,.075,.005,.007,t);e.cbeam("steel",T(r-.02,g-.1,o),T(r-.02,g-.1,c),.2,.075,.02,.003,t,-1),e.cbeam("steel",T(r,g-.1,o-.02),T(a,g-.1,o-.02),.2,.075,.02,.003,t,-1),f(.905,1,4);for(let b=r+.3;b<a;b+=.6)e.bx("galv",b-.025,v,o,b+.025,p,c);f(.915,2,l);for(let b=r;b<a-.01;b+=1.22)for(let A=o;A<c-.01;A+=2.44){let D=Math.min(a,b+1.22),B=Math.min(c,A+2.44);e.bx("plywood",b+.002,p,A+.002,D-.002,l,B-.002)}f(.925,2,l);let _=Lo.st,w=(b,A)=>e.bx("steel",b-.02,l,A-.02,b+.02,l+1,A+.02),M=(b,A)=>{for(let I of[.5,.98])e.plate("steel",T(b.x,l+I,b.z),T(A.x,l+I,A.z),.04,.04,t);e.bx("steel",Math.min(b.x,A.x)-.01,l,Math.min(b.z,A.z)-.01,Math.max(b.x,A.x)+.01,l+.1,Math.max(b.z,A.z)+.01);let D=b.distanceTo(A),B=Math.max(1,Math.round(D/1.5));for(let I=0;I<=B;I++){let z=T().lerpVectors(b,A,I/B);w(z.x,z.z)}};M(T(r+.03,0,o+.03),T(a-.03,0,o+.03)),M(T(r+.03,0,o+.03),T(r+.03,0,_.z0)),M(T(r+.03,0,_.z1),T(r+.03,0,c-.03)),f(.92,1,1);let C=22,S=l/C,x=.27,y=(C-1)*x,E=_.x1-y;for(let b of[_.z0,_.z1])e.cbeam("steel",T(E-.15,0,b),T(_.x1,l-.05,b),.2,.075,.02,.004,T(-l/y,1,0).normalize(),b===_.z0?1:-1);for(let b=0;b<C-1;b++){let A=E+b*x,D=(b+1)*S;e.bx("steelOld",A,D-.03,_.z0+.02,A+x+.02,D,_.z1-.02)}for(let b of[_.z0-.03,_.z1+.03]){for(let A=0;A<=4;A++){let D=E+y*A/4,B=l*A/4;e.bx("steel",D-.02,B,b-.02,D+.02,B+1,b+.02)}e.plate("steel",T(E,1,b),T(_.x1,l+1,b),.04,.04,i)}return e.done()}Object.assign(md,Fg);Ni.dak=Og;var ks=new URLSearchParams(location.search),i0=matchMedia("(pointer:coarse)").matches,dr=(s,e,t)=>new q(s,e,t),fM=(()=>{try{let s=document.createElement("canvas").getContext("webgl2"),e=s.getExtension("WEBGL_debug_renderer_info"),t=e?s.getParameter(e.UNMASKED_RENDERER_WEBGL):"";return s.getExtension("WEBGL_lose_context")?.loseContext(),/Intel|UHD|Iris|Basic Render|SwiftShader|llvmpipe/i.test(t)&&!/Arc/i.test(t)}catch{return!1}})(),No={get(s){try{return+(localStorage.getItem(s)||0)}catch{return 0}},set(s,e){try{localStorage.setItem(s,e)}catch{}}},pr=ks.get("shot")?0:ks.get("safe")?+ks.get("safe"):No.get("kig-boot"),Bi=ks.get("q")||(i0||pr?"low":fM?"med":"high"),fs=Bi==="low",Gn=window.LDR||{p(){},wait(){},ready(){},onexit(s){s()}},be={hl:!1,back:"open",opt:"P",ctx:"osm",season:"kemarau",hour:8.4,mode:"orbit",sec:null,secPos:{},explode:0,stage:2,spec:!1,focus:null,sel:0,vis:{atap:1,dinding:1,eks:1,isi:1,veg:1},tour:!1,tool:null},Uo=document.getElementById("gl"),Bt=new Hl({canvas:Uo,antialias:!1,powerPreference:"high-performance",preserveDrawingBuffer:!!ks.get("shot")});Bt.shadowMap.enabled=!0;Bt.shadowMap.type=nr;Bt.toneMapping=ii;Bt.info.autoReset=!1;var rn=new $i,tn=new Zt(42,1,.3,2400),zt=new nu(Bt,Bi),Hn=new tu(Bt,rn,Bi),li=new su(be),_t=new iu(tn,Uo,li),Kt=new Xl,Dn,ls,ui,gr=[],Yt={neu:new mt,site:new mt,maket:new mt,dyn:new mt,eks:new mt};rn.add(Yt.neu,Yt.site,Yt.maket,Yt.dyn,Yt.eks);li.eks=kg;pr&&(zt.samples=0);var ko,an,kt,ps,Wt,cs={},hs,ds={},Oo="txt",Bo=Pt,_a={dyn:!1,veg:!1},ci=()=>new Promise(s=>setTimeout(s,0)),va=new Set(["strauss","pondasi","sloof","tulangan"]),Gg=new Set(["atap","clad","dinding","girt","talang"]);function gu(s,e){let t=ua({id:1});for(let{key:n,mat:i,g:r}of s){let[a,o]=n.split("~"),c=new bt(r,Dn[i]);c.userData={cat:a,opt:o||"",mat:Dn[i]},c.castShadow=!["glass","mark","markY","paving","floorOld","soil","fibre"].includes(i),c.receiveShadow=!0,c.customDepthMaterial=t,r.computeBoundingSphere(),e.add(c),gr.push(c)}}var gf={aa:{n:"A-A",ax:"z",min:16,max:84,def:33.96,nrm:[0,0,-1],sheet:7,cam:s=>[[34,8,s-42],[28.5,5.2,s]]},bb:{n:"B-B",ax:"x",min:.5,max:40.5,def:30.3,nrm:[1,0,0],sheet:8,cam:s=>[[s+52,8,34.5],[s,5.4,34.5]]},dn:{n:"Denah",ax:"y",min:.3,max:17,def:1.6,nrm:[0,1,0],sheet:3,cam:s=>[[29.4,62,46],[29.4,0,36]]}};function pM(){return Ei(new pn({color:7165504,roughness:1}),{key:"soilcut",frag:s=>s.replace("if(dot(uClipA.xyz,vWP)>uClipA.w||dot(uClipB.xyz,vWP)>uClipB.w) discard;","").replace("#include <color_fragment>","{ float h=vWP.x+vWP.z; float y=vWP.y; float n=texture2D(uNoise,vec2(h*.05,y*.16)).r; float n2=texture2D(uNoise,vec2(h*.23,y*.31)).g*.6+texture2D(uNoise,vec2(h*.71+.3,y*.9)).b*.4; float b1=-.35+(n-.5)*.3,b2=-2.3+(n-.5)*1.2,b3=-4.7+(n-.5)*1.4; vec3 c=mix(vec3(.16,.115,.075),vec3(.27,.185,.105),smoothstep(b1+.05,b1-.05,y)); c=mix(c,vec3(.31,.24,.155),smoothstep(b2+.2,b2-.2,y)); c=mix(c,vec3(.22,.215,.2),smoothstep(b3+.2,b3-.2,y)); float st=smoothstep(.62,.68,texture2D(uNoise,vec2(h*.47,y*.83)).a*.55+texture2D(uNoise,vec2(h*.13+.5,y*.17)).r*.5); c*=.62+n2*.7; c*=.9+.16*step(.5,fract(y*1.7+n*2.)); diffuseColor.rgb=c; }").replace("outgoingLight=kFog(outgoingLight);","outgoingLight=diffuseColor.rgb*uCapK*.4;")})}function mM(){let s=new bt(new vi(1,1),pM());s.renderOrder=2,s.frustumCulled=!1,rn.add(s);let e=(n,i,r)=>{let a=new mt,o=(d,f)=>{let p=new kn({side:d,colorWrite:!1,depthWrite:!1,depthTest:!1,stencilWrite:!0,stencilWriteMask:127,stencilFunc:Ol,stencilFail:f,stencilZFail:f,stencilZPass:f});p.defines={K_ID:""},p.onBeforeCompile=g=>{Object.assign(g.uniforms,Fe),g.vertexShader=g.vertexShader.replace("#include <common>",`#include <common>
varying vec3 vWP;`).replace("#include <project_vertex>",`#include <project_vertex>
vWP=(modelMatrix*vec4(transformed,1.)).xyz;`),g.fragmentShader=g.fragmentShader.replace("#include <common>",`#include <common>
varying vec3 vWP; uniform vec4 uClipA;`).replace("#include <clipping_planes_fragment>","if(dot(uClipA.xyz,vWP)>uClipA.w) discard;")};let v="sten";return p.customProgramCacheKey=()=>v,p},c=o(Qt,Bh),l=o(On,zh);for(let d of gr)if(n.has(d.userData.cat))for(let f of[c,l]){let p=new bt(d.geometry,f);p.userData={opt:d.userData.opt},p.renderOrder=r,p.frustumCulled=!1,a.add(p)}let u=new kn({color:i,stencilWrite:!0,stencilWriteMask:127,stencilFuncMask:127,stencilFunc:Ul,stencilRef:0,stencilFail:yo,stencilZFail:yo,stencilZPass:yo,polygonOffset:!0,polygonOffsetFactor:-2,polygonOffsetUnits:-8,side:en});u.onBeforeCompile=d=>{d.uniforms.uCapK=Fe.uCapK,d.vertexShader=d.vertexShader.replace("#include <common>",`#include <common>
varying vec3 vW;`).replace("#include <project_vertex>",`#include <project_vertex>
vW=(modelMatrix*vec4(transformed,1.)).xyz;`),d.fragmentShader=d.fragmentShader.replace("#include <common>",`#include <common>
uniform float uCapK; varying vec3 vW;`).replace("#include <opaque_fragment>",`float h=vW.x+vW.z; ${r<5?"vec2 q=vec2(h,vW.y); float l=smoothstep(.016,.006,abs(fract((q.x+q.y)*4.)-.5)/4.); outgoingLight=mix(diffuseColor.rgb,vec3(.02),l*.8)*uCapK*.8;":"outgoingLight=diffuseColor.rgb*uCapK*1.6;"}
#include <opaque_fragment>`)},u.customProgramCacheKey=()=>"cap"+(r<5?0:1);let h=new bt(new vi(1,1),u);return h.renderOrder=r+1,h.frustumCulled=!1,a.add(h),a.userData.q=h,rn.add(a),a},t=new mt;{let n=new kn({color:10130052,transparent:!0,opacity:.5,depthTest:!1,depthWrite:!1,side:en,stencilWrite:!0,stencilWriteMask:128,stencilFuncMask:128,stencilRef:128,stencilFunc:Ul,stencilZPass:Oh});n.onBeforeCompile=i=>{Object.assign(i.uniforms,Fe),i.vertexShader=i.vertexShader.replace("#include <common>",`#include <common>
varying vec3 vWP;`).replace("#include <project_vertex>",`#include <project_vertex>
vWP=(modelMatrix*vec4(transformed,1.)).xyz; gl_Position=projectionMatrix*viewMatrix*vec4(vWP-uClipA.xyz*(dot(uClipA.xyz,vWP)-uClipA.w-.003),1.);`).replace("#include <common>",`#include <common>
uniform vec4 uClipA;`),i.fragmentShader=i.fragmentShader.replace("#include <common>",`#include <common>
varying vec3 vWP; uniform vec4 uClipA; uniform float uCapK;`).replace("#include <clipping_planes_fragment>","if(dot(uClipA.xyz,vWP)>uClipA.w||vWP.y>-.03||dot(uClipA.xyz,vWP)<uClipA.w-14.) discard;").replace("#include <opaque_fragment>",`outgoingLight=diffuseColor.rgb*uCapK*.8;
#include <opaque_fragment>`)},n.customProgramCacheKey=()=>"proj";for(let i of gr)if(["strauss","pondasi","sloof","pedestal"].includes(i.userData.cat)){let r=new bt(i.geometry,n);r.userData={opt:i.userData.opt},r.renderOrder=2.5,r.frustumCulled=!1,t.add(r)}rn.add(t)}ds={prj:t,soil:s,con:e(new Set(["strauss","pondasi","sloof","pedestal"]),9406843,3),reb:e(new Set(["tulangan"]),14172970,5)},t.visible=ds.soil.visible=ds.con.visible=ds.reb.visible=!1}function Hg(s,e,t){if(be.sec=s,s){let n=gf[s];e==null&&(e=be.secPos[s]??n.def),be.secPos[s]=e,Fe.uSec.value=1,Fe.uClipA.value.set(...n.nrm,n.nrm[0]+n.nrm[1]+n.nrm[2]>0?e:-e);let i=n.ax!=="y",r=ds;for(let a of[r.prj,r.soil,r.con,r.reb])a.visible=i;if(i){let a=(o,c,l)=>{o.rotation.set(0,n.ax==="z"?Math.PI:Math.PI/2,0),o.scale.set(900,60,1),o.position.set(n.ax==="x"?e+l:20,c-30,n.ax==="z"?e-l:40)};a(r.soil,-.036,0),a(r.con.userData.q,0,.002),a(r.reb.userData.q,0,.004)}if(t){let[a,o]=n.cam(e),c=innerWidth/innerHeight,l=Math.max(1,Math.min(2.1,1.12/c)),u=dr(...o),h=dr(...a).sub(u).multiplyScalar(l).add(u);s==="dn"&&(_t.minY=.5),_t.fly(h,u,1.8,36,null,!0)}}else{Fe.uSec.value=0,Fe.uClipA.value.set(0,0,0,1e6);for(let n of Object.values(ds))n.visible=!1}Vn()}function Vn(){let s=be.stage<1.5,e=be.explode>.01,t=be.focus&&va.has(be.focus),n=e||t,i=be.ctx==="maket"||n;Fe.uMaket.value=i?1:0,ko.root.visible=!i,an.root.visible=!i&&!!be.vis.veg&&_a.veg,Yt.maket.visible=i&&!n,Yt.site.visible=!n;for(let a of gr){let{cat:o,opt:c}=a.userData,l=!c||c===be.opt;(o==="atap"||o==="talang")&&(l=l&&!!be.vis.atap),(o==="dinding"||o==="clad"||o==="girt")&&(l=l&&!!be.vis.dinding),o==="eks"&&(l=l&&!!be.vis.eks),va.has(o)&&!n&&!s&&(l=!1),o==="markaIn"&&(l=l&&!!be.vis.isi&&!s);let u=be.spec&&Gg.has(o)&&be.focus!==o;a.material=u?Dn.ghost:a.userData.mat,a.castShadow=u?!1:a.userData.cs??(a.userData.cs=a.castShadow),va.has(o)&&(a.castShadow=!1),a.visible=l;let h=Ni[o]?.lift;a.position.y=h?h*be.explode:0}for(let a of[ds.con,ds.reb,ds.prj])a&&a.children.forEach(o=>{o.userData.opt&&(o.visible=o.userData.opt===be.opt)});kt.root.visible=_a.dyn,kt.in.visible=!!be.vis.isi&&!n&&!s,kt.out.visible=!n,kt.lampG.visible=!n&&!s&&!be.spec,Yt.dyn.visible=be.stage>.85,Yt.eks.visible=be.stage<.75&&!n,kt.eksG&&(kt.eksG.visible=be.stage<-.556&&!n),cs.a&&(cs.a.visible=be.opt==="D"),cs.b&&(cs.b.visible=be.vis.dinding&&!be.spec),cs.a&&(cs.a.visible=cs.a.visible&&be.vis.dinding&&!be.spec),hs&&(hs.visible=!n),Yt.dyn.position.y=Ni.pintu.lift*be.explode;let r=new Map;if(be.hl&&!be.spec&&!be.focus)for(let a in Kt.items){let o=Kt.items[a];o&&Lg.has(o.cat)&&Ni[o.cat]&&(!o.opt||o.opt===be.opt)&&r.set(+a,[Ni[o.cat].c,.6])}if(be.spec||be.focus)for(let a in Kt.items){let o=Kt.items[a];!o||!Ni[o.cat]||(be.focus?o.cat===be.focus&&r.set(+a,[Ni[o.cat].c,.72]):!Gg.has(o.cat)&&o.cat!=="lantai"&&r.set(+a,[Ni[o.cat].c,.42]))}be.sel&&r.set(be.sel,["#ffd23f",1]),ls.light(r),ps&&(ps.material.uniforms.uOpt.value=be.opt==="D"?17:22),zt.snap=Math.max(zt.snap,0),r0()}var _u=async s=>Cg(Is(`gi/${s}/gi.json`),await ng(`gi/${s}/gi.bin`)),Vg,yu=()=>Vg||=ca(`assets/gid.${Oo}`,Bo.gid,()=>{}).then(()=>_u("D")).then(s=>{zi.D=s,Tu()}).catch(()=>{Vg=null}),ba={w:[],c:[]};function df(s){be.back=s,ls&&(ls.hide(ba.w,!1),ls.hide(ba.c,!1),s!=="closed"&&ls.hide(ba.w,!0),s==="open"&&ls.hide(ba.c,!0)),li.tick(),ui&&(Vn(),ui.refresh())}function Wg(s){be.opt=s,s==="D"&&yu(),Tu(),Vn(),ui.refresh()}function qg(s){be.ctx=s,Vn(),zt.snap=2}function ff(s){be.hour=s,Hn.set(s,be.season==="kemarau"?190:15),zo()}var xa=0;function Xg(s){be.season=s,xa=s==="hujan"?1:0,an.dry=s==="kemarau",an.update(tn.position,!0),ps.visible=!0}function zo(){let s=Fe.uNight.value;if(Fe.uLampOn.value=1+s*3.6,kt.lamps(s),bf)for(let t of bf)t.intensity=s*t.userData.i;Fe.uSunCol.value;let e=zi[yf]||zi[be.opt]||zi.P;e&&e.setSun(Fe.uSunDir.value.y>0?Fe.uSunDir.value:dr(0,1,0))}var zi={},us,bf,yf="P",Kg,gM=()=>be.stage<-.08?"E":be.stage<.6?"O":be.opt,s0=()=>Kg||=ca(`assets/gie.${Oo}`,Bo.gie,()=>{}).then(async()=>{zi.E=await _u("E"),zi.O=await _u("O"),Tu()}).catch(s=>{console.warn(s),Kg=null});function Tu(){let s=gM();if(!zi[s]){s==="E"||s==="O"?s0():s==="D"&&yu();return}s!==yf&&bM(s)}function bM(s){let e=zi[s];if(!(!e||!us)){yf=s;for(let t in us)e.uniforms[t]&&(us[t].value=e.uniforms[t].value);zo(),e.setSun(Fe.uSunDir.value);for(let t in us)us[t].value=e.uniforms[t].value}}var bu=new fo,jg=new _e,xM=s=>{let e=Fe.uClipA.value;return!Fe.uSec.value||e.x*s.x+e.y*s.y+e.z*s.z<=e.w+.001};function Yg(s,e){jg.set(s/innerWidth*2-1,1-e/innerHeight*2),bu.setFromCamera(jg,tn),bu.far=900,bu.params.Line={};let t=a=>{for(let o=a;o;o=o.parent)if(!o.visible)return!1;return!0},n=gr.filter(a=>t(a)&&a.material!==Dn.ghost&&a.userData.cat!=="markaIn"&&a.userData.cat!=="marka").concat(be.sec||!Yt.dyn.visible?[]:Yt.dyn.children.flatMap(a=>a.visible?a.children:[])),i=bu.intersectObjects(n,!1).find(a=>{if(!xM(a.point))return!1;let o=a.object.geometry.attributes.aId;return!o||!ls.hid.has(Math.round(o.getX(a.face.a)))});if(!i)return null;let r=Math.round(i.object.geometry.attributes.aId.getX(i.face.a));return{id:r,it:Kt.items[r],p:i.point,dyn:i.object.parent.userData.door}}function Jg(s){be.sel=s||0,Vn()}var Fs={b:0,a:0,g:0},Mu={b:null,a:null,g:null},$g={toggle(s){Mu[s]=Fs[s]>.5?0:1},open:Fs,man:Mu};function vM(s){let e=_t.pos,t=be.mode!=="orbit";for(let n of["b","a","g"]){let i=Mu[n]??(n==="g"?0:1);if(Mu[n]==null&&t){let[a,o,c]=n==="b"?[23,22,6]:n==="a"?[23,17,6]:[32,0,8];i=Math.hypot(e.x-a,e.z-o)<c?1:n==="g"?0:1}be.tour&&(i=1),Fs[n]+=Math.sign(i-Fs[n])*Math.min(Math.abs(i-Fs[n]),s*.45);let r=Fs[n]*Fs[n]*(3-2*Fs[n]);if(li.door[n]=r,n!=="g"){let a=cs[n];a&&(a.position.x=r*6)}else hs&&(hs.children[0].position.x=Mt.gate.x1-5-r*5-r*0,hs.children[1].position.x=Mt.gate.x1-5-5+0-0-r*5)}}function Zg(s,e){if(s!=="orbit"&&be.mode==="orbit"){if(e)_t.pos.set(e[0],0,e[1]),_t.yaw=e[2]??_t.yaw;else{let t=_t.tgt,n=t.x>-20&&t.x<60&&t.z>-20&&t.z<83&&_t.r<30;_t.pos.set(n?t.x:32,0,n?t.z:7),_t.yaw=n?_t.az:Math.PI-.25}_t.yaw0=_t.yaw,li.tick(),_t.collide(_t.pos,.3),_t.heading=_t.yaw+Math.PI,be.explode&&xf(0),be.focus&&(be.focus=null),be.ctx}_t.setMode(s),be.mode=s,Wt&&(Wt.o.visible=s==="tp"&&_a.dyn),Vn(),ui&&ui.refresh()}function xf(s){be.explode=s,Vn()}function Qg(s){be.stage=s,Fe.uStage.value=s,Tu(),Vn()}function e0(s){if(be.focus=s,Vn(),!s)return;let e=Kt.cats[s].map(t=>Kt.items[t]).filter(t=>!t.opt||t.opt===be.opt);if(be.mode==="orbit"&&!be.sec){let t=new Pn;for(let a of e)t.expandByPoint(dr(a.box[0],a.box[1],a.box[2])).expandByPoint(dr(a.box[3],a.box[4],a.box[5]));let n=t.getCenter(dr(0,0,0)),i=Math.max(1,1/(innerWidth/innerHeight)),r=va.has(s)||s==="lantai"||s==="pedestal";_t.fly(dr(n.x+30*i,(r?15:17)*i+2,n.z-34*i),n,1.5,40)}}function _M(s){let e=Kt.cats[s].map(t=>Kt.items[t]).filter(t=>!t.opt||t.opt===be.opt);return{n:e.reduce((t,n)=>t+(n.qty||1),0),len:e.reduce((t,n)=>t+(n.len||0),0),L:e}}var yM=3,r0=()=>{yM=3};function MM(){let s=kt,e=[];for(let p of[24.25,34.75])for(let v of[25,31,37,43,49])e.push([p,11.5,v]);for(let p of[30,42,54,66,76])e.push([10,11.5,p]);for(let p of[58,67,76])e.push([29.5,12,p]);s.many("highbay",e,s.lampG,!1);let t=[],n=[],i=[];for(let p of[35.2,38.9])for(let v=31.8;v<41;v+=2.78)t.push([p,0,v+.4,Math.PI/2]);for(let p=43.2;p<51;p+=2.78)t.push([38.9,0,p,Math.PI/2]);s.many("rack_bay",t),t.forEach(([p,,v],g)=>{for(let[m,_]of[[0,0],[1,1.75],[2,3.45]])for(let w of[-.66,.66]){let M=Math.sin(g*12.9+m*7.1+w)*.5+.5;M>.2&&(M>.58?i:n).push([p,_?_+.06:0,v+w,Math.PI/2,.92])}});for(let p=0;p<4;p++)for(let v=0;v<3;v++)n.push([21+v*1.35,0,44.2+p*1.55,(p*7+v)%3*.03]);for(let p=0;p<3;p++)for(let v=0;v<2;v++)i.push([21+v*1.4,0,33+p*1.55,0]);n.push([29.6,0,24.6,.1],[31,0,24.5,-.05],[36.4,0,19.6,.2],[37.9,0,19.4,0],[8,0,30,0],[9.5,0,30,.04],[8,0,31.6,0],[9.5,0,31.6,0],[4,0,36,0],[4,0,37.6,0],[12,0,44,0],[13.5,0,44,0]),i.push([4,0,46,0],[4,0,47.6,0],[5.6,0,46,0],[12,0,46,0]),s.many("pallet_cartons",n),s.many("pallet_rolls",i),s.many("slitter",[[24.2,0,39.4,Math.PI/2],[7,0,52,0],[7,0,64,0],[13,0,70,0]]),s.many("extinguisher",[[19.35,1,30,Math.PI/2],[39.62,1,43,-Math.PI/2],[27.2,1,22.3,0]]),s.many("power_box",[[19.3,1.4,31.6,Math.PI/2]]),s.many("ac_unit",[[3.6,2.5,14,-Math.PI/2],[3.6,2.5,19,-Math.PI/2],[15.35,2.3,18,Math.PI/2],[21.8,2.1,3.2,-Math.PI/2]],s.out),s.many("street_lamp",[[19.4,0,6.2,Math.PI/2],[.75,0,9,Math.PI/2],[39.3,0,9,-Math.PI/2]],s.out);let r=[];for(let p=-100;p<260;p+=32)Math.abs(p-30)>8&&r.push([p,-.1,-15.6+(p>152?3:0),0]);s.many("street_lamp",r,s.ctxG=new mt),rn.add(s.ctxG),s.many("wall_lamp",[[4.3,2.75,11.85,Math.PI],[9.2,2.75,11.85,Math.PI],[6,2.4,3.2,Math.PI/2]],s.out),s.fl={P:new mt,D:new mt},s.many("floodlight",[21,29.5,38].map(p=>[p,7.1,21.78,Math.PI]),s.fl.P),s.many("floodlight",[21,29.5,38].map(p=>[p,7.1,16.78,Math.PI]),s.fl.D),s.lampG.add(s.fl.P,s.fl.D),s.many("highbay",[[24.25,11.5,19.5],[34.75,11.5,19.5]],s.fl.D,!1),s.one("car",13,0,3.8,0),s.many("motorbike",[[16.7,0,2.2,Math.PI],[17.9,0,2.3,Math.PI],[16.7,0,5.9,0],[19.1,0,5.8,0],[17.9,0,5.9,.08]],s.out),s.one("truck_box",29.2,0,11.4,.18);{let p=[];for(let m=54.6;m<77;m+=2.78)p.push([20.35,0,m,Math.PI/2]);s.many("rack_bay",p);let v=[],g=[];p.forEach(([m,,_],w)=>{for(let[M,C]of[[0,0],[1,1.75],[2,3.45]])for(let S of[-.66,.66]){let x=Math.sin(w*7.7+M*3.1+S*2)*.5+.5;x>.18&&(x>.6?g:v).push([m,C?C+.06:0,_+S,Math.PI/2,.92])}li.props.push({x0:m-.6,x1:m+.6,z0:_-1.4,z1:_+1.4,y0:0,y1:5.5})});for(let m of[28.9,30.3,31.7,35.3,36.7,38.1])for(let _=59.2;_<80.8;_+=1.5){if([63.7,69.7,75.7].some(M=>Math.abs(M-_)<.7))continue;let w=Math.sin(m*3.1+_*1.7)*.5+.5;w<.12||(v.push([m,0,_,w>.5?.03:-.02]),w>.55&&v.push([m,1.45,_,0]),m<33&&_>60&&_<79&&w>.35&&w<.8?v.push([m+.3,4,_,0]):m>34&&w>.62&&g.push([m,4,_,0]))}s.many("pallet_cartons",v),s.many("pallet_rolls",g),li.props.push({x0:28.2,x1:32.4,z0:58.4,z1:81.4,y0:0,y1:3},{x0:34.6,x1:38.8,z0:58.4,z1:81.4,y0:0,y1:3},...Bg)}s.eksG=new mt,s.root.add(s.eksG),s.one("truck_box",22.6,0,28.6,Math.PI,s.eksG),s.eksG.visible=!1,li.props.push({x0:28,x1:30.6,z0:8,z1:14.8,y0:0,y1:2.9});for(let[p,,v]of t)li.props.push({x0:p-.6,x1:p+.6,z0:v-1.4,z1:v+1.4,y0:0,y1:5.5});li.props.push({x0:20.3,x1:24.4,z0:43.5,z1:49.6,y0:0,y1:1.6},{x0:20.3,x1:23.1,z0:32.3,z1:36.8,y0:0,y1:1.5},{x0:23.1,x1:25.3,z0:37.3,z1:41.5,y0:0,y1:2},{x0:28.9,x1:31.7,z0:23.9,z1:25.2,y0:0,y1:1.6});let a=s.one("forklift",30,0,30,0,s.in);s.fork=a&&{o:a,path:new pa([[30.2,27],[30.2,49.5],[27.6,50.4],[26.6,48],[26.6,27.5],[28.4,26]],1.9)};let o=s.one("truck_cont",-90,-.07,-17,Math.PI/2,s.ctxG);s.truck=o,Wt=s.actor("worker",rn),Wt&&(Wt.o.visible=!1,Wt.play("idle",0)),s.walk=[];let c=s.actor("npc_a");c&&(c.path=new pa([[26.2,8],[26.2,15.5],[33.5,15.5],[33.5,8]],1.01),c.play("walk",0),s.walk.push(c));let l=s.actor("npc_a",s.in);l&&(l.path=new pa([[25.8,29.5],[25.8,36.2],[33.2,36.2],[33.2,29.5]],1.01),l.path.d=9,l.play("walk",0),s.walk.push(l));let u=s.actor("npc_b");u&&(u.o.position.set(34.6,0,11.2),u.o.rotation.y=-1.9,u.play("talk",0));let h=s.actor("npc_a");h&&(h.o.position.set(33.3,0,11),h.o.rotation.y=1.45,h.play("idle",0)),bf=[];let d=0,f=(p,v,g,m,_,w=1,M=.93,C=.82)=>{d<30&&(Fe.uLampP.value[d].set(p,v,g,m),Fe.uLampC.value[d++].setRGB(_*w,_*M,_*C))};for(let[p,v,g]of e)f(p,v,g,p>19?g<52?0:2:1,16);for(let p of[21,29.5,38])f(p,7.1,21.2,3,9,1,.88,.68);for(let[p,v]of[[21.7,6.2],[3,9],[37,9]])f(p,7.8,v,3,10,1,.82,.55);for(let p of[-36,-4,60,92,124])f(p,7.8,-13.4,4,12,1,.8,.5)}function SM(){let s=(n,i,r,a,o=0)=>an.add(n,i,r,a,o);for(let n=.9;n<5.4;n+=.62)s(n%1.3<.6?"shrub_a":"broadleaf",20.75+Math.sin(n*9)*.25,n,.75,.1);for(let n=6.2;n<20.8;n+=.75)s(["shrub_b","fern","shrub_a"][(n*4|0)%3],.95,n,.7,.1);for(let n=.9;n<12.8;n+=.7)s(["shrub_a","broadleaf","fern","shrub_b"][(n*3|0)%4],38.75+Math.sin(n*7)*.3,n,.75,.1);s("palm",38.75,3.2,.85,.1),s("palm",38.8,8.6,.92,.1),s("palm",20.7,2.4,.8,.1),s("tree_b",.95,8.4,.62,.1),s("tree_b",.95,17,.58,.1);for(let[n,i,r,a]of[[4,-3.2,"tree_flower",.75],[13,-3.4,"tree_a",.62],[21,-3.2,"tree_flower",.7],[45,-3,"tree_b",.8],[54,-3.4,"tree_flower",.78],[64,-3.1,"tree_a",.66],[-6.5,-3.4,"tree_b",.8],[20,-18.5,"tree_a",.95],[6,-19,"tree_flower",.9],[42,-18.5,"tree_a",1],[56,-19,"tree_flower",.95],[-10,-19,"tree_b",1]])s(r,n,i,a,-.12);let e=3,t=()=>(e=e*16807%2147483647)/2147483647;for(let n=0;n<1500;n++){let i=-30+t()*110,r=t()<.55?-2.4-t()*1.6+.6:-16.2-t()*8;Math.abs(i-31)<6&&r>-16||s("grass_tuft",i,r,.7+t()*.9,-.12)}}function wM(){let s=Ei(new pn({color:14276561,roughness:.9}),{key:"slab",cap:new tt(.6,.59,.56,0)}),e=new ei,t=-10,n=50,i=-15,r=93,a=2;e.moveTo(t+a,-i),e.lineTo(n-a,-i),e.absarc(n-a,-i-a,a,Math.PI/2,0,!0),e.lineTo(n,-r+a),e.absarc(n-a,-r+a,a,0,-Math.PI/2,!0),e.lineTo(t+a,-r),e.absarc(t+a,-r+a,a,-Math.PI/2,-Math.PI,!0),e.lineTo(t,-i-a),e.absarc(t+a,-i-a,a,Math.PI,Math.PI/2,!0);let o=new no(e,{depth:1.4,bevelEnabled:!0,bevelSize:.12,bevelThickness:.12,bevelSegments:3,curveSegments:10});o.rotateX(-Math.PI/2),o.translate(0,-1.66,0);let c=new bt(o,s);c.receiveShadow=!0,Yt.maket.add(c);let l=new vi(60,6.5);l.rotateX(-Math.PI/2),l.translate(20,-.1,-10.4);let u=l.attributes.uv,h=l.attributes.position,d=new Float32Array(u.count*3);for(let p=0;p<u.count;p++)u.setXY(p,h.getZ(p)+10.4,h.getX(p)),d.set([3.25,1,0],p*3);l.setAttribute("aTint",new At(d,3));let f=new bt(l,Dn.road);f.receiveShadow=!0,Yt.maket.add(f)}var Mf=performance.now(),fr=Mf,Su=pr?1:{high:2,med:1.5,low:1.75}[Bi],Yn=Math.min(devicePixelRatio||1,fs?Math.min(1.25,Su):Su),hr=60,pf=0,xu=0,ma=0,ga=0;function Ns(){let s=innerWidth,e=innerHeight;Bt.setPixelRatio(1),Bt.setSize(s*Yn|0,e*Yn|0,!1),zt.size(s*Yn,e*Yn),tn.aspect=s/e,tn.updateProjectionMatrix(),r0()}addEventListener("resize",Ns);async function wu(s,e,t,n,i){let r=[],a=new Set;for(let h of s)h&&(e?h.traverse:h.traverseVisible).call(h,d=>{if(!d.isMesh&&!d.isLine)return;let f=d.material;if(!f||Array.isArray(f))return;let p=[f.uuid,!!d.isInstancedMesh,!!d.isSkinnedMesh,d.receiveShadow].join();a.has(p)||(a.add(p),r.push(d))});let o=new Set;for(let h of r)for(let d of["map","normalMap","roughnessMap","metalnessMap"]){let f=h.material[d];f&&f.image&&!o.has(f)&&(o.add(f),Bt.initTexture(f),await ci())}let c=0,l=0,u=async()=>{for(;c<r.length;){let h=r[c++],d=Bt.getRenderTarget();Bt.setRenderTarget(zt.main);let f;try{f=Bt.compileAsync(h,tn,rn)}catch{}Bt.setRenderTarget(d);try{await f}catch{}l++,n&&Gn.p(t+(n-t)*l/r.length,i),await ci()}};await Promise.all([u(),u(),u()])}var EM=["tree_a_hi","tree_a_lo","tree_b_hi","tree_b_lo","tree_flower_hi","tree_flower_lo","palm_hi","palm_lo","shrub_a","shrub_b","fern","broadleaf","grass_tuft","canopy_far"],t0=["truck_box","truck_cont","forklift","car","motorbike","pallet_cartons","pallet_rolls","rack_bay","slitter","highbay","street_lamp","wall_lamp","floodlight","extinguisher","ac_unit","power_box"];async function n0(){let s=fs?"vegl":"veg";await ca(`assets/${s}.${Oo}`,Bo[s],()=>{});let e=EM;if(fs)for(let t of e)await an.load([t]),await ci();else await an.load(e);Ag(an,Is("ctx/context.json"),ko.med),SM(),an.orbit=be.mode==="orbit"?_t.tgt:null,an.update(tn.position,!0),await wu([an.root],!0),_a.veg=!0,Vn()}async function mf(){if(await ca(`assets/dyn.${Oo}`,Bo.dyn,()=>{}),fs)for(let s of t0)await kt.load([s]),await ci();else await kt.load(t0);await kt.chars(),MM(),await wu([kt.root,kt.ctxG,Wt&&Wt.o],!0),_a.dyn=!0,Wt&&(Wt.o.visible=be.mode==="tp"),zo(),Vn()}async function TM(){Ns();let s=!!ks.get("shot");s||(No.set("kig-boot",Math.min(2,pr+1)),addEventListener("pagehide",()=>No.set("kig-boot",0))),fs&&wg(512);let e=fs?["basel"]:["base",Bi==="high"?"tex2k":"tex1k"];oa.set(e.reduce((f,p)=>f+Bo[p],0)),oa.f=f=>Gn.p(f*.5,"Mengunduh model"),await Promise.all(e.map(f=>ca(`assets/${f}.${Oo}`))),oa.f=null,Gn.p(.5,"Menyiapkan cahaya");let t=Is("ctx/context.json");try{let f=await _u("P");zi.P=f,us={...f.uniforms},ig({glsl:Pg,uniforms:us})}catch(f){console.warn("GI",f)}await ci(),Dn=await cg(Bi),Dn.grassT=Dn.grass,await Hn.load(),Gn.p(.56,"Membangun gudang"),await ci(),gu($m(Kt),Yt.neu),await ci(),gu(Qm(Kt),Yt.site),gu(Ug(Kt),Yt.eks),Yt.eks.visible=!1,gu(zg(Kt),Yt.neu),ls=new Yl(Kt.items.length),ba.w=Kt.cats.dinding.filter(f=>Kt.items[f].name==="Dinding belakang as G"),ba.c=Kt.cats.clad.filter(f=>Kt.items[f].name==="Cladding belakang as G"),df(be.back);let n=Kt.add({cat:"pintu",opt:"",name:"Daun pintu geser",qty:1,rows:[["Bukaan","6.00 \xD7 5.00 m"],["Gerak","ketuk untuk buka / tutup"]],src:["Tampak Utara","Layout Plan"],c:[23.25,2.5,22],box:[20,0,21.7,26.3,5,22]}),i=Kt.add({cat:"pagar",opt:"",name:"Gerbang geser",qty:1,rows:[["Lebar","10.00 m (2 \xD7 5.00)"],["Gerak","ketuk untuk buka / tutup"]],src:["Layout Plan"],c:[32,1.5,0],box:[27,0,0,37,2.6,.4]}),r=ua({id:1}),a=f=>{let p=new mt;for(let{mat:v,g}of f){let m=new bt(g,Dn[v]);m.castShadow=m.receiveShadow=!0,m.customDepthMaterial=r,m.userData={cat:"dyn",opt:"",mat:Dn[v]},p.add(m)}return p};for(let[f,p]of[["b",22],["a",17]]){let v=new mt,g=a(pd({id:n,handle:1})),m=a(pd({id:n,handle:-1}));g.position.set(20.2,0,p-.15),m.position.set(23.25,0,p-.15);for(let w of[g,m]){w.userData.door=f;for(let M of w.children)M.userData.door=f}let _=new mt;_.add(g,m),v.add(_),Yt.dyn.add(g,m),cs[f]={_a:g,_b:m,set visible(w){g.visible=m.visible=!!w},get visible(){return g.visible},position:{set x(w){g.position.x=20.2+w,m.position.x=23.25+w}}}}hs=new mt;let o=a(gd(i)),c=a(gd(i));o.position.z=.36,c.position.z=.28,o.userData.door=c.userData.door="g",hs.add(o,c),rn.add(hs),hs.children.forEach(f=>f.children.forEach(p=>gr.push(Object.assign(p,{userData:{...p.userData,gate:1}})))),Gn.p(.6,"Membangun kawasan"),await ci(),ko=Tg(t,Dn),rn.add(ko.root),wM(),mM(),an=new lu(Bi),rn.add(an.root),kt=new hu(Bi),rn.add(kt.root),ps=Rg(),rn.add(ps),ui=Dg({S:be,rig:_t,cam:tn,reg:Kt,CATS:Ni,SITECATS:md,SEC:gf,setSection:Hg,setOpt:Wg,setCtx:qg,setHour:ff,setSeason:Xg,setMode:Zg,setExplode:xf,setStage:Qg,focusCat:e0,stats:_M,pick:Yg,select:Jg,doorsAPI:$g,applyVis:Vn,props:kt,post:zt,U:Fe,P:Mt,touch:i0,tourTick:AM,canvas:Uo,veg:an,RENOV:hf,RMIN:uf,setBack:df}),_t.setPose([118,62,-84],[26,3,34],38),ks.get("h")&&(be.hour=+ks.get("h")),ff(be.hour),Vn(),Gn.p(.64,"Memuat material"),await Dn._wait;let l=new Set;for(let f in Dn){let p=Dn[f]?.userData?.tx;if(p)for(let v of p)l.add(v)}let u=0;for(let f of l)f.image&&Bt.initTexture(f),Gn.p(.64+.08*++u/l.size),await ci();_t.update(0),rn.updateMatrixWorld(!0),await wu([rn],!1,.72,.95,"Menyiapkan material"),Gn.p(.96,"Merender"),await ci();let h={S:be,R3:Bt,scene:rn,cam:tn,rig:_t,post:zt,sky:Hn,veg:an,props:kt,reg:Kt,U:Fe,ui,M:Dn,meshes:gr,ids:ls,world:li,frame:vu,setHour:ff,setSection:Hg,setOpt:Wg,setCtx:qg,setSeason:Xg,setMode:Zg,setExplode:xf,setStage:Qg,focusCat:e0,select:Jg,pick:Yg,applyVis:Vn,GIset:zi,SEC:gf,resize:Ns,step:vf,doorsAPI:$g,hero:()=>Wt,RENOV:hf,RMIN:uf,needE:s0,G:Yt,setBack:df,pause(f){f?mr=2:mr===2&&(mr=0,fr=performance.now(),Ns(),requestAnimationFrame(Eu))},setDpr(f){Yn=f,Ns()},wet(f){xa=f,Fe.uWet.value=Fe.uRain.value=Hn.rain=f,Hn.update(!0),zo(),Fe.uDry.value=1-f}};if(vf(.016),vu(.016),await ci(),vu(.016),await ci(),Gn.p(.98),s){await n0(),await mf(),await yu(),window.KIG=h,window.READY=1;return}let d=(async()=>{for(let f of pr>1?[]:pr?[mf]:[n0,mf])try{await f()}catch(p){console.warn(p)}h.full=!0})();Gn.wait(d),window.KIG=h,Gn.onexit(()=>{fr=Mf=performance.now(),ui.start(),requestAnimationFrame(Eu),setTimeout(()=>No.set("kig-boot",0),9e3)}),Gn.ready(),d.then(()=>{fs||yu(),setTimeout(()=>wu([rn],!0).catch(()=>{}),6e3)})}function AM(){}function vf(s){let e=Fe.uTime.value+=s;if(li.tick(),vM(s),_t.minY=be.sec?-40:.45,_t.maxPol=be.sec||be.explode>.01||be.focus&&va.has(be.focus)?2.2:1.54,ui&&ui.tour(s),_t.update(s),an.orbit=be.mode==="orbit"?_t.tgt:null,Hn.sun.shadow.camera.far=_t.mode==="orbit"?Math.min(520,Math.max(46,_t.r*2.1+20)):120,an.update(tn.position),Wt&&be.mode==="tp")if(Wt.o.position.copy(_t.pos),Wt.o.rotation.y=_t.heading,Wt.o.visible=_t.boomS>.75,Wt.busy>0&&_t.speed<.3)Wt.busy-=s;else{Wt.busy=0;let u=_t.speed;u>2.6?Wt.play("run",.2,u/3.08):u>.2?Wt.play("walk",.2,u/1.4):Wt.play("idle",.25)}for(let u of kt.mix)u.o.visible&&u.mx.update(s);if(_a.dyn){for(let d of kt.walk)d.path.step(s,d.o);let u=kt.fork;u&&(u.path.step(s,u.o,3),u.o.traverse(d=>{d.name.startsWith("wheel")&&(d.rotation.x+=s*u.path.s/.33)}));let h=kt.truck;if(h){let f=e*7.5%520-110;h.position.set(f,-.076,-18.2+(f+106)*.0487-1.6+(f>29?-(f-29)*.034:0)),h.rotation.y=Math.PI/2-(f>29?.015:.049),h.traverse(p=>{p.name.startsWith("wheel")&&(p.rotation.x+=s*7.5/.5)})}kt.ctxG.visible=ko.root.visible}{let u=be.mode==="orbit"&&_t.r>58&&!be.sec&&be.vis.atap&&be.vis.dinding&&!be.spec;kt.in.visible=!!be.vis.isi&&be.explode<.01&&be.stage>1.5&&!(be.focus&&va.has(be.focus))&&!u}kt.fl&&(kt.fl.P.visible=be.opt==="P",kt.fl.D.visible=be.opt==="D");let t=Fe.uWet.value;if(Math.abs(t-xa)>.002){let u=Math.sign(xa-t)*Math.min(Math.abs(xa-t),s/2.6);Fe.uWet.value+=u,Hn.rain=Fe.uWet.value,Fe.uRain.value=xa?Math.max(0,(Fe.uWet.value-.25)/.75):Math.max(0,Fe.uWet.value-.4),Fe.uDry.value=1-Fe.uWet.value,Hn.update(!0),zo()}ps.visible=Fe.uRain.value>.02&&!Fe.uMaket.value,Fe.uWind.value=.45+Fe.uRain.value*.9;let n=Hn.expo,i=Td(tn.position,be.opt,be.stage<.6)&&!be.sec&&be.vis.atap,r=Fe.uNight.value,a=.4;zt.f.uMid.value=a+(.15-a)*r*(i?0:1);let o=a/Math.max(n.mid,1e-4);{let u=Hn.s?Hn.s.el:40,h=Math.min(1,Math.max(0,(15-u)/11)),d=Math.min(1,r*1.6),f=Math.pow(o*.55*(1-.68*h),1-d)*Math.pow(.16,d),p=Math.pow(o*(i?16:2.3),1-d)*Math.pow(3.6,d),v=zt.snap>0||!s?1:1-Math.exp(-s*2.6);zt.f.uLo.value=f,zt.f.uHi.value=Math.exp(Math.log(zt.f.uHi.value)*(1-v)+Math.log(p)*v)}Fe.uCapK.value=n.mid*4.2*(i?.3:1)+r*.045;let c=be.sec&&be.sec!=="dn"?1.12:be.spec&&!Fe.uMaket.value?.68:1-Fe.uRain.value*.3*(1-r);zt.f.uEv.value+=(c-zt.f.uEv.value)*Math.min(1,s*4+(window.READY?1:0));let l=be.sec?.72:1;us&&(us.uGiStrength.value=l)}var Io=new qt(4,4,{type:Ln,generateMipmaps:!0,minFilter:Mn,samples:0}),zn=new Zt,Do=new Xn,os=new tt,Fo=new tt;function RM(){let s=Td(tn.position,be.opt,be.stage<.6),e=!be.sec&&!Fe.uMaket.value&&tn.position.y>.1&&Bi!=="low"&&(Fe.uWet.value>.04||Bi==="high"&&s&&be.mode!=="orbit");if(Fe.uRefl.value=e?1:0,!e)return;let t=Math.max(8,zt.w>>1),n=Math.max(8,zt.h>>1);(Io.width!==t||Io.height!==n)&&Io.setSize(t,n);let i=-.03,r=tn.position,a=new q(0,0,-1).applyQuaternion(tn.quaternion),o=new q(0,1,0).applyQuaternion(tn.quaternion);zn.position.set(r.x,2*i-r.y,r.z),zn.up.set(-o.x,o.y,-o.z);let c=new q(r.x+a.x,2*i-(r.y+a.y),r.z+a.z);zn.lookAt(c),zn.far=tn.far,zn.near=tn.near,zn.updateMatrixWorld(),zn.projectionMatrix.copy(tn.projectionMatrix),Fe.uReflM.value.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(zn.projectionMatrix).multiply(zn.matrixWorldInverse),Do.setFromNormalAndCoplanarPoint(new q(0,1,0),new q(0,i,0)).applyMatrix4(zn.matrixWorldInverse),os.set(Do.normal.x,Do.normal.y,Do.normal.z,Do.constant);let u=zn.projectionMatrix.elements;Fo.x=(Math.sign(os.x)+u[8])/u[0],Fo.y=(Math.sign(os.y)+u[9])/u[5],Fo.z=-1,Fo.w=(1+u[10])/u[14],os.multiplyScalar(2/os.dot(Fo)),u[2]=os.x,u[6]=os.y,u[10]=os.z+1-.003,u[14]=os.w,zn.projectionMatrixInverse.copy(zn.projectionMatrix).invert();let h=ps.visible,d=Wt&&Wt.o.visible;ps.visible=!1,Fe.uRefl.value=0;let f=Fe.tRefl.value;Fe.tRefl.value=null;let p=Bt.shadowMap.autoUpdate;Bt.shadowMap.autoUpdate=!1,Bt.setRenderTarget(Io),Bt.clear(),Bt.render(rn,zn),Bt.setRenderTarget(null),Bt.shadowMap.autoUpdate=p,ps.visible=h,Fe.tRefl.value=Io.texture,Fe.uRefl.value=1}function vu(s,e){Bt.info.reset(),RM(),ui&&ui.pins(),zt.render(rn,tn,s,e)}function Eu(s){if(mr)return;requestAnimationFrame(Eu);let e=Math.min(.05,(s-fr)/1e3);if(document.hidden){fr=s;return}let t=s-fr;fr=s,vf(e),vu(e),hr+=(1e3/Math.max(t,1)-hr)*.04,pf+=e,pf>2.5&&s-Mf>6e3&&(pf=0,hr<27&&Yn>.72?(Yn=Math.max(.7,Yn*.84),ga=1,Ns()):hr<24&&xu<3?(xu++,ga=1,xu===1?(an.tier=an.tier==="high"?"med":"low",an.last.set(1e9,0,0)):xu===2?zt.setAO(!1):_f(1024)):hr>55&&Yn<Math.min(devicePixelRatio,Su)-.05&&ga<3?(Yn=Math.min(Yn*1.1,devicePixelRatio,Su),Ns()):fs&&!pr&&!ga&&hr>57&&ma<2&&KIG.full?(ma++,ma===1?zt.setAO(!0):_f(2048)):fs&&ma&&hr<40&&(ga=1,zt.setAO(!1),ma=2))}function _f(s){let e=Hn.sun.shadow;e.mapSize.set(s,s),e.map?.dispose(),e.map=null}var mr=0;Uo.addEventListener("webglcontextlost",s=>{if(s.preventDefault(),mr=1,No.set("kig-boot",1),!window.KIG){window.LDR&&LDR.fail("Memori grafis perangkat ini penuh. Tutup aplikasi lain, lalu muat ulang. Model akan memakai versi paling ringan.","konteks WebGL hilang");return}setTimeout(()=>{if(mr){let e=document.createElement("div");e.className="lost glass",e.innerHTML='<p>Memori grafis perangkat penuh.</p><button class="chip on">Muat ulang versi ringan</button>',e.querySelector("button").onclick=()=>location.reload(),document.body.append(e)}},3500)});Uo.addEventListener("webglcontextrestored",()=>{document.querySelector(".lost")?.remove(),window.KIG&&(ga=3,ma=2,Yn=Math.min(Yn,.9),zt.samples=0,zt.w=0,zt.aoOn=!1,Hn.pm=new Ps(Bt),_f(1024),Ns(),Hn.update(!0),mr=0,fr=performance.now(),requestAnimationFrame(Eu))});TM().catch(s=>{console.error(s),Gn.fail&&Gn.fail("Ada berkas yang gagal dimuat. Cek koneksi lalu muat ulang.",s.message)});export{be as S,Vn as applyVis,$g as doorsAPI,e0 as focusCat,vu as frame,Yg as pick,Jg as select,df as setBack,qg as setCtx,xf as setExplode,ff as setHour,Zg as setMode,Wg as setOpt,Xg as setSeason,Hg as setSection,Qg as setStage,_M as stats,vf as step};
/*! Bundled license information:

three/build/three.core.js:
three/build/three.module.js:
  (**
   * @license
   * Copyright 2010-2026 Three.js Authors
   * SPDX-License-Identifier: MIT
   *)
*/
