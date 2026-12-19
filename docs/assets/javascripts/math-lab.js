(() => {
  "use strict";
  const I=[1,0,0,0,1,0,0,0,1], E=[[1,0,0],[0,1,0],[0,0,1]], zero=[0,0,0];
  const colors={x:"#e07979",y:"#39b69b",z:"#7199ec",a:"#e5aa48",b:"#39b69b",r:"#aa83ea"};
  const add=(a,b)=>a.map((x,i)=>x+b[i]), sub=(a,b)=>a.map((x,i)=>x-b[i]);
  const mul=(a,s)=>a.map(x=>x*s), len=a=>Math.hypot(...a), dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
  const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
  const transform=(v,m)=>[0,1,2].map(j=>v.reduce((s,x,i)=>s+x*m[i*3+j],0));
  const rot=(axis,deg)=>{
    const t=deg*Math.PI/180,c=Math.cos(t),s=Math.sin(t);
    return (axis==="X"?[1,0,0,0,c,s,0,-s,c]:axis==="Y"?[c,0,-s,0,1,0,s,0,c]:[c,s,0,-s,c,0,0,0,1]).map(x=>Math.abs(x)<1e-12?0:x);
  };
  const fmt=x=>Math.abs(x)<1e-10?"0":Number(x.toPrecision(6)).toString();
  const vec=v=>"("+v.map(fmt).join(", ")+")";
  const angle=(a,b)=>len(a)&&len(b)?Math.acos(Math.max(-1,Math.min(1,dot(a,b)/len(a)/len(b))))*180/Math.PI:null;
  // The camera changes only the 3D drawing, never the vector calculation.
  const initialCamera=()=>({yaw:Math.PI/4,pitch:Math.asin(1/Math.sqrt(3))});
  const project=(p,mode,camera=initialCamera())=>{
    if(mode==="XY")return [p[0],-p[1]];
    if(mode==="XZ")return [p[0],-p[2]];
    if(mode==="YZ")return [p[1],-p[2]];
    const cy=Math.cos(camera.yaw),sy=Math.sin(camera.yaw),cp=Math.cos(camera.pitch),sp=Math.sin(camera.pitch);
    return [1.224744871*(cy*p[0]-sy*p[2]),1.028785691*(sp*(sy*p[0]+cy*p[2])-cp*p[1])];
  };
  const extent=(points,mode,camera)=>Math.max(1,...points.map(p=>Math.max(...project(p,mode,camera).map(Math.abs))))*1.24;
  const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
  function graph({mode,scale,arrows,segments=[],plane=null,basis=null,camera=initialCamera()}){
    const xy=p=>{const q=project(p,mode,camera);return [160+q[0]*119/scale,136+q[1]*108/scale]};
    const line=(a,b,color,width=1,dash="",opacity=1)=>{
      const [x1,y1]=xy(a),[x2,y2]=xy(b);
      return '<line x1="'+x1+'" y1="'+y1+'" x2="'+x2+'" y2="'+y2+'" stroke="'+color+'" stroke-width="'+width+'" stroke-opacity="'+opacity+'" '+(dash?'stroke-dasharray="'+dash+'"':'')+' />';
    };
    const text=(x,y,t,color)=>'<text x="'+Math.max(12,Math.min(308,x))+'" y="'+Math.max(13,Math.min(258,y))+'" fill="'+color+'" font-size="11" text-anchor="middle" paint-order="stroke" stroke="var(--md-code-bg-color)" stroke-width="3">'+esc(t)+'</text>';
    const arrow=(a,b,color,label,width=2.6,dash="")=>{
      const [x,y]=xy(b),[sx,sy]=xy(a),dx=x-sx,dy=y-sy,l=Math.hypot(dx,dy);
      if(l<1.5)return '<circle cx="'+x+'" cy="'+y+'" r="3" fill="'+color+'"/>'+text(x+12,y+14,label,color);
      const ux=dx/l,uy=dy/l,h=Math.min(9,l*.45),w=h*.48, bx=x-h*ux,by=y-h*uy;
      return line(a,b,color,width,dash)+'<polygon points="'+x+','+y+' '+(bx-w*uy)+','+(by+w*ux)+' '+(bx+w*uy)+','+(by-w*ux)+'" fill="'+color+'"/>'+text(x+11*ux,y+11*uy-5,label,color);
    };
    let svg='<svg viewBox="0 0 320 272" role="img" aria-label="向量座標投影圖">';
    const dim=mode==="3D"?[0,1,2]:mode==="XY"?[0,1]:mode==="XZ"?[0,2]:[1,2];
    const axisColors=[colors.x,colors.y,colors.z], names=["X","Y","Z"];
    if(mode!=="3D"){
      const a=E[dim[0]],b=E[dim[1]];
      for(let k=-4;k<=4;k++){
        if(k===0)continue;
        const f=k*scale/5;
        svg+=line(add(mul(a,f),mul(b,-scale)),add(mul(a,f),mul(b,scale)),"currentColor",.7,"",.08);
        svg+=line(add(mul(b,f),mul(a,-scale)),add(mul(b,f),mul(a,scale)),"currentColor",.7,"",.08);
      }
    }
    if(plane){
      const points=plane.map(p=>xy(p).join(",")).join(" ");
      svg+='<polygon points="'+points+'" fill="'+colors.b+'" fill-opacity=".13" stroke="'+colors.b+'" stroke-opacity=".55"/>';
    }
    for(const i of dim){
      svg+=line(mul(E[i],-scale*.94),zero,"currentColor",.8,"",.22);
      svg+=arrow(zero,mul(E[i],scale*.94),basis?"#8a8a92":axisColors[i],names[i],1,basis?"3 3":"");
    }
    if(basis)basis.forEach((b,i)=>svg+=arrow(zero,b,axisColors[i],names[i]+"′",1.9));
    segments.forEach(s=>svg+=line(s[0],s[1],s[2]||"currentColor",1.2,"5 4",.8));
    arrows.forEach(a=>svg+=arrow(zero,a.v,a.color,a.label));
    svg+='<circle cx="160" cy="136" r="2.5" fill="currentColor" opacity=".6"/></svg>';
    return svg;
  }
  const input=(label,val,kind,i)=>'<input type="number" step="any" min="-10000" max="10000" aria-label="'+esc(label)+'" value="'+val+'" data-kind="'+kind+'" data-i="'+i+'">';
  const vectorRow=(name,vals,kind,color)=>'<div class="mx-rowhead" style="color:'+color+'">'+name+'</div>'+vals.map((v,i)=>input(name+" "+"XYZ"[i],v,kind,i)).join("");
  const head='<div></div><div class="mx-heading">X</div><div class="mx-heading">Y</div><div class="mx-heading">Z</div>';
  const view=(value)=>'<label class="mx-control">座標視角<select data-view>'+["3D","XY","XZ","YZ"].map(v=>'<option '+(v===value?'selected':'')+'>'+v+'</option>').join("")+'</select></label>';
  const figure=(name,showScalar=false)=>'<figure>'+(showScalar?'<div class="mx-scalar"><strong data-scalar-value></strong><span data-scalar-detail></span></div>':'')+'<div class="mx-plot" data-plot="'+name+'"></div><div class="mx-rotate-hint">滑鼠拖曳旋轉 · 手機長按後拖曳</div><figcaption data-caption="'+name+'"></figcaption></figure>';
  const legend=(items)=>'<div class="mx-legend">'+items.map(i=>'<span><i style="--swatch:'+i[1]+'"></i>'+esc(i[0])+'</span>').join("")+'</div>';
  const result='<div class="mx-result" aria-live="polite"><div data-result-label>運算結果</div><strong data-result></strong><div class="mx-detail" data-detail></div></div><div class="mx-alert" data-alert role="status"></div>';
  function mount(root){
    if(root.dataset.ready)return;
    root.dataset.ready="1";
    const type=root.dataset.lab, matrix=type==="matrix";
    const camera=initialCamera();
    const a=matrix?[2,4,6]:type==="dot"?[2,3,0]:type==="cross"?[1,0,0]:[3,4,0];
    const b=type==="dot"?[3,0,0]:type==="cross"?[0,1,0]:[1,2,0];
    let controls=view(type==="cross"||matrix?"3D":"XY");
    let body='<div class="mx-grid">'+head+vectorRow(matrix?"原向量":"A",a,"a",colors.a)+(matrix?"":vectorRow("B",b,"b",colors.b))+'</div>';
    if(matrix){
      body+='<div class="mx-grid"><div></div><div class="mx-heading">新 X</div><div class="mx-heading">新 Y</div><div class="mx-heading">新 Z</div>'+[0,1,2].map(i=>'<div class="mx-rowhead" style="color:'+[colors.x,colors.y,colors.z][i]+'">原 '+("XYZ"[i])+'</div>'+[0,1,2].map(j=>input("矩陣 原"+"XYZ"[i]+" 新"+"XYZ"[j],I[i*3+j],"m",i*3+j)).join("")).join("")+'</div>';
      body+='<div class="mx-actions"><button type="button" data-preset="identity">單位矩陣</button><button type="button" data-preset="scale">X 軸 × 2</button><button type="button" data-preset="z90">繞 Z 90°</button><button type="button" data-preset="shear">剪切</button></div>';
      controls+='<label class="mx-control">旋轉預設軸<select data-axis><option>X</option><option>Y</option><option selected>Z</option></select></label><label class="mx-control">角度（度）<input type="range" min="-180" max="180" step="1" value="0" data-angle aria-label="旋轉角度"><span data-angle-label>0°</span></label>';
    }else{
      if(type==="vector")controls+='<label class="mx-control">運算<select data-op><option value="sub">A − B</option><option value="add">A + B</option><option value="scale">A × 倍率</option><option value="normalize">Normalize A</option></select></label><label class="mx-control">倍率<input type="number" value="2" min="-10000" max="10000" step="any" data-factor></label>';
      body+='<div class="mx-actions"><button type="button" data-preset="reset">重設</button><button type="button" data-preset="swap">交換 A / B</button>'+(type!=="vector"?'<button type="button" data-preset="parallel">同向</button><button type="button" data-preset="orthogonal">垂直</button><button type="button" data-preset="opposite">反向</button>':'')+'</div>';
    }
    root.innerHTML=body+'<div class="mx-controls">'+controls+'</div>'+result+
      '<div class="mx-plots '+(matrix?'':'mx-single')+'">'+figure("before",type==="dot")+(matrix?figure("after"):"")+'</div>'+
      legend(matrix?[["原始向量",colors.a],["轉換後",colors.r],["新 X",colors.x],["新 Y",colors.y],["新 Z",colors.z]]:[["A",colors.a],["B",colors.b],[type==="dot"?"投影輔助線（非 Dot 結果）":"運算結果",colors.r]]);
    const q=s=>root.querySelector(s), qa=s=>Array.from(root.querySelectorAll(s));
    const get=kind=>qa('[data-kind="'+kind+'"]').map(e=>e.valueAsNumber);
    const put=(kind,values)=>qa('[data-kind="'+kind+'"]').forEach((e,i)=>e.value=String(Number(values[i].toPrecision(12))));
    const output=(label,value,detail)=>{q("[data-result-label]").textContent=label;q("[data-result]").textContent=value;q("[data-detail]").textContent=detail};
    const draw=(name,cap,opts)=>{const plot=q('[data-plot="'+name+'"]');plot.classList.toggle("is-3d",opts.mode==="3D");plot.innerHTML=graph({...opts,camera});q('[data-caption="'+name+'"]').textContent=cap};
    function render(){
      const inputs=qa('input[type=number]'),invalid=inputs.filter(e=>!Number.isFinite(e.valueAsNumber)||Math.abs(e.valueAsNumber)>10000);
      inputs.forEach(e=>e.setAttribute("aria-invalid",String(invalid.includes(e))));
      if(invalid.length){q("[data-alert]").textContent="請輸入 −10000 到 10000 之間的有效數字。圖形保留上一次有效結果。";return}
      q("[data-alert]").textContent="";
      const A=get("a"),B=get("b"),mode=q("[data-view]").value;
      const av={v:A,color:colors.a,label:"A"}, bv={v:B,color:colors.b,label:"B"};
      if(matrix){
        const M=get("m"),R=transform(A,M),basis=[M.slice(0,3),M.slice(3,6),M.slice(6,9)],scale=extent([A,R,...E,...basis],mode,camera);
        const detail=[0,1,2].map(j=>"XYZ"[j]+"′ = "+[0,1,2].map(i=>fmt(A[i])+" × ("+fmt(M[i*3+j])+")").join(" + ")+" = "+fmt(R[j])).join("　｜　");
        output("轉換後向量",vec(R),"長度："+fmt(len(A))+" → "+fmt(len(R))+"　｜　"+detail);
        draw("before","原始 "+vec(A),{mode,scale,arrows:[{v:A,color:colors.a,label:"V"}]});
        draw("after","轉換後 "+vec(R),{mode,scale,basis,arrows:[{v:R,color:colors.r,label:"V′"}]});return;
      }
      let r,plane=null,segments=[],label="運算結果";
      if(type==="dot"){
        const d=dot(A,B),theta=angle(A,B);
        r=len(B)?mul(B,d/dot(B,B)):zero;
        const component=len(B)?d/len(B):null;
        output("Dot Product（純量）",fmt(d),"夾角："+(theta===null?"未定義":fmt(theta)+"°")+"　｜　Normalize 後 Dot："+(theta===null?"未定義":fmt(d/len(A)/len(B)))+"　｜　A 沿 B 的有向分量："+(component===null?"未定義":fmt(component)));
        q("[data-scalar-value]").textContent="運算結果：A · B = "+fmt(d)+"（純量）";
        q("[data-scalar-detail]").textContent=component===null?"B 為零向量，沒有投影方向。":"紫色箭頭表示投影；"+fmt(component)+" × |B| "+fmt(len(B))+" = "+fmt(d)+"。";
        segments=len(B)?[[A,r,colors.r]]:[];
        label="投影";
      }else if(type==="cross"){
        r=cross(A,B);plane=[zero,A,add(A,B),B];
        output("A × B（向量）",vec(r),"長度／平行四邊形面積："+fmt(len(r))+"　｜　A · (A × B) = "+fmt(dot(A,r))+"　｜　B · (A × B) = "+fmt(dot(B,r))+(len(r)===0?"　｜　無可用的垂直方向":""));
        label="A × B";
      }else{
        const op=q("[data-op]").value,f=q("[data-factor]").valueAsNumber;
        r=op==="sub"?sub(A,B):op==="add"?add(A,B):op==="scale"?mul(A,f):len(A)?mul(A,1/len(A)):zero;
        if(op==="sub")segments=[[B,A,colors.r]];
        if(op==="add"){plane=[zero,A,r,B]}
        output(op==="sub"?"A − B":op==="add"?"A + B":op==="scale"?"A × "+fmt(f):"Normalize A",vec(r),"A 長度："+fmt(len(A))+"　｜　B 長度："+fmt(len(B))+"　｜　結果長度："+fmt(len(r))+(op==="normalize"&&!len(A)?"　｜　零向量沒有可正規化的方向":""));
      }
      const points=[A,B,r,...(plane||[])],scale=extent(points,mode,camera);
      let arrows=[av,bv,{v:r,color:colors.r,label}];
      if(type==="dot"&&!len(B))arrows=[av,bv];
      draw("before",mode==="3D"?"3D 視角可旋轉；運算數值不變":mode+" 平面投影（垂直於平面的分量不顯示）",{mode,scale,arrows,plane,segments});
    }
    const plots=qa('[data-plot]');
    const canRotate=()=>q('[data-view]').value==="3D";
    const turn=(drag,x,y)=>{
      camera.yaw+=(x-drag.x)*.012;
      camera.pitch=Math.max(-1.45,Math.min(1.45,camera.pitch+(y-drag.y)*.012));
      drag.x=x;drag.y=y;render();
    };
    plots.forEach(plot=>{
      let drag=null,hold=null,touchStart=null;
      const stop=()=>{clearTimeout(hold);hold=null;drag=null;touchStart=null;plot.classList.remove("is-rotating")};
      plot.addEventListener("pointerdown",e=>{
        if(!canRotate()||e.pointerType!=="mouse"||e.button!==0)return;
        drag={x:e.clientX,y:e.clientY};plot.classList.add("is-rotating");plot.setPointerCapture(e.pointerId);e.preventDefault();
      });
      plot.addEventListener("pointermove",e=>{if(drag&&e.pointerType==="mouse"&&canRotate())turn(drag,e.clientX,e.clientY)});
      plot.addEventListener("pointerup",e=>{if(e.pointerType==="mouse")stop()});
      plot.addEventListener("pointercancel",e=>{if(e.pointerType==="mouse")stop()});
      plot.addEventListener("lostpointercapture",stop);
      plot.addEventListener("touchstart",e=>{
        stop();
        if(!canRotate()||e.touches.length!==1){stop();return}
        const t=e.touches[0];touchStart={id:t.identifier,x:t.clientX,y:t.clientY};
        hold=setTimeout(()=>{if(!canRotate()||!touchStart)return;drag={x:touchStart.x,y:touchStart.y};plot.classList.add("is-rotating")},450);
      },{passive:true});
      plot.addEventListener("touchmove",e=>{
        if(!canRotate()){stop();return}
        if(!touchStart||e.touches.length!==1){stop();return}
        const t=e.touches[0];if(t.identifier!==touchStart.id){stop();return}
        if(!drag){if(Math.hypot(t.clientX-touchStart.x,t.clientY-touchStart.y)>8)stop();return}
        e.preventDefault();turn(drag,t.clientX,t.clientY);
      },{passive:false});
      plot.addEventListener("touchend",stop);
      plot.addEventListener("touchcancel",stop);
      plot.addEventListener("contextmenu",e=>{if(canRotate())e.preventDefault()});
    });
    function applyRotation(){const deg=Number(q("[data-angle]").value);put("m",rot(q("[data-axis]").value,deg));q("[data-angle-label]").textContent=deg+"°";render()}
    root.addEventListener("input",e=>{
      if(matrix&&(e.target.matches("[data-angle]")||e.target.matches("[data-axis]"))){applyRotation();return}
      if(matrix&&e.target.matches('[data-kind="m"]'))q("[data-angle-label]").textContent="手動矩陣";
      render();
    });
    root.addEventListener("change",e=>{if(matrix&&e.target.matches("[data-axis]"))applyRotation();else render()});
    root.addEventListener("click",e=>{
      const btn=e.target.closest("button[data-preset]");if(!btn)return;
      const key=btn.dataset.preset;
      if(matrix){
        if(key==="z90"){q("[data-axis]").value="Z";q("[data-angle]").value=90;applyRotation();return}
        put("m",key==="scale"?[2,0,0,0,1,0,0,0,1]:key==="shear"?[1,1,0,0,1,0,0,0,1]:I);
        q("[data-angle]").value=0;q("[data-angle-label]").textContent=key==="identity"?"0°":"手動矩陣";
      }else if(key==="reset"){put("a",a);put("b",b);if(type==="vector"){q("[data-op]").value="sub";q("[data-factor]").value=2}}
      else if(key==="swap"){const A=get("a"),B=get("b");if([...A,...B].every(Number.isFinite)){put("a",B);put("b",A)}}
      else{put("a",[1,0,0]);put("b",key==="parallel"?[1,0,0]:key==="opposite"?[-1,0,0]:[0,1,0])}
      render();
    });
    render();
  }
  if(typeof module!=="undefined"&&module.exports){module.exports={rot,transform,dot,cross,len,add,sub,angle,project,extent,graph};return}
  const init=()=>document.querySelectorAll(".fx-math-lab[data-lab]").forEach(mount);
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",init);else init();
  if(typeof document$!=="undefined")document$.subscribe(init);
})();
