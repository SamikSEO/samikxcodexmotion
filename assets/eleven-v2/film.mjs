import {GLTFLoader} from './modules/GLTFLoader.mjs'
let focusDistance=1
import * as T from './three.mjs'
import {caps,lip} from './audio-data.mjs'
const $=id=>document.getElementById(id), PI=Math.PI, {sin,cos,pow,sqrt,abs,max,min,exp}=Math
const W=+(new URLSearchParams(location.search).get('size')||540),H=Math.round(W*16/9)
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true,alpha:false})
R.setSize(W,H,false); R.outputColorSpace=T.SRGBColorSpace
const out=$('movie'),ctx=out.getContext('2d',{alpha:false});out.width=W;out.height=H
const C=new T.PerspectiveCamera(38,9/16,.01,100)
const clip=x=>min(1,max(0,x)),mix=(a,b,w)=>a+(b-a)*w, S=(a,b,t)=>{const u=clip((t-a)/(b-a));return u*u*(3-2*u)}
const ga=(x,w)=>exp(-(x*x)/(w*w)),V=(x,y,z)=>new T.Vector3(x,y,z)
let seed=715
function rnd(){seed=seed*16807%2147483647;return seed/2147483647}
function place(p,o,x=0,y=0,z=0){p.add(o);o.position.set(x,y,z);return o}
const group=(p,...a)=>place(p,new T.Group(),...a)
function canvas(w,h,fn){
 let el=document.createElement('canvas');el.width=w;el.height=h;let c=el.getContext('2d');fn?.(c,w,h)
 let tex=new T.CanvasTexture(el);tex.colorSpace=T.SRGBColorSpace;tex.anisotropy=4;tex.ctx=c;return tex
}
function txt(c,s,x,y,font,col,align='center'){c.textAlign=align;c.fillStyle=col;c.font=font;c.fillText(s,x,y)}
function grit(c,w,h,n=18000){
 for(let i=0;i<n;i++){c.fillStyle=rnd()>.52?'#fdddbe21':'#140d2819';c.fillRect(rnd()*w,rnd()*h,rnd()*3+.4,rnd()*1.5+.3)}
}
const basic=(col,opts={})=>new T.MeshBasicMaterial({color:col,...opts})
const lit=(col,opts={})=>new T.MeshStandardMaterial({color:col,roughness:.62,...opts})
const poster=(tex,opts={})=>basic(0xffffff,{map:tex,...opts})
const memo=new Map()
function material(m){if(m?.isMaterial)return m;if(!memo.has(m))memo.set(m,lit(m));return memo.get(m)}
const cube=new T.BoxGeometry(),ball=new T.SphereGeometry(1,28,18),flat=new T.PlaneGeometry(),tube=new T.CylinderGeometry(1,1,1,40)
function mesh(p,geo,m,x,y,z,a=1,b=1,d=1){let o=place(p,new T.Mesh(geo,material(m)),x,y,z);o.scale.set(a,b,d);return o}
const box=(p,x,y,z,w,h,d,m)=>mesh(p,cube,m,x,y,z,w,h,d)
const egg=(p,x,y,z,w,h,d,m)=>mesh(p,ball,m,x,y,z,w,h,d)
const plane=(p,x,y,z,w,h,m)=>mesh(p,flat,m,x,y,z,w,h)
const cylinder=(p,x,y,z,r,h,m)=>mesh(p,tube,m,x,y,z,r,h,r)
const disc=(p,x,y,z,r,h,m)=>{let o=cylinder(p,x,y,z,r,h,m);o.rotation.x=PI/2;return o}
const torus=(p,x,y,z,r,d,m)=>mesh(p,new T.TorusGeometry(r,d,8,56),m,x,y,z)
function bevel(p,x,y,z,w,h,d,r,m){
 let a=w/2-r*.25,b=h/2-r*.25,sp=new T.Shape()
 sp.moveTo(-a+r,-b);sp.lineTo(a-r,-b);sp.quadraticCurveTo(a,-b,a,-b+r);sp.lineTo(a,b-r);sp.quadraticCurveTo(a,b,a-r,b);sp.lineTo(-a+r,b);sp.quadraticCurveTo(-a,b,-a,b-r);sp.lineTo(-a,-b+r);sp.quadraticCurveTo(-a,-b,-a+r,-b)
 let t=min(d*.28,r*.24),g=new T.ExtrudeGeometry(sp,{depth:d-2*t,bevelThickness:t,bevelSize:r*.24,bevelSegments:3,curveSegments:6});g.center()
 return mesh(p,g,m,x,y,z)
}
function curve(p,pts,r,m){return mesh(p,new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(a=>V(...a))),max(6,pts.length*3),r,6,false),m,0,0,0)}
const brass=lit(0xf8bb63,{metalness:.56,roughness:.35}),dark=lit(0x22192a),gold=basic(0xffce76),cream=basic(0xfff1b4),ink=basic(0x241426)
const bloom=canvas(128,128,c=>{let g=c.createRadialGradient(64,64,0,64,64,64);['#ffffffff','#ffffff73','#ffffff20','#ffffff00'].forEach((v,i)=>g.addColorStop([0,.13,.46,1][i],v));c.fillStyle=g;c.fillRect(0,0,128,128)})
function halo(p,x,y,z,r,col,opacity=.55){
 let o=place(p,new T.Sprite(new T.SpriteMaterial({map:bloom,color:col,transparent:true,opacity,depthWrite:false,blending:T.AdditiveBlending})),x,y,z);o.scale.set(r,r,1);return o
}
function world(bg=0x170f22){
 let s=new T.Scene();s.background=new T.Color(bg)
 s.hemi=place(s,new T.HemisphereLight(0xffead9,0xa789b1,1.26))
 s.sun=place(s,new T.DirectionalLight(0xffd2ab,2.45),3,5,4)
 s.side=place(s,new T.DirectionalLight(0x81aaff,1.6),-4,2,-1)
 return s
}
function aim(x,y,z,tx,ty,tz,vf=38,roll=0){C.position.set(x,y,z);C.lookAt(tx,ty,tz);focusDistance=C.position.distanceTo(V(tx,ty,tz));C.rotateZ(roll);C.fov=vf;C.updateProjectionMatrix()}
function toon(col){
 let m=new T.ShaderMaterial({uniforms:{base:{value:new T.Color(col)},dim:{value:0}},vertexShader:'varying vec3 N; varying vec3 eye; void main(){vec4 v=modelViewMatrix*vec4(position,1.);N=normalize(normalMatrix*normal);eye=-v.xyz;gl_Position=projectionMatrix*v;}',fragmentShader:`
 uniform vec3 base; uniform float dim; varying vec3 N; varying vec3 eye;
 void main(){vec3 n=normalize(N);float q=dot(n,normalize(vec3(.65,.8,.6))); if(!gl_FrontFacing)n=-n;float rim=dot(n,normalize(eye));
 vec3 c=base*mix(vec3(.41,.43,.65),vec3(1.,.96,.92),smoothstep(.07,.115,q));
 c=mix(c,vec3(.82,.35,.17),smoothstep(.68,.98,-n.x)*.46); c=mix(vec3(.016,.007,.025),c,smoothstep(.03,.18,rim));
 gl_FragColor=vec4(c,1.);
 #include <colorspace_fragment>
 }`});return m
}
function profile(p,rows,m){
 let attr=[],uv=[],idx=[],N=44
 rows.forEach(([y,w,d,shift=0],j)=>{for(let i=0;i<=N;i++){let a=2*PI*i/N;attr.push(w*sin(a),y,d*cos(a)+shift);uv.push(i/N,j/(rows.length-1));if(i*j>0){let k=j*(N+1)+i;idx.push(k-N-2,k-N-1,k,k-N-2,k,k-1)}}})
 let g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(attr,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(idx);g.computeVertexNormals();return mesh(p,g,m,0,0,0)
}
function art(c){
 const path=(d,f,s='#311827',w=3)=>{let p=new Path2D(d);if(f){c.fillStyle=f;c.fill(p)}if(s){c.lineWidth=w;c.strokeStyle=s;c.stroke(p)}}
 const line=(d,s,w)=>path(d,null,s,w)
 const ellipse=(x,y,a,b,f,s=null,w=2)=>{c.beginPath();c.ellipse(x,y,a,b,0,0,PI*2);if(f){c.fillStyle=f;c.fill()}if(s){c.lineWidth=w;c.strokeStyle=s;c.stroke()}}
 c.lineCap='round';c.lineJoin='round';return [path,line,ellipse]
}

function paintFace(c,woman,blink,look,up,smile,talk,tear,usher){
 const [P,L,E]=art(c);const skin=usher?'#d27a55':woman?'#ffb68e':'#ee907b',shade=usher?'#9c424d':woman?'#db7565':'#ba5554',dark='#311c2a',light='#ffd298',hair=usher?'#201b2a':woman?'#602632':'#ddd6bb'
 c.fillStyle=skin;c.fillRect(0,0,600,760)
 P('M0 0 H170 Q82 96 113 228 L90 284 L111 348 L84 382 Q99 535 158 529 L172 593 L249 664 Q307 698 402 648 L500 553 L600 378 V760 H0Z',shade,null)
 P('M0 230 Q75 310 67 435 L127 626 L242 728 H0Z','#854056',null)
 P('M395 32 Q530 90 528 277 L489 247 L467 134Z',light,null)
 if(woman){
  P('M0 0H600V446 Q525 354 504 245 Q397 224 362 113 Q301 244 133 266 Q134 340 93 447 L0 502Z',hair,dark,6)
  P('M30 153 Q296 87 352 29 Q286 177 107 206Z','#8e4440',null)
  for(let i=0;i<10;i++)L('M'+(55+i*5)+' '+(186+i*8)+' Q'+(256+i*6)+' '+(178+i*6)+' 362 89','#371b2b',2)
  L('M404 79Q436 182 533 187','#a55a45',8)
 }else{
  P('M0 42 Q73 152 152 126 Q104 154 79 146 Q117 225 87 286 L90 390 L35 416 L0 312Z',hair)
  P('M600 78 Q562 134 485 123 Q516 167 526 157 Q490 218 525 293 L520 370 L600 350Z',hair)
  for(let a=0;a<3;a++)L('M'+(168+a*16)+' '+(153+a*30)+' Q289 '+(177+a*30)+' '+(436-a*12)+' '+(159+a*29),'#954b45',2.5)
  L('M267 236 Q282 246 282 277 M324 244 L317 263 M339 235 L331 246','#a64a42',3)
  P('M263 610 Q282 642 345 614 Q324 650 287 643Z','#b55751',null)
  for(let i=0;i<156;i++){let x=74+(i*73%460),y=514+(i*17%189);if((x-300)**2/38000+(y-604)**2/10400>1.06||(y>655&&Math.abs(x-300)<80))L('M'+x+' '+y+'l'+(x<300?3:-3)+' 6','#76374696',1.5)}
 }
 for(let s of [-1,1]){
  c.save();c.translate(300,0);c.scale(s,1)
  E(154,428,69,39,woman?'#f78472a6':'#d86c5da5')
  for(let i=0;i<6;i++)L('M'+(126+i*10)+' '+(415+abs(i-3)*3)+'l-7 16','#99404d90',2)
  P('M43 337 Q119 269 200 313 Q228 350 190 384 Q111 416 49 366Z',woman?'#e0816c':'#b95450',null)
  const raise=(woman?3:0)+smile*6+up*9+s*(6+look*8)+tear*12
  c.save();c.translate(0,-raise)
  if(woman)P('M39 292 Q102 230 199 287 Q131 265 87 286 Q48 310 39 292Z','#432334',dark)
  else {
   P('M28 286 Q40 258 91 258 Q134 239 175 269 L203 267 L188 282 L229 306 L193 302 L212 319 Q153 284 98 306 L61 319 L48 308 L25 320Z',hair,dark,4)
   L('M41 293L85 272 M74 292L133 270 M132 280Q173 277 202 303 M43 307 L70 298','#8c6559',3)
  }c.restore()
  let mid=woman?347:348,open=max(.018,(1-blink)*(1-smile*.28)),top=mid-(woman?56:38)*open,bot=mid+(woman?66:51)*open
  let ed='M45 '+(mid+13)+' Q108 '+top+' 190 '+(mid-1)+' Q120 '+bot+' 45 '+(mid+13)+'Z'
  c.save();c.clip(new Path2D(ed));c.fillStyle='#fff0ce';c.fillRect(35,276,185,148)
  let ix=107+s*look*22,iy=354-up*14
  let ir=woman?29:21
  E(ix,iy,ir,ir+3,woman?'#69352a':'#476466',dark,4)
  E(ix,iy-1,ir*.68,ir*.8,'#191528')
  E(ix+s*7,iy-9,6,6,'#fffdf3')
  E(ix-s*5,iy+10,2,2,'#fbce88')
  c.restore()
  L(ed,dark,3.6)
  L('M44 '+(mid+13)+' Q105 '+top+' 190 '+(mid-1)+(woman?'l18 -10':''),dark,woman?7:5)
  if(woman)L('M176 342l17 -15M185 346l17 -13',dark,3)
  L('M61 384 Q122 '+(woman?412:421)+' 177 379','#893743',2.5)
  if(!woman)L('M57 399 Q95 427 133 413 M190 361L217 363M192 370L207 377 M74 490 Q35 501 7 567','#813541',2.8)
  if(tear>0&&s===1){E(129,374,21*tear,4*tear,'#fff2c9');E(147,377+64*tear**4,6*tear,10*tear,'#ffe8bfbb','#a15956',1.4)}
  c.restore()
 }
 if(!woman){
  P('M280 321 Q259 366 250 408 Q207 432 236 471 Q281 511 342 482 L359 460 Q310 429 312 399Z','#bd5650',null)
  P('M284 310 Q277 377 259 419 Q195 476 283 481 Q333 492 349 456 L331 409 L325 355', '#ea8067',null)
  L('M281 316 Q276 374 255 416 C217 443 218 479 274 481 M331 392 Q336 428 352 434 Q371 462 333 472 M324 475 Q301 466 289 481',dark,3.5)
  E(308,441,34,17,'#fa9f78');E(317,438,14,5,'#ffcf93')
  L('M258 491 Q202 500 186 565 M350 481 Q397 503 415 563','#8c3442',3)
 }else{
  P('M295 344 Q285 405 258 438 Q266 459 307 459 L332 436Z','#df7461',null)
  L('M285 391 Q279 418 265 434 Q276 456 304 451 M315 447 Q327 439 333 446',dark,3)
  E(298,426,13,5,'#ffdaa8')
 }
 if(usher){
  for(let j=0;j<17;j++)E(173+j*16,403+(j*19)%39,2.4,2.9,'#9d4441')
  E(201,477,5,5,'#452432')
 }else if(!woman){
  L('M88 438L126 491L164 510 M453 488L493 459L507 431 M207 662L258 689L334 683','#803349',3)
  for(let a=0;a<32;a++){let x=164+9*a;L('M'+x+' '+(636-abs(x-300)*.29+(a*17)%32)+'l4 7','#643344b5',2)}
 }
 let my=woman?533:584,corner=my+10-(woman?41:51)*smile,hw=woman?78+14*smile-18*talk:107,opening=talk*58+smile*19
 c.save();c.translate(300,my)
 if(woman)P('M-78 0 Q-36 -30 -3 -16 Q23 -27 80 -5 Q20 '+(58+opening)+' -78 0','#b03646',null)
 const edge=corner-my
 if(!woman)c.translate(0,4);let mp='M-'+hw+' '+edge+' Q-2 '+(-3-opening*.32)+' '+hw+' '+edge+' Q0 '+(opening*1.95+6)+' -'+hw+' '+edge+'Z'
 P(mp,'#4a1726',dark,4)
 c.save();c.clip(new Path2D(mp));if(opening>4)P('M-94 -45H90V'+(edge+1)+'Q0 '+(5+opening*.21)+' -94 '+(edge+1)+'Z','#fff0d3',null)
 if(talk>.3)E(0,opening,44,opening*.31,'#df6b69')
 c.restore()
 if(!woman){
  c.translate(0,-29-smile*9);P('M-8 -69 C-73 -89 -89 -29 -142 -28 Q-144 11 -117 13 L-120 23 L-84 15 L-87 24 Q-31 7 0 -25 Q40 6 86 17 L88 9 L122 18 L118 6 Q151 12 151 -28 Q110 -16 85 -48 Q43 -87 2 -70Z',hair,dark,4)
  for(let s of [-1,1]){c.save();c.scale(s,1);L('M13 -60 Q35 -21 88 -9 M25 -63 Q72 -21 113 -21 M10 -40 Q41 -7 58 -7 M65 -39 L101 -9 M123 -15l8 9','#98695c',2.6);c.restore()}
 }else L('M-24 46 Q0 51 24 45','#ba5e50',3)
 c.restore()
}
function head(p,female=false,usher=false){
 const root=group(p), tex=canvas(600,760), col=female?0xffb489:0xec946c,clr=toon(col),hair=toon(usher?0x201d30:female?0x582334:0xe1d9c6)
 const pos=[],uv=[],idx=[],M=96,N=66
 for(let j=0;j<=N;j++){
  let t=j/N,y=760*t,a=sqrt(max(.0002,1-(2*t-1)**2)),w=(female?.264:.277)*a*(1-(female?.16:.058)*S(.58,.88,t)),d=.262*a;w*=1+(female?.017:.117)*ga(t-.812,.126)
  for(let i=0;i<=M;i++){
   let k=2*PI*(i/M-.5),x=w*sin(k),z=d*cos(k),px=x/.001+300
   if(z>0){
    z+=.012*ga(y-264,65)-.017*ga(y-353,35)+.022*ga(y-460,58)+.074*ga(y-639,105)
    z+=(female?.61:1)*(.049*ga(px-300,38)*ga(y-383,86)+.077*ga(px-300,62)*ga(y-444,31))
   }
   pos.push(x,.38-.76*t,z);uv.push(cos(k)<0?.005:clip(px/600),1-t)
   let b=j*(M+1)+i;if(i*j)idx.push(b-M-2,b-1,b,b-M-2,b,b-M-1)
  }
 }
 let g=new T.BufferGeometry()
 g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(idx);g.computeVertexNormals()
 const mat=new T.MeshLambertMaterial({map:tex,emissive:0x603738,emissiveIntensity:.31})
 mesh(root,g,mat,0,0,0)
 const outline=mesh(root,g,basic(0x251522,{side:T.BackSide}),0,0,-.002,1.019,1.013,1.018)
 for(let s of [-1,1]){
  const ear=group(root,s*.272,-.022,.012)
  ear.rotation.z=-s*.21
  egg(ear,0,0,0,.062,.106,.046,clr);egg(ear,.005*s,.004,.031,.043,.075,.016,toon(female?0xd8705e:0xb5564f))
  curve(ear,[[s*.022,.034,.052],[-s*.013,.035,.053],[-s*.018,.003,.05],[s*.008,-.009,.048],[0,-.035,.043]],.003,ink)
  if(female){egg(ear,0,-.081,.046,.025,.025,.02,brass);torus(ear,0,-.119,.047,.036,.006,brass)}
  if(!female){
   for(let j=0;j<4;j++){let plume=egg(root,s*(.254-j*.005),.096+j*.025,-.046,.054,.115,.112,hair);plume.rotation.z=s*(.18+j*.15)}
   for(let j=0;j<6;j++)curve(root,[[s*.272,.08+j*.01,.05],[s*(.293+j*.002),.15+j*.008,.017],[s*.286,.184+j*.009,-.034]],.0015,ink)
  }else{
   egg(root,s*.227,.155,-.02,.114,.228,.21,hair).rotation.z=s*.27
   egg(root,s*.232,-.069,-.135,.109,.248,.15,hair)
  }
 }
 if(female){
  egg(root,-.02,.209,-.092,.33,.243,.29,hair)
  egg(root,-.134,.298,.097,.211,.122,.142,hair).rotation.z=.35
  egg(root,.155,.297,.046,.154,.118,.187,hair).rotation.z=-.47
  egg(root,.01,.153,-.32,.199,.196,.19,hair)
  for(let j=0;j<6;j++)curve(root,[[-.31,.27-j*.012,.142],[-.14,.336-j*.012,.24],[.047,.39-j*.006,.141]],.0025,basic(0x8b4843))
 }else{
  for(let i=0;i<5;i++)curve(root,[[-.195,.257-i*.007,.02],[-.14,.333-i*.003,.054+i*.005],[-.04,.377+i*.002,.039],[.06,.362-i*.002,.053]],.004,hair)
 }
 let previous=''
 const jaw=g.attributes.position,rest=jaw.array.slice();root.act=(bl=0,l=0,u=0,s=0,m=0,t=0)=>{
  let v=[bl,l,u,s,m,t].map(a=>Math.round(a*40)/40)
  if(v.join()!==previous){for(let j=42;j<=N;j++)for(let i=0;i<=M;i++){
    const k=(j*(M+1)+i)*3;let amount=S(.593,.905,j/N)*m
    jaw.array[k+1]=rest[k+1]-.049*amount;jaw.array[k+2]=rest[k+2]-.016*amount
   }
   jaw.needsUpdate=true;paintFace(tex.ctx,female,...v,usher);tex.needsUpdate=true;previous=v.join()}
 };root.act()
 return root
}

function actor(p,f=false,usher=false){
 let a=group(p),coat=toon(usher?0x971d41:f?0x186859:0x456652),fold=toon(usher?0xd04447:f?0x329379:0x689272)
 let body=group(a),h=head(a,f,usher)
 let knit=toon(f?0xffdeb1:0xda794c)
 profile(body,[[-1.59,.664,.439],[-1.15,.653,.372],[-.76,.675,.333],[-.645,.642,.303],[-.552,.533,.254],[-.46,.282,.19],[-.445,.147,.173]],coat)
 cylinder(body,0,-.404,0,.151,.33,toon(f?0xf19674:0xc56750));cylinder(body,0,-.326,0,.152,.152,toon(f?0xb35b54:0x89404a))
 profile(body,[[-1.43,.028,.024,.409],[-1.1,.164,.058,.347],[-.78,.21,.115,.259],[-.56,.235,.227,.068],[-.43,.189,.187,.03]],knit)
 function panel(ps,mat){
  let g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(ps.flat(),3));let ix=[]
  for(let i=1;i<ps.length-1;i++)ix.push(0,i,i+1);g.setIndex(ix);g.computeVertexNormals();mat.side=T.DoubleSide
  mesh(body,g,mat,0,0,0);curve(body,[...ps,ps[0]].map(([x,y,z])=>[x,y,z+.004]),.005,ink)
 }
 for(let s of [-1,1]){
  let arm=group(body,s*.598,-.759,0)
  egg(arm,0,-.305,.058,.204,.493,.243,coat).rotation.z=s*.11
  for(let i=0;i<3;i++)curve(arm,[[-.123,-.404-i*.148,.239],[.026,-.49-i*.11,.30],[.103,-.467-i*.121,.257]],.004,ink)
  const shape=pts=>pts.map(([x,y,z])=>[s*x,y,z])
  panel(shape([[.052,-1.37,.417],[.397,-.769,.328],[.297,-.711,.334],[.417,-.577,.256],[.183,-.41,.207],[.127,-.789,.387]]),fold)
  panel(shape([[.135,-.768,.394],[.181,-.412,.186],[.361,-.456,.21],[.392,-.627,.322]]),coat)
  curve(body,shape([[.239,-.895,.382],[.155,-1.075,.404],[.104,-1.234,.41]]),.004,ink)
  for(let j=0;j<4;j++)curve(body,shape([[.472+j*.032,-.676,.268],[.493+j*.03,-.718,.276]]),.0028,ink)
 }
 if(!f){let neck=torus(body,0,-.431,.037,.189,.028,toon(0x914b39));neck.rotation.x=1.34;for(let j=0;j<3;j++)curve(body,[[-.142,-.471-j*.009,.193],[0,-.517-j*.009,.267],[.139,-.469-j*.009,.195]],.0023,ink)}if(f){disc(body,0,-.555,.327,.086,.021,brass);disc(body,0,-.555,.345,.062,.022,cream)}
 else for(let i=0;i<3;i++){disc(body,.041,-1.32-i*.214,.43,.036,.027,brass);disc(body,.041,-1.32-i*.214,.452,.026,.022,dark)}
 h.position.y=-.031;a.head=h;a.chest=body;return a
}
const hall=world(0x27162d),tom=actor(hall)
const fabric=canvas(256,256,(c,w,h)=>{c.fillStyle='#fff4ed';c.fillRect(0,0,w,h);grit(c,w,h,25000)})
const velvet=lit(0x922137,{map:fabric,roughness:.91}),wine=lit(0x590f22,{map:fabric}),seam=lit(0xcd4939)
const number=canvas(140,76,c=>{c.fillStyle='#e9ae60';c.fillRect(0,0,140,76);c.lineWidth=3;c.strokeStyle='#734523';c.strokeRect(6,6,128,64);txt(c,'F 6',70,57,'bold 50px Georgia','#46261e');grit(c,140,76,1600)})
const goldTag=lit(0xffedbc,{map:number,roughness:.29,metalness:.22})
const seat=group(hall)
let base=group(seat,0,-.805,-.57);base.rotation.x=-.12
bevel(base,0,0,0,1.645,1.87,.24,.22,wine)
bevel(base,0,.018,.111,1.537,1.755,.225,.196,velvet)
for(let j=-2;j<3;j++)bevel(base,j*.272,-.028,.218,.26,1.47,.098,.107,velvet)
bevel(base,0,.89,.043,1.624,.337,.334,.168,velvet)
const pad=group(seat,0,-1.73,-.226)
bevel(pad,0,0,.579,1.515,1.234,.268,.141,velvet).rotation.x=-PI/2
for(let s of [-1,1]){
 box(seat,s*.82,-1.877,.285,.137,1.08,.641,dark)
 bevel(seat,s*.815,-1.324,.283,.202,1.13,.132,.088,wine).rotation.x=PI/2
 disc(seat,s*.817,-1.542,.62,.065,.02,brass)
 box(seat,s*.82,-1.347,.282,.194,.024,1.084,brass)
}
bevel(base,0,.889,.224,.32,.17,.027,.032,brass)
plane(base,0,.888,.24,.291,.15,goldTag)
const rows=[]
for(let j=0;j<=4;j++){
 for(let k=-3;k<=3;k++){
  if(!k&&!j)continue
  let other=seat.clone();other.position.set(1.733*k+(j%2)*.855,.544*j,-2.44*j)
  other.children[0].children.at(-1).material=lit(0xf8d696,{map:canvas(140,76,c=>{c.fillStyle='#be8443';c.fillRect(0,0,140,76);txt(c,String.fromCharCode(70+j)+' '+(6+k),70,55,'bold 48px Georgia','#452328')})});rows.push(other);hall.add(other)
 }
}
box(hall,0,-2.55,-3,26,.26,23,dark)
const wallTex=canvas(1024,512,(c,w,h)=>{
 c.fillStyle='#462237';c.fillRect(0,0,w,h)
 for(let k=0;k<16;k++){
  let g=c.createLinearGradient(k*64,0,k*64+64,0);g.addColorStop(0,'#200f22');g.addColorStop(.57,'#773147');g.addColorStop(1,'#39162c');c.fillStyle=g;c.fillRect(k*64,0,64,h)
  c.fillStyle='#c67a453f';c.fillRect(k*64+6,0,2,h)
 }grit(c,w,h)
})
plane(hall,0,2,-12,28,14,poster(wallTex))
box(hall,0,3.72,-11.35,27,3.58,.9,dark)
for(let i of [1.82,1.95,4.85,5.04])box(hall,0,i,-10.78,26,.046,.18,brass)
for(let i=-3;i<=3;i++){
 let x=i*3.69
 if(!i){box(hall,0,3.32,-10.72,2.18,.94,.35,dark);disc(hall,0,3.34,-10.5,.31,.2,brass);disc(hall,0,3.34,-10.34,.234,.18,cream);halo(hall,0,3.34,-10.2,3.6,0xffe6ba)}
 else {box(hall,x,3.5,-10.6,.36,1.55,.23,brass);box(hall,x,3.5,-10.4,.27,1.29,.23,cream);halo(hall,x,3.5,-10.16,3.6,0xff842b)}
}
for(let j=0;j<4;j++){
 let x=(j-1.5)*2.93
 box(hall,x,1.35,-10.42,2.54,.42,.3,dark)
 for(let i=0;i<5;i++)egg(hall,x+(i-2)*.45,1.39,-10.21,.062,.062,.07,gold)
}
const hallLight=place(hall,new T.PointLight(0xff873d,6,7),1.76,2.01,1.1)
const rim=place(hall,new T.DirectionalLight(0xffa652,3.7),-2,2,-4)
const rng=[];for(let i=0;i<400;i++)rng.push((rnd()-.5)*8,rnd()*4-1,rnd()*7-6)
const motes=place(hall,new T.Points(new T.BufferGeometry().setAttribute('position',new T.Float32BufferAttribute(rng,3)),new T.PointsMaterial({color:0xffecb9,size:.009,opacity:.6,transparent:true,depthWrite:false})))
const memory=world(),nell=actor(memory,true)

