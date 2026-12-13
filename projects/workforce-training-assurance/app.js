const $=id=>document.getElementById(id);
const statuses=["Current","Due in 30 days","Expired","Missing","Unknown expiry"];
const valid=r=>r.status==="Current"||r.status==="Due in 30 days";
function render(){
  const team=$("team").value, status=$("status").value;
  const rows=ASSESSMENT.filter(r=>!team||r.team===team);
  const people=new Map();
  for(const r of rows) people.set(r.id,(people.get(r.id)??true)&&valid(r));
  const rates=rows.filter(valid).length/rows.length*100;
  $("coverage").textContent=rates.toFixed(1)+"%";
  $("ready").textContent=Array.from(people.values()).filter(Boolean).length+" / "+people.size;
  $("missing").textContent=rows.filter(r=>r.status==="Missing").length;
  $("due").textContent=rows.filter(r=>r.status==="Due in 30 days").length;
  $("breakdown").innerHTML=statuses.map(s=>{const n=rows.filter(r=>r.status===s).length;return "<tr><th scope='row'>"+s+"</th><td><meter min='0' max='"+rows.length+"' value='"+n+"' aria-label='"+s+" share'></meter></td><td>"+n+" / "+rows.length+"</td></tr>"}).join("");
  const table=rows.filter(r=>status?r.status===status:r.status!=="Current");
  $("count").textContent=table.length+" matching requirements; showing up to 15. Team KPIs are not changed by the review filter.";
  $("records").innerHTML=table.slice(0,15).map(r=>"<tr><th scope='row'>"+r.id+"</th><td>"+r.role+"</td><td>"+r.skill+"</td><td>"+r.status+"</td><td>"+(r.expires_on??"Not on file")+"</td></tr>").join("")||"<tr><td colspan='5'>No matching rows</td></tr>";
}
$("team").addEventListener("change",render);
$("status").addEventListener("change",render);
render();

