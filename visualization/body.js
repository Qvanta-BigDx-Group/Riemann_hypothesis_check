const cv=$('body3'),gl=cv.getContext('webgl2',{antialias:true,preserveDrawingBuffer:true})
let yaw=1.45,pitch=-.2,mag=1,hold,mesh,points,veins,prog,xyz=[],ids3=[],pulse=0
function setup3(){
 if(!gl){$('view').value='flat';$('note').textContent='WebGL 2 unavailable. Enable hardware acceleration for 3D.';return}
 prog=gl.createProgram()
 function shader(type,source){
 let s=gl.createShader(type);gl.shaderSource(s,'#version 300 es\n'+source);gl.compileShader(s)
 if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));gl.attachShader(prog,s)}
 shader(gl.VERTEX_SHADER,`precision highp float;
 layout(location=0) in vec3 p;layout(location=1) in vec3 n;layout(location=2) in float value;
 uniform vec2 angles,aspect;uniform float size;out vec3 normal,pos;out float f;
 vec3 rot(vec3 a){vec2 c=cos(angles),s=sin(angles);a.xz=mat2(c.x,s.x,-s.x,c.x)*a.xz;a.yz=mat2(c.y,s.y,-s.y,c.y)*a.yz;return a;}
 void main(){pos=rot(p);normal=rot(n);f=value;gl_Position=vec4(pos.xy*aspect,-pos.z*.18,1.-pos.z*.105);gl_PointSize=size;}`)
 shader(gl.FRAGMENT_SHADER,`precision highp float;
 in vec3 normal,pos;in float f;uniform int mode;out vec4 color;
 void main(){
 if(mode==1){color=vec4(.23,.96,.82,.11);return;}
 if(mode==2||mode==3){float d=length(gl_PointCoord-.5)*2.;if(d>1.)discard;
 color=vec4(mode==3?vec3(1.,.62,.18):f<0.?vec3(.84,.54,1.):mix(vec3(.24,.89,.86),vec3(1.,.88,.48),f),1.-smoothstep(.45,1.,d));return;}
 vec3 N=normalize(normal);if(dot(N,pos)<0.)N=-N;
 vec3 L=normalize(vec3(-.55,.8,.65));float diffuse=max(0.,dot(N,L));
 float rim=pow(1.-abs(N.z),2.8);float spec=pow(max(0.,dot(N,normalize(L+vec3(0,0,1)))),28.);
 vec3 base=mix(vec3(.05,.11,.24),vec3(.09,.69,.59),smoothstep(.04,.61,f));
 color=vec4(base*(.28+.82*diffuse)+vec3(.18,.5,.6)*rim+vec3(.8,1.,.9)*spec*.36,1.);}`)
 gl.linkProgram(prog);if(!gl.getProgramParameter(prog,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(prog))
 gl.useProgram(prog);gl.enable(gl.DEPTH_TEST);gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA)
}
function buffer3(old,a){
 let buf=old?.buf||gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buf);gl.bufferData(gl.ARRAY_BUFFER,a,gl.STATIC_DRAW)
 return {buf,count:a.length/7}}