// Surfaces, architecture and moving practicals
function grain(col1,col2,kind=0){return canvas(512,512,(c,w,h)=>{
 c.fillStyle=col1;c.fillRect(0,0,w,h);c.fillStyle=col2
 for(let i=0;i<4000;i++)c.fillRect(rnd()*w,rnd()*h,kind?rnd()*2:rnd()*172,kind?rnd()*190:rnd()*1.6);grit(c,w,h,32000)
})}
const oak=lit(0xfbbd99,{map:grain('#874436','#18061213',1),roughness:.4})
const black=lit(0x282635,{roughness:.32,metalness:.27})
const deco=canvas(384,768,(c,w,h)=>{c.fillStyle='#452334';c.fillRect(0,0,w,h);c.strokeStyle='#975242';c.lineWidth=3
 for(let j=-1;j<=5;j++)for(let k=-1;k<5;k++)for(let i=0;i<5;i++){
  c.beginPath();c.arc(96*k+(j%2)*48,j*96,42-i*8,PI,2*PI);c.stroke()
 }
 grit(c,w,h)
})
const outside=world(0x181f39)
outside.hemi.intensity=.62;outside.sun.color.set(0x889de4);outside.sun.intensity=1.24
const facade=group(outside)
box(facade,0,3.2,-.8,26,13,1.42,0x66433c)
for(let i=-10;i<=10;i++){box(facade,i*.63,6.05,0,.26,7,.23,0xa1674d);box(facade,i*.63,6.05,.14,.036,7,.06,brass)}
for(let i of [-1,1]){
 for(let j=0;j<4;j++){box(facade,i*(2.6+j*.19),3.65,.35,.09,7.5,.29,brass);box(facade,i*(2.6+j*.19),3.65,.506,.032,6.97,.05,basic(0xfe916d))}
 for(let j=0;j<2;j++){let x=i*(.5+j*1)
 box(facade,x,1.51,.1,.988,3,.15,oak)
 box(facade,x,1.77,.216,.803,2,.12,brass);box(facade,x,1.77,.28,.741,1.93,.02,basic(0xd88e57))
 plane(facade,x,1.77,.297,.74,1.91,poster(canvas(160,400,(c,w,h)=>{let g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#feffcf');g.addColorStop(.5,'#ffb45d');g.addColorStop(1,'#8f3323');c.fillStyle=g;c.fillRect(0,0,w,h);c.fillStyle='#7b23219f';c.fillRect(0,0,28,h);grit(c,w,h)})))
 box(facade,x,1.4,.354,.85,.067,.09,brass)
 }
 for(let k=0;k<2;k++){let x=i*(4.13+1.34*k);box(facade,x,1.6,.23,1.22,2,.13,brass)
 plane(facade,x,1.6,.31,1.105,1.88,poster(canvas(240,420,(c,w,h)=>{
  c.fillStyle=k?'#1a3450':'#9e342d';c.fillRect(0,0,w,h);c.fillStyle='#fbce8a';c.beginPath();c.arc(120,134,79,0,7);c.fill()
  for(let j=0;j<9;j++){c.fillStyle=j%2?'#182339':'#30243c';c.beginPath();c.moveTo(0,310);c.lineTo(40+j*23,123+rnd()*120);c.lineTo(w,320);c.fill()}
  txt(c,k?'LUNA':'WEST',120,361,'bold 54px Georgia','#fcdca3');grit(c,w,h)
 })))}
}
const marquee=group(facade,0,3.83,1.18)
bevel(marquee,0,0,0,7.35,1.31,2.24,.12,0x651829)
const band=canvas(1536,230,(c,w,h)=>{
 c.fillStyle='#ffdf96';c.fillRect(0,0,w,h)
 for(let j=0;j<h;j+=57){c.fillStyle='#b78b54';c.fillRect(0,j,w,2)}
 txt(c,'F I N A L    N I G H T',768,94,'bold 88px Arial','#472539')
 txt(c,'1 9 3 6     •     2 0 2 5',768,195,'bold 66px Arial','#472539');grit(c,w,h)
})
plane(marquee,0,0,1.14,6.94,.93,poster(band))
for(let i of [-1,1]){
 box(marquee,0,.595*i,1.15,7.43,.116,.11,basic(0xff5046))
 box(marquee,0,.595*i,1.22,7.445,.041,.06,cream)
 for(let j=-16;j<=16;j++)egg(marquee,j*.218,i*.739,1.13,.059,.059,.058,cream)
}
for(let j=-6;j<7;j++){egg(marquee,j*.52,-.72,.36,.12,.076,.12,cream);halo(marquee,j*.52,-.79,.37,.81,0xff8933)}
const sign=canvas(1536,428,(c,w,h)=>{
 c.fillStyle='#471923';c.fillRect(0,0,w,h);c.strokeStyle='#f73e2f';c.lineWidth=8;c.strokeRect(11,11,w-22,h-22)
 c.font='bold 306px Georgia';c.textAlign='center';c.shadowColor='#ff3725';c.shadowBlur=40
 for(let a=0;a<3;a++){c.strokeStyle='#ff6950';c.lineWidth=19;c.strokeText('ORIOLE',w/2,316)}
 c.fillStyle='#fff0bc';c.fillText('ORIOLE',w/2,316);grit(c,w,h)
})
plane(marquee,0,1.534,.655,6.39,1.78,poster(sign))
for(let j of [-1,0,1])halo(marquee,j*2,1.42,.75,4,0xff3620,.31)
const floor=plane(outside,0,-.014,3,22,14,lit(0x393148,{roughness:.22}));floor.rotation.x=-PI/2
for(let i=0;i<3;i++)box(facade,0,.045+i*.082,1.01-i*.18,6.8,.092,1.98,0x555062)
let rain=[]
for(let i=0;i<1200;i++){let x=rnd()*17-8.5,y=rnd()*13,z=.75+rnd()*9;rain.push(x,y,z,x-.03,y-.174,z)}
let shower=place(outside,new T.LineSegments(new T.BufferGeometry().setAttribute('position',new T.Float32BufferAttribute(rain,3)),new T.LineBasicMaterial({color:0xe2eeff,transparent:true,opacity:.29})))
const glints=canvas(512,512,(c,w,h)=>{
 for(let i=0;i<14000;i++){let x=rnd()*512,y=rnd()*512;c.fillStyle=i%3?'#ffc47652':'#f0472677';c.globalAlpha=sin(x*PI/w)**3*rnd()*.83;c.fillRect(x,y,3+rnd()*38,.5+rnd()*2)}
})
plane(outside,0,.001,5.63,10,7.1,poster(glints,{transparent:true,depthWrite:false})).rotation.x=-PI/2
place(outside,new T.PointLight(0xff7932,24,8),0,2.96,1.44)
// Ticket machine
const counter=world(0x31192d)
plane(counter,0,0,-.67,5,5,lit(0xd39d83,{map:grain('#a85635','#38150f19')}))
for(let j=-3;j<=3;j++)box(counter,0,j*.42,-.63,5,.009,.004,dark)
const press=group(counter)
bevel(press,0,.45,-.206,1.29,.93,.61,.115,black)
bevel(press,0,.414,.105,1.131,.714,.047,.067,brass)
bevel(press,0,.433,.143,1.064,.591,.054,.048,black)
for(let i=0;i<8;i++)box(press,0,.26+i*.045,.184,.77,.013,.042,brass)
for(let s of [-1,1]){disc(press,.487*s,.199,.174,.031,.043,brass);box(press,.487*s,.199,.198,.042,.006,.008,dark)}
box(press,0,.04,.107,1.06,.147,.087,0x0f0e16)
box(press,0,.101,.204,1.14,.039,.105,brass)
const ticketImg=canvas(840,454,(c,w,h)=>{
 const [P,L,E]=art(c); c.fillStyle='#f2d498';c.fillRect(0,0,w,h);c.fillStyle='#bd3828';c.fillRect(15,14,810,99);c.strokeStyle='#973222';c.lineWidth=6;c.strokeRect(12,11,816,430)
 txt(c,'O R I O L E',420,89,'bold 78px Georgia','#fff1c2')
 txt(c,'FRIDAY  /  8 PM',290,176,'bold 36px Arial','#743226')
 txt(c,'ADMIT ONE',290,257,'bold 72px Georgia','#43222a')
 txt(c,'$8.00',294,359,'bold 92px Georgia','#af3524')
 txt(c,'Nº   0 3 6 2 1',290,413,'bold 28px monospace','#532533')
 c.setLineDash([12,9]);L('M567 115V435','#9c422e',4)
 txt(c,'S E A T',697,172,'bold 32px Arial','#8b392b');txt(c,'F6',695,291,'bold 122px Georgia','#322337')
 E(694,359,46,46,null,'#a64a32',3);grit(c,w,h,52000)
})
const stub=group(counter,0,0,.047)
bevel(stub,0,-.211,0,.836,.448,.007,.012,0xdbc09b)
plane(stub,0,-.211,.006,.84,.454,poster(ticketImg))
const hole=disc(stub,.274,-.343,.011,.033,.004,0x291823)
const punch=group(counter,.274,-.343,.074)
disc(punch,0,0,.234,.044,.465,brass);disc(punch,0,0,.438,.076,.201,black)
box(punch,.171,0,.48,.28,.126,.09,brass)
for(let i=0;i<3;i++)torus(punch,0,0,.31+i*.02,.056,.008,brass)
place(counter,new T.PointLight(0xffad64,1.3,3),-.64,.24,.85)
// Recording studio
const lamp=place(memory,new T.PointLight(0xff9745,5,5),1,.5,.7)
plane(memory,0,0,-2.9,10,7,poster(wallTex))
for(let j=-6;j<=6;j++){
 box(memory,j*.54,0,-2.68,.039,7,.1,brass)
 if(j%2===0){box(memory,j*.54,.36,-2.53,.078,1.54,.09,cream);halo(memory,j*.54,.4,-2.45,1.64,0xff9932)}
}
const mic=group(memory,-.28,-.333,.451)
bevel(mic,0,0,0,.268,.442,.188,.104,brass)
bevel(mic,0,0,.063,.238,.392,.119,.098,black)
for(let j=-5;j<=5;j++)bevel(mic,0,.031*j,.129,.24-.0026*j*j,.013,.027,.005,brass)
box(mic,0,0,.139,.033,.385,.012,brass)
for(let k of [-1,1]){box(mic,k*.16,-.141,0,.03,.307,.044,brass);disc(mic,k*.16,-.04,.01,.031,.07,dark)}
box(mic,0,-.29,0,.345,.03,.045,brass);cylinder(mic,0,-.596,0,.024,.614,black)
mic.rotation.y=-.4

// Aisle door and reverse angle
const exit=world(0x171224);exit.sun.intensity=.48;exit.hemi.intensity=.64
for(let s of [-1,1]){
 plane(exit,s*3.02,1.8,0,3.55,8,poster(deco))
 box(exit,s*1.288,1.02,.097,.23,5.98,.32,oak)
 box(exit,s*1.198,1.02,.254,.035,6,.028,brass)
 for(let i=0;i<3;i++)box(exit,s*2.96,-1.13-i*.24,.07,3.2,.065,.076,brass)
}
box(exit,0,4.525,0,3.22,1.51,.24,oak)
const exitLed=canvas(384,136,(c,w,h)=>{c.fillStyle='#c32626';c.fillRect(0,0,w,h);txt(c,'E X I T',192,104,'bold 103px Arial','#fffbd3')})
plane(exit,0,4.42,.23,1.85,.65,poster(exitLed))
halo(exit,0,4.51,.28,2.81,0xff241d,.87)
const door=group(exit,-1.17,.75,0)
box(door,1.17,0,0,2.34,6.08,.19,0x3b3243)
for(let x of [.22,2.12])box(door,x,0,.11,.038,5.81,.041,brass)
box(door,1.17,-.119,.179,1.956,.142,.14,brass)
disc(door,1.17,1.51,.162,.459,.12,brass)
disc(door,1.17,1.51,.235,.398,.066,basic(0xffd683))
halo(door,1.17,1.51,.299,2,0xffb336,.37)
box(exit,0,-2.364,2,9,.12,19,0x722031)
plane(exit,0,.72,-5,12,11,basic(0xffd581))
const glow=halo(exit,0,1,-3.75,9,0xffc770)
const back=group(exit);back.head=head(back);back.rotation.y=PI
back.head.children[0].material=toon(0xbd6e53)
egg(back.head,0,-.031,-.083,.28,.222,.201,toon(0xcebcaa))
egg(back.head,0,.142,-.022,.252,.204,.174,toon(0xc67655))
for(let j=0;j<11;j++){let x=(j-5)*.041;curve(back.head,[[x,.051,-.26+x*x*2],[x-.03,.009,-.292+x*x*1.46],[x-.026,-.05,-.282+x*x*1.72]],.003,ink)}
const speak=world(0x1a1322)
plane(speak,0,0,-.606,4,6,lit(0xffc29b,{map:deco}))
bevel(speak,0,0,-.217,1.26,1.75,.53,.155,oak)
bevel(speak,0,0,.057,1.142,1.624,.08,.12,brass)
bevel(speak,0,0,.096,1.089,1.578,.095,.091,black)
const cone=disc(speak,0,.083,.148,.45,.053,0x25202b)
torus(speak,0,.083,.179,.432,.018,brass)
for(let j=-13;j<=13;j++)box(speak,0,.083+.03*j,.206,2*sqrt(.425**2-(j*.03)**2),.008,.016,brass)
for(let j=-1;j<=1;j++)box(speak,j*.061,.083,.219,.021,.894,.038,brass)
for(let j=-1;j<=1;j++)box(speak,0,-.57+.045*j,.15,.54-.17*abs(j),.014,.042,brass)
for(let j of [-1,1])for(let k of [-1,1])disc(speak,k*.456,j*.691,.159,.026,.027,brass)
const pa=halo(speak,0,.625,.198,.365,0xffab3c,.75);disc(speak,0,.625,.183,.034,.044,cream)
place(speak,new T.PointLight(0xffb151,2.1,3),.53,.905,.791)
// Mint tin, moving lid, rolling sweet
const lap=world(0x352636)
plane(lap,0,0,-.11,2,2,lit(0x926f53,{map:grain('#675254','#160e2018',1)}))
const tin=group(lap);tin.rotation.z=.24
bevel(tin,0,0,0,.58,.388,.113,.065,brass)
bevel(tin,0,0,.06,.556,.362,.016,.061,lit(0x704335))
for(let i of [-1,1])bevel(tin,i*.174,.195,.062,.104,.027,.032,.013,brass)
let mints=[]
for(let i of [-1,1])mints.push(disc(tin,i*.084,-.076,.087,.056,.044,0xffebc5))
const lid=group(tin,0,.193,.087)
bevel(lid,0,-.192,.013,.591,.396,.06,.066,lit(0xb62b21,{roughness:.3,metalness:.26}))
const peppermint=canvas(588,392,c=>{let [P,L,E]=art(c)
 c.strokeStyle='#ffd690';c.lineWidth=6;c.beginPath();c.roundRect(21,21,546,350, fifty());c.stroke()
 txt(c,'•   ORIGINAL   •',294,95,'bold 31px Georgia','#ffe4a3')
 txt(c,'Mints',294,248,'italic bold 148px Georgia','#fff1bc')
 txt(c,'PEPPERMINT',294,318,'bold 37px Georgia','#ffd890')
 function fifty(){return 50}
})
plane(lid,0,-.192,.049,.583,.39,poster(peppermint,{transparent:true}))
place(lap,new T.PointLight(0xffb56e,.63,1.4),-.23,.32,.54)
// A framed portrait taken before the show
const picture=world()
const pair=group(picture)
let left=actor(pair),right=actor(pair,true)
left.position.set(-.369,.065,0);left.rotation.z=-.151;left.head.rotation.y=.168;left.head.act(.14,.36,.07,.96)
right.position.set(.315,-.111,.3);right.rotation.z=.189;right.head.rotation.y=-.275;right.head.act(.05,-.19,.08,.91)
plane(picture,0,0,-1.11,5,5,poster(wallTex))
for(let j=-6;j<=6;j++){egg(picture,j*.27,.58-.186*cos(j*.45),-.788,.038,.038,.038,cream);halo(picture,j*.27,.58-.186*cos(j*.45),-.72,.38,0xff9045)}
const lobby=world()
plane(lobby,0,0,-.5,6,7,poster(deco))
const framed=group(lobby)
bevel(framed,0,0,-.125,1.966,2.54,.165,.055,oak)
bevel(framed,0,0,-.033,1.846,2.42,.041,.041,brass)
box(framed,0,0,0,1.76,2.35,.035,lit(0xd1b787))
const snap=canvas(800,900,c=>{
 const prev=R.getSize(new T.Vector2())
 R.setSize(800,900,false);C.aspect=8/9
 aim(0,.059,2.891,0,-.24,.15,35)
 R.render(picture,C);c.filter='sepia(.31) contrast(.94)';c.drawImage(R.domElement,0,0);c.filter='none'
 grit(c,800,900,78000)
 let g=c.createLinearGradient(0,0,800,500);g.addColorStop(0,'#ffdf9622');g.addColorStop(.45,'#fff6c900');g.addColorStop(.47,'#ffe8a411');g.addColorStop(1,'#fff5c922');c.fillStyle=g;c.fillRect(0,0,800,900)
 C.aspect=9/16;R.setSize(prev.x,prev.y,false)
})
plane(framed,0,.132,.021,1.566,1.764,poster(snap))
plane(framed,0,-.941,.023,1.494,.281,poster(canvas(900,160,(c,w,h)=>{
 txt(c,'Nell  &  Tom',450,85,'italic bold 94px Georgia','#452228')
 txt(c,'T H E    O R I O L E     •     2 0 1 5',450,146,'bold 28px Georgia','#5c3628')
}),{transparent:true}))
place(lobby,new T.PointLight(0xffb974,3.2,3),.65,1.43,1.03)



// Left hand: the index follows the moving lid. Thumb braces the rim.
const handColor=toon(0xe58e6e)
const knuckle=group(tin,-.46,0,.13)
egg(knuckle,-.014,.006,-.069,.22,.248,.087,handColor)
egg(knuckle,-.066,-.098,-.13,.228,.176,.108,handColor)
const cuff=egg(knuckle,-.295,.052,-.114,.239,.314,.23,toon(0x596850))
const thumb=group(knuckle,.045,-.167,-.032)
thumb.rotation.z=-.4
egg(thumb,.069,0,.011,.127,.079,.064,handColor)
egg(thumb,.171,.005,.02,.092,.061,.057,handColor)
bevel(thumb,.193,.009,.073,.091,.071,.009,.028,toon(0xf7b591))
curve(thumb,[[.14,-.024,.075],[.134,.002,.077],[.141,.031,.07]],.0022,ink)
curve(thumb,[[.119,-.023,.069],[.115,.01,.072],[.121,.034,.065]],.0017,ink)
const touch=group(tin)
function fingerJoint(rad){
 const g=group(tin)
 const cap=egg(g,0,0,0,rad,1,rad,handColor)
 return (a,b)=>{let vec=b.clone().sub(a);g.position.copy(a).lerp(b,.5);g.quaternion.setFromUnitVectors(V(0,1,0),vec.clone().normalize());cap.scale.y=vec.length()*.5+rad*.38}
}
let joints=[fingerJoint(.066),fingerJoint(.054),fingerJoint(.047)]
egg(touch,0,0,0,.073,.05,.046,handColor)
bevel(touch,.018,0,.042,.078,.057,.009,.024,toon(0xffbea5))
curve(touch,[[-.034,-.028,.034],[-.042,0,.044],[-.033,.027,.034]],.0023,ink)
function pressLid(t){
 const q=lid.rotation.x
 let release=S(21.7,22.22,t),lift=1-S(20.55,21.16,t)
 let v=V(-.109-.417*release-.269*lift,.193-.319*cos(q)-.105*sin(q)+.073*lift+.184*release,.087-.319*sin(q)+.105*cos(q)+.084*lift+.102*release)
 touch.position.copy(v);touch.rotation.x=q
 let a=V(-.481,.091,.086),d=V(v.x-.066,v.y+.012,v.z+.003),k=V(-.399,mix(.274,.033,S(21.15,21.68,t)),.282+.103*lift)
 let m=k.clone().lerp(d,.54);m.z+=.059
 joints[0](a,k);joints[1](k,m);joints[2](m,d)
}

const flash=halo(hall,0,3.34,-10.14,10,0xb7cfff,.27)
const night=canvas(96,96,(c,w,h)=>{for(let x=0;x<w;x++)for(let y=0;y<h;y++){c.fillStyle=rnd()<.5?'black':'white';c.fillRect(x,y,1,1)}})
const noise=ctx.createPattern(night.image,'repeat')
let vg=ctx.createRadialGradient(W*.49,H*.44,W*.18,W*.5,H*.48,W*1.01)
vg.addColorStop(0,'#12072500');vg.addColorStop(.57,'#16052010');vg.addColorStop(1,'#090521a4')
const blinks=(t,ts)=>max(...ts.map(a=>ga(t-a,.062)))
// Oriole • rig and look development
const costume=(await new GLTFLoader().loadAsync('./assets/tom.glb')).scene
back.add(costume)
const bones={}
costume.traverse(o=>{if(o.isBone)bones[o.name]=o
 if(o.isSkinnedMesh){o.frustumCulled=false;o.material.roughness=.81}})
const shadowMap=canvas(256,256,c=>{const g=c.createRadialGradient(128,128,0,128,128,127)
g.addColorStop(0,'#100b19e8');g.addColorStop(.5,'#150b2097');g.addColorStop(1,'#13091b00');c.fillStyle=g;c.fillRect(0,0,256,256)})
function shade(p,x,y,z,w,h){return plane(p,x,y,z,w,h,poster(shadowMap,{transparent:true,depthWrite:false}))}
const footprint=shade(exit,0,-2.295,0,2.7,2.8);footprint.rotation.x=-PI/2
place(exit,new T.PointLight(0xffb461,12,8),1.83,2.63,-.84)
place(exit,new T.DirectionalLight(0xfdc482,2.73),2,2,-5)
for(let s of [-1,1]){
 box(exit,s*1.02,-2.296,1,.066,.01,12,brass)
 box(exit,s*1.15,-2.296,1,.017,.01,12,brass)
 for(let i=0;i<12;i++)box(exit,s*1.38,-2.3,1+i*.48,.19,.018,.19,oak).rotation.y=.785
}
function gait(t){
 const u=(t-9.58)/.92,d=u*PI*2,step=cos(d)
 const rise=.091*sin(d)**2
 back.position.set(.115+.078*step,1.236+rise,1.82-u*2.53)
 back.rotation.z=0;back.rotation.x=0;bones.spine.rotation.z=.037*step;bones.spine.rotation.x=-.074
 footprint.position.z=back.position.z+.29
 bones.spine.rotation.y=.115*step
 back.head.rotation.set(.068,-.102*step-.154,.023*step)
 for(let n of ['L','R']){
  const phase=d+(n==='R'?PI:0),sw=max(0,-sin(phase)),c=cos(phase)
  // The planted shoe cancels root travel during stance. Two-bone solution in the sagittal plane.
  const v=(phase/(2*PI))%1, swing=2*v-1
  const forward=v<.5?.6325-2.53*v:-.6325+1.265*(swing-sin(2*PI*swing)/PI)
  const down=back.position.y-1.55+2.099-.144*sw*sw
  const A=1.04,B=.87, knee=Math.acos(max(-1,min(1,(forward*forward+down*down-A*A-B*B)/(2*A*B))))
  const hip=-Math.atan2(forward,down)-Math.atan2(B*sin(knee),A+B*cos(knee))
  bones['thigh'+n].rotation.x=hip
  bones['knee'+n].rotation.x=knee
  bones['shoe'+n].rotation.x=-hip-knee+.32*sw*sw
  bones['arm'+n].rotation.x=.267*c-.046
  bones['elbow'+n].rotation.x=-.17+.065*c
  bones['wrist'+n].rotation.x=.057*sin(phase)
 }
}
const mina=actor(hall,true,true)
mina.scale.set(.927,.965,.96)
const frames=lit(0x593233,{roughness:.34,metalness:.17})
for(const s of [-1,1]){
 torus(mina.head,s*.118,.021,.291,.103,.008,frames)
 curve(mina.head,[[s*.216,.025,.289],[s*.236,.033,.222],[s*.29,.018,.051]],.007,frames)
 curve(mina.head,[[s*.207,.061,.294],[s*.19,.088,.295],[s*.17,.103,.295]],.003,gold)
 egg(mina.head,s*.256,-.115,-.094,.128,.264,.21,toon(0x201d30)).rotation.z=-s*.153
}
curve(mina.head,[[-.017,.036,.294],[0,.049,.304],[.017,.036,.294]],.007,frames)
bevel(mina.chest,.344,-.861,.345,.27,.102,.039,.018,brass)
plane(mina.chest,.344,-.861,.366,.249,.085,poster(canvas(320,100,c=>{c.fillStyle='#fac478';c.fillRect(0,0,320,100);txt(c,'MINA',160,78,'900 75px Arial','#331728')})))
for(let i=0;i<3;i++)curve(mina.head,[[-.267,.168+i*.027,.19],[-.236,.218+i*.024,.212],[-.22,.234+i*.023,.21]],.006,gold)
const audience=[]
for(const chair of rows){
 const j=Math.round(chair.position.y/.544),x=chair.position.x
 if((j===1&&abs(x-.855)<.4)||(!j&&abs(x)<2.4)||rnd()<.18)continue
 const g=group(hall);g.position.copy(chair.position);g.position.y-=.03+rnd()*.2
 const h=group(g),pick=a=>a[Math.floor(rnd()*a.length)]
 const skin=lit(pick([0xe09c7e,0xae5e47,0xcb7952,0xf5b086,0x8e554b])),hair=lit(pick([0x241324,0x412235,0x884233,0x341e25,0xb88965,0x656077])),cloth=lit(pick([0x375964,0x923045,0xcb7b40,0x59547c,0x927057,0x254344]))
 const wide=.23+rnd()*.058,long=.31+rnd()*.066
 egg(g,0,-.92,0,.651,.489,.312,cloth);egg(g,0,-1.21,0,.568,.647,.343,cloth)
 cylinder(g,0,-.395,0,.136,.33,skin);egg(h,0,0,0,wide,long,.269,skin)
 egg(h,0,.159,-.044,wide+.04,long*.689,.296,hair)
 if(rnd()>.43)egg(h,-.022,.298,-.07,.211,.17,.244,hair)
 else egg(h,0,.012,-.13,wide+.051,.382,.203,hair)
 for(let s of [-1,1]){
  egg(h,.11*s,.024,.246,.029,.019,.012,ink);egg(h,wide*s,-.026,0,.046,.073,.047,skin)
  egg(h,.105*s,.068,.241,.074,.012,.024,hair).rotation.z=s*.061
 }
 egg(h,0,-.046,.263,.043,.044,.049,skin);egg(h,0,-.158,.24,.065,.009,.012,ink)
 h.rotation.z=(rnd()-.5)*.36;audience.push([h,rnd()*7])
}
for(let j=0;j<5;j++)box(hall,0,-2.49+.544*j,-2.44*j,15,.156,2.45,0x441e31)
for(let s of [-1,1]){
 for(let k=0;k<11;k++){
  const x=s*6.73,z=-k*1.26
  box(hall,x,1,z,.25,11,1.25,k%2?oak:dark)
  box(hall,x-s*.139,1,z,.06,11,.036,brass)
  if(k%3===2){box(hall,x-s*.23,2.94,z,.27,1.96,.184,cream);halo(hall,x-s*.369,2.94,z,2.77,0xff8c42)}
 }
}
const operator=actor(hall)
for(const person of [tom,left,operator]){
 for(const s of [-1,1]) {
  curve(person.chest,[[s*.24,-.598,.314],[s*.314,-.723,.347],[s*.266,-.753,.37]],.003,ink)
  for(let j=0;j<6;j++)curve(person.chest,[[s*(.363+.014*j),-.905,.331],[s*(.425+.013*j),-.985,.315]],.002,ink)
 }
 for(let j=-5;j<=5;j++){
  let x=j*.025
  curve(person.chest,[[x,-.566,.319-x*x*1.55],[x*.91,-.763,.387-x*x*1.11],[x*.74,-1,.403-x*x*.94],[x*.46,-1.23,.433-x*x*.97]],.0024,toon(0x974239))
 }
 const kerchief=group(person.chest,.396,-.99,.344)
 for(let i=0;i<3;i++)box(kerchief,i*.045,.037,.001*i,.072,.095,.023,0xe4ccb3).rotation.z=.694-.48*i
 bevel(kerchief,.034,0,.026,.229,.049,.038,.009,toon(0x2a413d))
}
// Tactile wear and local occlusion
shade(counter,0,-.215,-.613,1.53,.942)
shade(lap,0,0,-.086,1.16,.744)
shade(lobby,.1,-.138,-.45,3.01,3.81)
for(let o of mints){
 const band=torus(o,0,0,0,.84,.105,lit(0xffd8a6));band.rotation.x=PI/2;band.position.y=.47
}
const texWeave=canvas(256,256,(c,w,h)=>{
 c.fillStyle='#777';c.fillRect(0,0,w,h);c.fillStyle='#a1a1a1'
 for(let i=0;i<256;i+=4){c.fillRect(i,0,1,h);c.fillRect(0,i,w,1)}
 grit(c,w,h,32000)
});texWeave.colorSpace=T.NoColorSpace
velvet.bumpMap=wine.bumpMap=texWeave;velvet.bumpScale=wine.bumpScale=.0009
const texWood=grain('#818181','#1717170c',1);texWood.colorSpace=T.NoColorSpace
oak.bumpMap=texWood;oak.bumpScale=.001
const env=canvas(512,256,(c,w,h)=>{
 let a=c.createLinearGradient(0,0,0,h)
 for(let [v,col] of [[0,'#673625'],[.42,'#18121f'],[.67,'#826155'],[1,'#352432']])a.addColorStop(v,col)
 c.fillStyle=a;c.fillRect(0,0,w,h)
 for(let x of [21,39,190,297,331,476]){c.fillStyle=x>200?'#ffe6a9':'#b6d8ff';c.fillRect(x,42,11,104)}
});env.mapping=T.EquirectangularReflectionMapping
for(let set of [hall,lap,counter,memory,speak,lobby,exit,outside]){set.environment=env;set.environmentIntensity=.53}
// Mina's sprung stopwatch
const clock=world(0x251427),watch=group(clock)
plane(clock,0,0,-.32,4,5,lit(0x84283e,{map:fabric}))
bevel(watch,0,0,-.143,.251,2.7,.163,.093,oak)
disc(watch,0,0,-.045,.344,.149,brass)
torus(watch,0,0,.058,.311,.025,brass)
disc(watch,0,0,.028,.307,.046,black)
const dial=canvas(720,720,(c,w,h)=>{
 let [P,L,E]=art(c);E(360,360,360,360,'#fff2c7')
 c.translate(360,360)
 for(let i=0;i<60;i++){
 c.rotate(PI/30);c.fillStyle='#26192b';c.fillRect(-2,-336,i%5?4:7,i%5?18:34)
 if(i%5===4){c.save();c.translate(0,-257);c.rotate(-(i+1)*PI/30);txt(c,String((i+1)/5),0,19,'bold 63px Georgia','#312135');c.restore()}
 }
 txt(c,'O R I O L E',0,-119,'bold 31px Georgia','#825837');txt(c,'S E C O N D S',0,201,'bold 22px Arial','#845632')
 c.resetTransform();grit(c,w,h,44000)
})
plane(watch,0,0,.057,.584,.584,poster(dial,{transparent:true}))
const needle=group(watch,0,0,.077)
bevel(needle,0,.089,0,.008,.346,.011,.004,0x9d1827);disc(watch,0,0,.094,.019,.024,brass)
for(let s of [-1,1]){cylinder(watch,s*.321,.015,0,.042,.109,brass).rotation.z=PI/2}
const digits=canvas(340,138),digimat=poster(digits)
plane(watch,0,-.099,.063,.228,.092,digimat)
function showTime(n){
 const c=digits.ctx;c.fillStyle='#372531';c.fillRect(0,0,340,138)
 txt(c,'00:'+String(n).padStart(2,'0'),170,105,'bold 92px monospace','#ffd78c');digits.needsUpdate=true;needle.rotation.z=-n*PI/30
}
watch.rotation.z=.187;clock.environment=env
place(clock,new T.PointLight(0xffb254,.59,2),-.42,.43,.41)

// Projection booth
const booth=world(0x17304a)
booth.environment=env;booth.hemi.intensity=.66;booth.sun.color.set(0x70cbf2);booth.sun.intensity=1.38
booth.add(operator)

operator.position.set(0,.016,0)
plane(booth,0,0,-3,11,8,lit(0x724135,{map:deco}))
for(let j=-6;j<=6;j++){
 box(booth,j*.725,0,-2.895,.072,9,.12,brass)
 if(j%3===0){box(booth,j*.725,.43,-2.74,.105,1.77,.15,cream);halo(booth,j*.725,.43,-2.59,2,0xff9128)}
}
const can=group(booth,-.91,.33,-1.1)
for(let j=0;j<3;j++){
 let g=group(can,j*.12,-j*.57,0)
 disc(g,0,0,0,.246,.188,black);disc(g,0,0,.103,.262,.021,brass)
 for(let i=0;i<6;i++)disc(g,.163*cos(i*PI/3),.163*sin(i*PI/3),.119,.063,.014,dark)
 disc(g,0,0,.13,.052,.04,black)
}
place(booth,new T.PointLight(0xffa761,4.2,5),1.55,.57,.39)
const monitorLight=place(booth,new T.PointLight(0x75ceff,1.26,3),-.43,-.31,.993)
const headphones=group(operator.head)
for(let s of [-1,1]){
 curve(headphones,[[.362*s,0,0],[.36*s,.189,0],[.26*s,.356,0],[.116*s,.411,0],[0,.417,0]],.039,black)
 egg(headphones,s*.33,-.034,.014,.103,.164,.155,black)
 egg(headphones,s*.406,-.034,.014,.044,.113,.113,brass)
 egg(headphones,s*.433,-.034,.014,.026,.09,.09,black)
}
curve(operator,[[.364,-.144,.079],[.414,-.425,.26],[.398,-.813,.392],[.331,-1.11,.51],[.1,-1.32,.89]],.011,black)
const desk=world(0x151726);desk.environment=env
plane(desk,0,0,-1.78,9,7,poster(wallTex))
box(desk,0,-.744,.378,5,.095,2.24,oak)
bevel(desk,0,0,-.203,2.61,1.345,.245,.093,black)
bevel(desk,0,0,-.068,2.499,1.216,.046,.033,0x161622)
for(let i=-8;i<9;i++)for(let j=0;j<4;j++)bevel(desk,i*.114,-.638,.499+j*.119,.106,.104,.082,.017,black).rotation.x=-PI/2
const track=canvas(1600,800,(c,w,h)=>{
 const [P,L,E]=art(c)
 c.fillStyle='#10202d';c.fillRect(0,0,w,h)
 c.fillStyle='#1d3140';c.fillRect(0,0,w,147)
 txt(c,'◉   ORIOLE    /    SOUND ARCHIVE',63,94,'bold 43px Arial','#7fabb8','left')
 txt(c,'Nell   /   House greeting',65,276,'bold 82px Georgia','#fff8dd','left')
 txt(c,'00:19',1534,277,'bold 83px monospace','#ffcc78','right')
 let cut=64+1472*11/19
 c.fillStyle='#183d46';c.fillRect(64,365,cut-64,241)
 c.fillStyle='#58392d';c.fillRect(cut,365,1536-cut,241)
 for(let i=0;i<=19;i++){
  let x=64+i*1472/19;c.fillStyle='#c9feff25';c.fillRect(x,334,2,294)
 }
 for(let x=66;x<1536;x+=5){
  let s=(x-64)/1472*19,a=6+(24+84*rnd())*Math.pow(abs(sin(s*1.64)),.39)*(.13+.87*(s<10||s>12.9&&s<17.3?1:0))
  c.fillStyle=x>cut?'#ffbd59':'#8be9d4';c.fillRect(x,484-a,3,2*a)
 }
 c.fillStyle='#fff6dc';c.fillRect(cut-2,343,4,303)
 txt(c,'PLAYED    00:11',66,714,'bold 55px monospace','#8be9d4','left')
 txt(c,'CUT   + 00:08',1529,714,'bold 58px monospace','#ffbd59','right')
})
plane(desk,0,0,-.036,2.331,1.165,poster(track))
const cursor=box(desk,0,-.128,-.018,.006,.396,.003,cream)
place(desk,new T.PointLight(0x5bc3ff,1.6,3),-.32,-.36,.353)
const display=group(booth,-.47,-.957,1.077)
bevel(display,0,0,0,2.03,1,.14,.059,black);box(display,0,.446,.073,1.768,.01,.019,brass)
// Depth from the perspective pass, focus in scene units. Linear-light disk gather.
const depth=new T.DepthTexture(W,H)
const target=new T.WebGLRenderTarget(W,H,{depthTexture:depth,samples:Math.min(4,R.capabilities.maxSamples),colorSpace:T.SRGBColorSpace})
const post=new T.Scene(),ortho=new T.OrthographicCamera(-1,1,1,-1,0,2)
const fx=new T.ShaderMaterial({uniforms:{rgb:{value:target.texture},zmap:{value:depth},focus:{value:1},strength:{value:.006},aspect:{value:9/16}},
vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',
fragmentShader:`
uniform sampler2D rgb,zmap;
uniform float focus,strength,aspect;
varying vec2 v;
float dist(vec2 p){return 1./(100.-texture2D(zmap,p).x*99.99);}
void main(){
 float z=dist(v);float r=min(.014,strength*abs(1.-focus/z));
 vec3 col=texture2D(rgb,v).rgb;
 if(r>.00036){
  vec2 d=vec2(1.,0.);float sum=1.;
  for(int i=0;i<16;i++){
   d=mat2(-.73737,.67549,-.67549,-.73737)*d;
   vec2 p=v+d*vec2(1.,aspect)*r*sqrt((float(i)+.5)/16.);
   vec3 c=texture2D(rgb,p).rgb;
   float k=(1.+2.2*smoothstep(.34,1.,max(c.r,max(c.g,c.b))))*smoothstep(.65,.97,dist(p)/z);
   col+=c*k;sum+=k;
  }
  col/=sum;
 }
 col=mix(vec3(dot(col,vec3(.23,.71,.06))),col,1.095);
 col=max(vec3(.0),col*vec3(1.067,1.043,1.021)+vec3(.002,.001,.004));
 gl_FragColor=vec4(col,1.);
 #include <colorspace_fragment>
}`})
mesh(post,new T.PlaneGeometry(2,2),fx,0,0,-1)
function finish(s,f,ap){
 R.setRenderTarget(target);R.render(s,C);R.setRenderTarget(null)
 fx.uniforms.focus.value=f||focusDistance;fx.uniforms.strength.value=ap
 R.render(post,ortho)
}


// Seated rig. Use a fixed shoe position while the hips rise past the seat hinge.
function link(p,r,a,b,m){
 let d=b.clone().sub(a),c=a.clone().lerp(b,.5)
 const root=group(p,...c.toArray())
 root.quaternion.setFromUnitVectors(V(0,1,0),d.normalize())
 const len=a.distanceTo(b)
 profile(root,[[-len*.5-r*.77,.001,.001],[-len*.5-r*.6,r*.8,r*.76],[-len*.5,r,r],[len*.11,r*.98,r],[len*.5,r*1.07,r],[len*.5+r*.52,r*.8,r*.8],[len*.5+r*.65,.002,.002]],m)
 return root
}
const tux=toon(0x403247),leather=lit(0x221d2b,{roughness:.34}),moss=toon(0x42614f)
const sitting=[]
for(const sign of [-1,1]){
 const leg=group(hall),sock=group(hall)
 const a=V(sign*.29,-1.34,.11),k=V(sign*.327,-1.352,1.024),foot=V(sign*.342,-2.214,.875)
 link(leg,.237,a,k,tux)
 link(sock,.178,k,foot,tux)
 for(let j=0;j<3;j++){
  curve(leg,[[sign*.16,-1.256+j*.035,1.164],[sign*.254,-1.215+j*.032,1.206],[sign*.327,-1.18+j*.03,1.169]],.004,ink)
 }
 egg(hall,foot.x,-2.279,.994,.203,.14,.362,leather)
 egg(hall,foot.x,-2.37,1,.211,.069,.347,ink)
 for(let i=0;i<3;i++)curve(hall,[[foot.x-.076,-2.169,1.113+i*.038],[foot.x,-2.145,1.095+i*.038],[foot.x+.072,-2.168,1.108+i*.038]],.008,brass)
 const sleeve=group(hall)
 link(sleeve,.146,V(sign*.681,-1.091,.049),V(sign*.674,-1.11,.656),moss)
 const cuff=disc(sleeve,sign*.674,-1.115,.649,.146,.07,ink)
 disc(sleeve,sign*.674,-1.115,.696,.126,.03,toon(0xe2bc92))
 const palm=group(sleeve,sign*.651,-1.118,.854)
 egg(palm,0,0,0,.133,.094,.176,handColor)
 for(let j=0;j<4;j++){
  const x=(j-1.5)*.055,z=.14-.014*abs(j-1)
  egg(palm,x,-.039,z,.035,.077,.059,handColor).rotation.x=.27
  curve(palm,[[x-.021,-.028,z+.052],[x,-.031,z+.061],[x+.019,-.028,z+.049]],.0025,ink)
 }
 egg(palm,-sign*.121,-.039,.001,.047,.059,.113,handColor).rotation.z=sign*.44
 for(let j=0;j<3;j++)curve(sleeve,[[sign*.721,-1.03,.416+j*.048],[sign*.666,-.952,.438+j*.051],[sign*.61,-1.001,.439+j*.049]],.004,ink)
 sitting.push({leg,sock,sleeve,palm})
}
const waist=group(tom)
profile(waist,[[-2.96,.399,.226],[-1.99,.581,.321],[-1.811,.636,.359],[-1.51,.654,.379]],moss)
const apron=group(hall)
const sh=shade(apron,0,-1.569,.46,1.73,1.54);sh.rotation.x=-PI/2
for(let i of [-1,1])box(apron,i*.62,-1.255,.147,.188,.148,.272,0x485b48)
const minaSeat=group(hall)
for(let i of [-1,1]){
 link(minaSeat,.182,V(i*.244,-1.4,.156),V(i*.26,-1.33,1.071),tux)
 link(minaSeat,.146,V(i*.26,-1.33,1.071),V(i*.24,-2.283,.961),tux)
}
function sitAt(t){
 let raised=S(8.37,8.97,t)*(1-S(9.1,9.24,t)),hide=t>8.963&&t<11.79
 apron.visible=!hide;waist.visible=t>8.48&&t<8.97
 for(let {leg,sock,sleeve,palm} of sitting){
  leg.visible=sock.visible=sleeve.visible=!hide
  leg.rotation.x=-raised*1.233;leg.position.y=-1.352+1.352*cos(leg.rotation.x)+1.024*sin(leg.rotation.x)
  leg.position.z=1.024+1.352*sin(leg.rotation.x)-1.024*cos(leg.rotation.x)
  sleeve.position.y=.019*sin(t*2)+.681*S(8.58,8.98,t)*(1-S(9.05,9.23,t))
  palm.rotation.x=.061+.12*S(8.24,8.55,t)-.306*S(8.62,8.98,t)*(1-S(9.05,9.23,t))
 }
 minaSeat.visible=t>12.26&&!hide;minaSeat.position.set(.855,.544,-2.44)
}
const runner=group(hall)
box(runner,0,-1.38,0,1.975,.17,6.51,0x621d34)
for(let j=0;j<7;j++){
 box(runner,.967,-1.255,2.63-j*.75,.025,.067,.32,cream)
}
runner.position.set(-6.3,.021,-4.17)
const tickets=group(counter)
for(let j=0;j<2;j++){
 let card=group(tickets,-.617-j*.139,-.49,-.558+j*.033)
 card.rotation.z=.244+j*.194
 bevel(card,0,0,0,.79,.426,.007,.012,0xdec19d)
 plane(card,0,0,.006,.798,.431,poster(ticketImg))
}


function draw(t,sample=0){
 sitAt(t);mina.visible=t>4.87&&!(t>7.44&&t<11.81)
 if(mina.parent!==hall)hall.add(mina);operator.visible=true;display.visible=true;nell.chest.rotation.y=0
 let s=hall,b=1,beam=0
 let look=0,up=0,sm=0,te=0,tilt=0,yaw=0,px=0,py=0,pz=0
 const u=(a,b)=>S(a,b,t)
 tom.rotation.set(0,0,0);pad.rotation.x=0;tom.visible=true
 let f=0,ap=.007
 let isClock=t>=6.46&&t<7.45||t>=9.36&&t<9.67||t>=53.17&&t<56.44
 if(isClock){
  s=clock
  const k=t<10?u(6.25,7.7):u(53.11,55.76)
  showTime(t<7.45?0:t<10?11:Math.max(11,Math.floor(t-43)))
  aim(-.34+.52*k,-.52+.46*k,1.97-.671*k,0,-.022,.04,46,.08-.16*k)
  ap=.002
 }else if(t<1.67){
  s=counter;let k=u(-.13,1.7),hit=u(.55,.69)-u(.73,.98)
  stub.position.y=.31*(1-u(-.1,.544))-.089*u(1.15,1.68)
  punch.position.z=.074+.145*(1-hit);punch.position.x=.274+.61*u(.95,1.47);hole.visible=t>=.68
  let a=pow(u(.92,1.703),2)
  aim(.176-.346*k+.443*a,-.827+.463*k,1.963-.45*k-1.303*a,.015+.259*a,-.144-.279*a,.054,49,-.157+.158*k)
  ap=.002
 }else if(t<4.88){
  let k=u(1.62,4.68);yaw=-.18+.17*u(3.61,4.47);look=-.56+.87*u(3.63,3.86);up=.22
  let a=pow(1-u(1.54,3.93),2.95)
  beam=.64-.61*k
  aim(-.74+.89*k,1.54*a-.25+.28*k,2.09+6.8*a+.57*(1-k),0,-.127+.105*k+.166*a,0,38)
  f=C.position.distanceTo(V(0,0,.218))
 }else if(t<6.46){
  let k=u(4.8,6.56)
  aim(-5.94+.83*k,1.121+.456*k,.596-.887*k,-5.419,1.246+.173*k,-2.44,38)
  f=C.position.distanceTo(V(-5.42,1.68,-2.18));ap=.011
 }else if(t<8.97){
  let k=u(7.41,8.91)
  b=1-u(7.57,8.09);yaw=.26-.73*u(7.48,8.06)+.28*u(8.18,8.71)
  look=-.58+.56*u(8.05,8.21);up=.38-.72*u(8.09,8.4);tilt=.088*u(7.63,8.12)
  tom.rotation.x=.31*u(8.17,8.52)-.225*u(8.54,8.97);py=.027+1.29*u(8.39,9);pz=.343*u(8.26,8.61)
  aim(.85-.57*k,-.37,3.42-.65*k,0,-.21+.875*u(8.34,8.98),0,36)
 }else if(t<9.36){
  tom.visible=false;b=.29
  pad.rotation.x=-1.244*u(8.98,9.26)-.131*sin(39*(t-9.26))*exp(-5*max(0,t-9.26))*u(9.16,9.26)
  aim(-.414,.71,3.87,0,-.932,-.159,42)
 }else if(t<11.81){
  s=exit;let k=clip((t-9.67)/2.14);door.rotation.y=1.32+.18*u(9.67,10.22)-1.5*u(10.91,11.62)
  gait(t);glow.material.opacity=.85-.54*k;aim(.75-.97*k,-.51+.75*k,8.33-1.53*k,0,.81,0,57)
 }else if(t<14.5){
  let k=u(11.71,14.48);b=.91-.72*u(13.56,14.43);beam=.44*u(13.82,14.65)
  yaw=.088-.277*u(12.4,13.29);look=-.65*u(12.65,13.03);up=.32
  aim(-.69+2.04*k,.022+.764*k,4.3-2.61*k,.243+.584*k,.114+.342*k,-.41-1.95*k,38)
  f=mix(C.position.distanceTo(V(0,0,.24)),C.position.distanceTo(V(.855,.55,-2.18)),u(12.76,13.57));ap=.013


 }else if(t<17){
  s=speak;let k=u(14.36,17.26);let a=lip[Math.floor(t*24)]||0;cone.scale.y=.053+.039*a;pa.material.opacity=.1+u(14.72,14.85)*(.75+.11*a)
  aim(-1.59+.92*k,-1.14+.75*k,3.37-1.07*k,0,.05,.094,43,.065-.061*k)
 }else if(t<19.92){
  ap=.009;let k=u(16.9,19.99);b=.12;beam=.23
  up=.12+.59*u(17.52,17.84);look=-.86+.45*u(18.61,18.82)
  yaw=-.076-.36*u(17.58,18.45);tilt=.157*u(17.9,19.51)
  aim(-1.12+.69*k,.078,.0+2.89-1.27*k,-.057,-.146+.12*k,.065,38)
 }else if(t<22.21){
  s=lap;ap=.003;let k=u(19.89,22.26)
  lid.rotation.x=-1.95*(1-u(21.16,21.635))-.078*ga(t-21.72,.04)
  pressLid(t);mints[1].position.x=.16-.162*u(20.16,20.73)+.019*ga(t-20.8,.06)
  mints[0].position.x=-.118-.054*u(20.74,21.04)
  tin.rotation.y=.24-.42*u(20.06,20.86)+.11*u(21,21.8)
  aim(.167-.23*k,-.792+.448*k,1.587-.302*k,0,.157-.17*k,0,52,.028)
 }else if(t<26.96){
  s=memory;ap=.009;let k=u(21.82,26.74)
  nell.head.rotation.set(.104-.153*u(22.65,24.01),-.55+.63*u(23.44,25.67),-.07+.16*u(24.32,26.33))
  nell.head.position.y=-.04+.018*sin(t*3)+.013*ga(t-23.34,.2)
  nell.head.act(blinks(t,[22.43,23.9,25.14,26.6]),-.59+.86*u(23.26,23.62),-.31+.54*u(23.13,23.85),.14+.76*u(23.77,25.64),lip[Math.floor(t*24)]||0)
  aim(-1.05+1.32*k,-.131+.194*k,2.86-.95*k,-.097+.098*k,-.184+.107*k,.041,39)
 }else if(t<31.14){
  s=lobby;let k=u(26.8,31.38);aim(-.27+.76*k,.604-.84*k,2.75+1.59*k,.115-.125*k,.086-.083*k,0,46,-.024)
 }else if(t<33.82){
  s=outside;let k=u(31,34.03);shower.position.y=-(t-31.14)*2.75;shower.position.x=-.18*(t-31.14)*2.75
  aim(-1.66+2.03*k,1.17+.35*k,14.31-4.26*k,0,3.16+1.16*k,1,59,-.067+.067*k)
 }else if(t<36.39){
  let k=u(33.69,36.49)
  aim(.119+1.163*k,.147+.39*k,.298-.648*k,.763+.126*k,.376,-2.39,36)
  f=C.position.distanceTo(V(.855,.55,-2.18))
 }else if(t<39.95){
  s=desk;let k=u(36.69,39.94)
  cursor.position.x=.184+.881*u(37.37,39.82)
  aim(-1.15+1.91*k,.371-.507*k,4.688-2.28*k,.01+.66*k,.014-.083*k,0,49,-.05+.077*k)
  ap=.002
 }else if(t<42.68||t>=48.22&&t<51.15){
  s=booth;let first=t<43,k=first?u(39.72,42.98):u(47.91,51.51)
  operator.head.rotation.set(first?.164-.208*u(41.77,42.44):.075+.109*u(48.37,49.31)-.265*u(49.71,50.81),first?-.314+.19*k:-.166+.336*k,.12-.193*k)
  operator.head.act(blinks(t,[40.41,42.03,48.33,49.64,50.74]),first?-.68+.37*k:-.59+.949*u(49.48,49.71),first?-.45+.832*u(41.8,42.36):-.53+.87*u(49.57,50.22),first?0:.039+.697*u(48.39,50.57),0,first?0:.19+.77*k)
  monitorLight.intensity=1.112+.073*sin(17*t)
  aim(first?-1.16+.816*k:.67-.75*k,-.213+.32*k,first?3.35-1.055*k:2.13-.41*k,0,-.141+.104*k,.082,39)
  f=C.position.distanceTo(V(0,0,.262));ap=.011
 }else if(t<44.19){
  s=lap;let k=u(42.51,44.32)
  lid.rotation.x=-1.925*(1-u(43.43,43.709))-.086*ga(t-43.79,.034)
  pressLid(21.16+1.69*(t-43.43))
  mints[1].position.x=.189-.181*u(42.77,43.08)+.019*ga(t-43.17,.06)
  mints[0].position.x=-.114-.051*u(43.16,43.458)
  tin.rotation.y=.31-.49*u(42.77,43.19)+.16*u(43.42,43.72)
  aim(-.42+.66*k,-.566+.25*k,1.17+.258*k,0,.072-.078*k,.104,53,-.11)
  ap=.002
 }else if(t<48.22){
  s=memory;let k=u(44.19,48.45),turn=u(44.28,45.11),laugh=ga(t-45.28,.31)+ga(t-47.82,.33)
  nell.head.rotation.set(.087-.21*turn+.203*ga(t-46.89,.37)-.13*laugh,-.324+.845*turn-.28*u(46.36,47.42),.057-.291*turn+.136*k)
  nell.head.position.y=-.043+.024*laugh+.008*sin(t*5);nell.chest.rotation.y=.214*u(44.41,45.32)
  nell.head.act(blinks(t,[44.31,45.46,46.94,47.95]),-.33+1.17*u(44.19,44.45),.049+.283*turn-.36*laugh,.46+.479*turn,lip[Math.floor(t*24)]||0)
  aim(1.19-.85*k,.13-.253*k,2.71-.855*k,.045,-.128+.069*k,.094,38)
  f=C.position.distanceTo(V(.089,0,.24));ap=.011
 }else if(t<53.17){
  b=.19;beam=.26;let k=u(51,53.37)
  look=-.24+.51*k;up=.46;sm=.17
  aim(-1.16+.95*k,.012+.514*k,4.13+1.99*k,0,-.36,0,43)
 }else{
  let k=u(56.19,61);b=.154;beam=.11+.797*u(56.46,56.99)+.086*sin(t*8)
  yaw=-.295+.411*u(56.8,59.47);up=.36-.56*u(57.38,58.12)+.58*u(58.17,59.66)
  sm=.136+.796*u(58.3,60.61);te=.89*u(57.95,60.34)
  look=-.58+.81*u(57.32,57.78);tilt=.103-.189*u(58.61,60.46)
  let w=pow(1-u(56.26,59.28),2)
  aim(-.621+.859*k,-.228+.272*k+1.96*w,3.047-1.26*k+6.51*w,-.065+.065*k,-.231+.164*k,.06,38)
  f=C.position.distanceTo(V(0,0,.217))
 }
 if(s===hall){
  const archive=t>33.8&&t<36.39
  for(let [h,phase] of audience){
   h.rotation.y=.153*sin(t*.879+phase)+.08*sin(phase)
   h.rotation.x=.078*sin(t*1.352+phase)-.102
  }
  let sit=.861*(1-u(12.64,13.17))
  mina.position.set(t<7?-5.42:.855,t<7?1.68:.555+sit,-2.44)
  mina.rotation.x=.127*ga(t-12.98,.26)
  mina.head.rotation.set(archive?.148-.211*u(34.75,35.64):.042+.277*u(5.52,6.33)*(1-u(11.81,12.58)),-.468+.241*u(5.28,6.47)+.21*u(12.98,13.61),.051-.144*u(5.64,6.45))
  mina.head.act(blinks(t,[5.31,6.18,12.42,13.63,34.67,35.93]),archive?-.65+1.36*u(34.36,34.89)-.85*u(35.5,35.81):-.854+.71*u(5.54,6.04)-.594*u(12.42,13.45),archive?-.531+.521*u(34.71,35.32):-.189-.67*u(5.34,5.75)+.57*u(12.35,13.41),archive?.07+.3*u(35.1,36.14):.075)
  if(archive){
   s=booth;booth.add(mina);mina.position.set(0,0,0);operator.visible=false;display.visible=true
   aim(-.69+.831*u(33.69,36.62),-.21+.309*u(33.79,36.42),2.996-.917*u(33.81,36.52),0,-.135,0,37)
   f=C.position.distanceTo(V(0,0,.279));ap=.009
  }

  tom.position.set(px,py+.006*sin(4*t),pz)
  tom.head.rotation.set(-up*.125+.022*sin(t*3)+.139*u(8.67,8.97)*(1-u(9,9.7)),yaw,tilt)
  tom.head.act(blinks(t,[3.6,4.7,7.03,8.64,17.63,19.37,51.66,52.97,57.83,58.947,60.74]),look,up,sm,0,te)
  hall.hemi.intensity=.69+.64*b;hall.sun.intensity=1.67*b+.33+beam*1.41;hallLight.intensity=1+b*4.46
  hall.side.intensity=2.06+.63*beam;rim.intensity=3.34;flash.material.opacity=.19+beam*.87
  hall.sun.color.set(0xffd4b7).lerp(new T.Color(0xb3d3ff),1-b)
  motes.position.x=.39*sin(t*.83);motes.position.y=.201*sin(t*.51)
 }
 finish(s,f,ap)
 ctx.globalAlpha=sample>0?1/(sample+1):1
 ctx.drawImage(R.domElement,0,0);ctx.globalAlpha=1
 if(sample===-1)return
 if(s===hall){ctx.fillStyle='rgba(20,14,55,'+(.112*(1-b))+')';ctx.fillRect(0,0,W,H)}ctx.fillStyle=vg;ctx.fillRect(0,0,W,H)
 if(s===hall&&beam>0){
  let g=ctx.createLinearGradient(W*.14,0,W*.81,H*.51);g.addColorStop(0,'#c4dcff');g.addColorStop(1,'#e5efff00')
  ctx.globalAlpha=.28*beam;ctx.fillStyle=g;ctx.fillRect(0,0,W,H);ctx.globalAlpha=1
 }
 ctx.save();ctx.globalAlpha=.013;ctx.translate((t*1147)%90-95,(t*391)%90-95);ctx.fillStyle=noise;ctx.fillRect(0,0,W+100,H+100);ctx.restore()
 let cap=caps.find(v=>t>=v[0]&&t<v[1])
 if(cap&&window.titles!==false){
  ctx.save();ctx.scale(W/1080,H/1920);ctx.lineJoin='round';ctx.textAlign='center'
  ctx.font='900 62px "Arial Black",Arial,sans-serif';ctx.fillStyle='#ffdc39';ctx.strokeStyle='#1c1021';ctx.lineWidth=12
  ctx.shadowColor='#130c18';ctx.shadowBlur=5;ctx.shadowOffsetY=5
  const baseline=t<1.67?339:(t>=26.96&&t<31.14?1190:1519);ctx.strokeText(cap[2],540,baseline,916);ctx.shadowColor='transparent';ctx.fillText(cap[2],540,baseline,916)
  ctx.restore()
 }
 if(t>60.91){ctx.globalAlpha=u(60.91,62);ctx.fillStyle='#100d19';ctx.fillRect(0,0,W,H);ctx.globalAlpha=1}
}
function render(t){
 const n=Math.round(t*24)
 // Short shutter during the fastest travel only. Previous subframe stays on this side of the edit.
 const fast=[[1,14],[23,40],[43,77],[202,214],[217,224],[234,269],[300,336],[507,519],[1044,1050],[1357,1390]].some(([a,b])=>n>=a&&n<=b)
 if(fast){draw(t-.00833,-1);draw(t,1)}else draw(t)
}
window.film={duration:62,frame:f=>{render(f/24);return out.toDataURL('image/jpeg',.955).split(',')[1]},render}
render(0)




