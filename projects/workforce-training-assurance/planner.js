const $=id=>document.getElementById(id);
function render(){
 const team=$("team").value;
 const seats=Math.min(40,Math.max(0,Math.floor(Number($("seats").value)||0)));
 const queue=QUEUE.filter(r=>r.team===team);
 const chosen=queue.slice(0,seats);
 $("booked").textContent=chosen.length+" / "+seats;
 $("blocked").textContent=queue.slice(seats).filter(r=>r.status==="Expired"||r.status==="Missing").length;
 $("verify").textContent=UNVERIFIED.filter(r=>r.team===team).length;
 $("queue").innerHTML=chosen.map(r=>"<tr><td>"+r.team_rank+"</td><th scope='row'>"+r.id+"</th><td>"+r.skill+"</td><td>"+r.status+"</td><td>"+r.proposed_action+"</td></tr>").join("")||"<tr><td colspan='5'>No provisional slots assigned.</td></tr>";
}
$("team").addEventListener("change",render);
$("seats").addEventListener("input",render);
render();
