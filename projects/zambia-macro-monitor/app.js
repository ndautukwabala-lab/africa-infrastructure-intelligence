const $ = id => document.getElementById(id);
const label={growth:"Real GDP growth (%)",inflation:"Consumer price inflation (%)",investment:"Fixed investment (% of GDP)"};
const years=[...new Set(SNAPSHOT.rows.map(r=>r.year))].sort((a,b)=>a-b);
const end=years.at(-1);
const peers=["BWA","NAM","TZA","ZAF"];
const lookup=new Map(SNAPSHOT.rows.map(r=>[r.country+":"+r.year,r]));
const get=(c,y,k)=>lookup.get(c+":"+y)?.[k]??null;
const median=a=>{a=a.filter(x=>x!==null).sort((a,b)=>a-b);return a.length?(a[Math.floor((a.length-1)/2)]+a[Math.floor(a.length/2)])/2:null};
const fmt=(v,s="%")=>v===null?"Not available":v.toFixed(1)+s;
const point=(x,y)=>x.toFixed(1)+","+y.toFixed(1);
function render(){
  const k=$("metric").value, comp=$("comparison").value;
  const rows=years.map(y=>{const usable=peers.map(c=>get(c,y,k)).filter(v=>v!==null);return {y,z:get("ZMB",y,k),b:comp==="median"?(usable.length>=3?median(usable):null):get(comp,y,k),n:usable.length}});
  const latest=rows.slice().reverse().find(r=>r.z!==null&&r.b!==null);
  const vintage=latest?.y??null;
  $("zambiaLabel").textContent=vintage===null?"Zambia":"Zambia · "+vintage;
  const compName=$("comparison").selectedOptions[0].textContent;
  $("zambia").textContent=fmt(latest?.z??null);
  $("peer").textContent=fmt(latest?.b??null);
  $("peerLabel").textContent=compName+(vintage===null?"":" · "+vintage);
  $("peerKey").textContent=compName;
  $("gap").textContent=!latest?"Not available":fmt(latest.z-latest.b," pp");
  $("chartTitle").textContent=label[k]+" · "+years[0]+"–"+end;
  const last=rows.at(-1);
  $("vintage").textContent=vintage===end?"Cards use the latest shared year.":vintage===null?"No shared year is available.":(last.z===null?"Zambia has no reported value for "+end+". ":"The selected benchmark is unavailable in "+end+". ")+"Cards compare "+vintage+" for both; newer peer values remain visible in the chart and table.";
  $("col").textContent=compName;
  $("records").innerHTML=rows.slice().reverse().map(r=>"<tr><th scope='row'>"+r.y+"</th><td>"+fmt(r.z)+"</td><td>"+fmt(r.b)+(comp==="median"?" ("+r.n+"/4)":"")+"</td></tr>").join("");
  const values=rows.flatMap(r=>[r.z,r.b]).filter(v=>v!==null);
  if(!values.length){$("plot").innerHTML="<text x='70' y='60'>No observations available</text>";return}
  const floor=Math.min(0,...values), ceiling=Math.max(1,...values);
  const step=Math.max(1,Math.ceil((ceiling-floor)/5));
  const lo=Math.floor(floor/step)*step, hi=Math.ceil(ceiling/step)*step;
  const sx=y=>52+(y-2015)*(504/(end-years[0])), sy=v=>211-(v-lo)/(hi-lo)*178;
  let svg="";
  for(let v=lo;v<=hi;v+=step){
    svg+="<path d='M52 "+sy(v)+"H556' stroke='"+(v===0?"#879e98":"#dce7e3")+"' fill='none'/><text x='45' y='"+(sy(v)+4)+"' text-anchor='end' font-size='13'>"+v+"%</text>";
  }
  for(const y of [2015,2018,2021,end]) svg+="<text x='"+sx(y)+"' y='235' text-anchor='middle' font-size='13'>"+y+"</text>";
  for(const [key,color,dash,name] of [["b","#a43e18","7 4",compName],["z","#006751","","Zambia"]]){
    let prev=false,d="",dots="";
    for(const r of rows){
      if(r[key]===null){prev=false;continue}
      d+=(prev?" L":" M")+point(sx(r.y),sy(r[key]));prev=true;
      dots+="<circle cx='"+sx(r.y)+"' cy='"+sy(r[key])+"' r='3.3' fill='"+color+"'><title>"+name+" "+r.y+": "+fmt(r[key])+"</title></circle>";
    }
    svg+="<path d='"+d+"' stroke='"+color+"' stroke-width='3' stroke-dasharray='"+dash+"' fill='none'/>"+dots;
  }
  $("plot").innerHTML=svg;
}
$("metric").addEventListener("change",render);
$("comparison").addEventListener("change",render);
render();