function build3(){
 if(!gl||$('view').value==='flat')return
 let limit=+slider.value,rows=128,cols=256,M=rows*cols,field=new Float32Array(M),uv=[],kids=N.map(()=>[]),w=[]
 for(let i of Q)if(P[i]!=null)kids[P[i]].push(i)
 for(let k=Q.length-1;k>=0;k--){let i=Q[k];w[i]=1+kids[i].reduce((s,j)=>s+w[j],0)}
 function split(i,a,b,x,y){
 uv[i]=[(a+b)/2,(x+y)/2];let vertical=(b-a)*2>y-x
 let t=vertical?a:x
 for(let j of kids[i]){let end=t+(vertical?b-a:y-x)*w[j]/w[i];if(vertical)split(j,t,end,x,y);else split(j,a,b,t,end);t=end}}
 split(Q[0],0,1,0,1)
 ids3=Q.filter(i=>D[i]<=limit)
 for(let i of ids3){let [u,v]=uv[i],x=Math.floor(u*cols)%cols,y=Math.min(rows-1,Math.floor(Math.acos(2*v-1)*rows/Math.PI))
 field[y*cols+x]+=1+Math.pow(Math.min(100,R[i].length+E[i].length),1.7)}
 function blur(arr,r){
 let tmp=new Float32Array(M),out=new Float32Array(M)
 for(let y=0;y<rows;y++)for(let x=0;x<cols;x++){let sum=0;for(let k=-r;k<=r;k++)sum+=arr[y*cols+(x+k+cols)%cols];tmp[y*cols+x]=sum/(2*r+1)}
 for(let y=0;y<rows;y++)for(let x=0;x<cols;x++){let sum=0;for(let k=-r;k<=r;k++)sum+=tmp[Math.min(rows-1,Math.max(0,y+k))*cols+x];out[y*cols+x]=sum/(2*r+1)}
 return out}
 let fine=blur(blur(field,2),2),mid=blur(blur(fine,5),5),wide=blur(blur(mid,13),13)
 for(let a of [fine,mid,wide]){let mx=Math.max(...a);for(let k=0;k<M;k++)a[k]=Math.pow(a[k]/mx,.72)}
 let h=+ $('relief').value/100,grid=[],norm=[],strength=[]
 function coord(u,v,r){let t=2*Math.PI*u,s=Math.sin(Math.PI*v);let x=s*Math.cos(t),y=Math.cos(Math.PI*v),z=s*Math.sin(t)
 let bend=h*(.13*Math.sin(4*x+3*z)*Math.sin(5*y-2*z)+.085*Math.sin(7*z-2*y)*Math.cos(6*x+y))
 r+=bend;return [r*x*1.08,r*y*.95,r*z]}
 function idx(x,y){return Math.max(0,Math.min(rows,y))*cols+(x+cols)%cols}
 for(let y=0;y<=rows;y++)for(let x=0;x<cols;x++){
 let k=Math.min(rows-1,y)*cols+x,v=y/rows,s=Math.min(1,Math.sin(Math.PI*v)*5)
 let f=(.38*fine[k]+.42*mid[k]+.35*wide[k])*s
 strength.push(f);grid.push(coord(x/cols,v,.96+h*(f-.23)*1.72))}
 function sub(a,b){return a.map((v,k)=>v-b[k])}
 function cross([a,b,c],[d,e,f]){let t=[b*f-c*e,c*d-a*f,a*e-b*d],l=Math.hypot(...t);return l?t.map(v=>v/l):[0,1,0]}
 for(let y=0;y<=rows;y++)for(let x=0;x<cols;x++)norm.push(cross(sub(grid[idx(x+1,y)],grid[idx(x-1,y)]),sub(grid[idx(x,y+1)],grid[idx(x,y-1)])))
 let a=new Float32Array(M*6*7),k=0
 for(let y=0;y<rows;y++)for(let x=0;x<cols;x++){
 let p=idx(x,y),q=idx(x+1,y)
 for(let i of [p,q,p+cols,q,q+cols,p+cols]){a.set(grid[i],k);a.set(norm[i],k+3);a[k+6]=strength[i];k+=7}}
 mesh=buffer3(mesh,a);a=new Float32Array(ids3.length*7);k=0
 for(let i of ids3){
 let [u,v]=uv[i];v=Math.acos(2*v-1)/Math.PI
 let x=u*cols,y=v*rows,b=Math.floor(x),d=Math.floor(y),r=0
 for(let m=0;m<2;m++)for(let n=0;n<2;n++)r+=((.96+h*(strength[idx(b+m,d+n)]-.23)*1.72))*(m?x-b:1-x+b)*(n?y-d:1-y+d)
 radii[i]=r;xyz[i]=coord(u,v,r+.009);a.set(xyz[i],k);a[k+6]=isRoot(i)?-1:Math.min(1,Math.log1p(R[i].length)/5);k+=7}
 points=buffer3(points,a);edges3()
}
function edges3(){
 if(!gl||$('view').value==='flat')return
 let mode=$('mode').selectedIndex,limit=+slider.value
 let a=new Float32Array(14*(mode===1?ids3.reduce((s,i)=>s+E[i].length,0):mode===0?ids3.length:E[chosen].length+R[chosen].length)),k=0
 function add(i,j){if(D[i]<=limit&&D[j]<=limit){a.set(xyz[i],k);a.set(xyz[j],k+7);k+=14}}
 if(mode===2){for(let i of E[chosen])add(chosen,i);for(let i of R[chosen])add(i,chosen)}
 else for(let i of ids3){if(mode===1){for(let j of E[i])add(i,j)}else if(P[i]!=null)add(i,P[i])}
 veins=buffer3(veins,a.subarray(0,k));render3()
}
function render3(){
 if(!gl||!mesh||$('view').value==='flat')return
 let W=cv.clientWidth*2,H=cv.clientHeight*2;if(!W||!H)return
 if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}
 gl.viewport(0,0,W,H);gl.clearColor(.022,.068,.094,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT)
 let loc=n=>gl.getUniformLocation(prog,n),s=Math.min(W,H)*.46*mag
 gl.uniform2f(loc('angles'),yaw,pitch);gl.uniform2f(loc('aspect'),s/W,s/H)
 function show(b,m,type,size,start=0,count=b.count){
 gl.bindBuffer(gl.ARRAY_BUFFER,b.buf)
 for(let j=0;j<3;j++){gl.enableVertexAttribArray(j);gl.vertexAttribPointer(j,j===2?1:3,gl.FLOAT,false,28,j*12)}
 gl.uniform1i(loc('mode'),m);gl.uniform1f(loc('size'),size);gl.drawArrays(type,start,count)}
 if($('skin').checked)show(mesh,0,gl.TRIANGLES,1)
 gl.depthMask(false);show(veins,1,gl.LINES,1);show(points,2,gl.POINTS,ids3.length>3000?2.3:6)
 let ix=ids3.indexOf(chosen);if(ix>=0){gl.disable(gl.DEPTH_TEST);show(points,3,gl.POINTS,21,ix,1);gl.enable(gl.DEPTH_TEST)}gl.depthMask(true)
}
function switchView(){
 let flat=$('view').value==='flat';cv.hidden=flat;c.hidden=!flat;$('controls').hidden=flat
 $('tip').textContent=flat?'Scroll to zoom · Drag to pan · Click to inspect':'Drag to rotate · Scroll to zoom · Click a file'
 if(flat)draw();else build3()
}
cv.onpointerdown=e=>{cv.setPointerCapture(e.pointerId);hold=[e.clientX,e.clientY,yaw,pitch]}
cv.onpointermove=e=>{if(hold){yaw=hold[2]-(e.clientX-hold[0])*.008;pitch=hold[3]-(e.clientY-hold[1])*.008;render3()}}
cv.onpointerup=e=>{
 let b=hold;hold=null;if(!b||Math.hypot(e.clientX-b[0],e.clientY-b[1])>4)return
 let best=12,id,W=cv.clientWidth,H=cv.clientHeight,s=Math.min(W,H)*.23*mag
 for(let i of ids3){let [x,y,z]=xyz[i],a=x*Math.cos(yaw)-z*Math.sin(yaw),t=x*Math.sin(yaw)+z*Math.cos(yaw),v=y*Math.cos(pitch)-t*Math.sin(pitch),q=y*Math.sin(pitch)+t*Math.cos(pitch)
 if(q<0&&$('skin').checked)continue
 let dist=Math.hypot(W/2+a*s/(1-.105*q)-e.offsetX,H/2-v*s/(1-.105*q)-e.offsetY)
 if(dist<best){best=dist;id=i}}
 if(id!=null)inspect(id)}
cv.onwheel=e=>{e.preventDefault();mag=Math.max(.45,Math.min(12,mag*Math.exp(-e.deltaY*.002)));render3()}
$('view').onchange=switchView;$('skin').onchange=render3;$('relief').onchange=build3
$('reset').onclick=()=>{mag=1;yaw=1.45;pitch=-.2;fit()}
$('mode').onchange=()=>{if($('view').value==='flat')draw();else edges3()}
setup3();switchView()
