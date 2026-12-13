const cases = [
 ["Base",7000,.10,1,0], ["Low dispatch",4500,.20,1,0],
 ["Cost and delay stress",7000,.10,1.25,2], ["Combined downside",4500,.20,1.25,2]
];
const $=id=>document.getElementById(id);
const money=x=>new Intl.NumberFormat("en",{style:"currency",currency:"USD",maximumFractionDigits:1}).format(x);
function model(rate,value,[name,mwh,overlap,mult,delay]){
 const f=Array.from({length:20},(_,t)=>(1+rate)**(-1-t-delay)).reduce((a,b)=>a+b,0);
 const kwh=mwh*1000*(1-overlap), cost=20000000*mult+500000*f;
 return {name,enpv:kwh*value*f-cost,breakEven:cost/(kwh*f),mwh:kwh/1000,threshold:cost/(1000*f*value)};
}
function render(){
 const value=Number($("value").value), rate=Number($("rate").value);
 $("price").textContent=money(value)+" / kWh";
 $("rows").innerHTML=cases.map(c=>{
   const r=model(rate,value,c);
   const number=x=>Math.round(x).toLocaleString("en");
   return "<tr><th scope='row'>"+r.name+"</th><td>"+number(r.mwh)+"</td><td>"+money(r.enpv/1e6)+"m</td><td>$"+r.breakEven.toFixed(2)+"</td><td>"+number(r.threshold)+"</td></tr>";
 }).join("");
}
$("value").addEventListener("input",render);
$("rate").addEventListener("change",render);
render();
