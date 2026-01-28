const API="http://localhost:8000";
let tab="generate",quizData=[],answers={};

function switchTab(t){tab=t;render();}
function render(){tab==="generate"?renderGenerate():renderHistory();}

function renderGenerate(){
document.getElementById("content").innerHTML=`
<input id=url placeholder="Wikipedia URL" style="width:70%;padding:10px">
<button onclick=generate()>Generate Quiz</button>
<div id=result></div>`}

async function generate(){
const url=document.getElementById("url").value;
const r=await fetch(`${API}/generate?url=${encodeURIComponent(url)}`,{method:"POST"});
const q=await r.json(); quizData=q.data.quiz; answers={};
let h=`<h2>${q.title}</h2><p>${q.summary}</p>`;
quizData.forEach((x,i)=>{
h+=`<div class=quiz-card><b>Q${i+1}. ${x.question}</b>
<div class=quiz-options>${x.options.map(o=>`
<label><input type=radio name=q${i} onchange="answers[${i}]='${o}'"> ${o}</label>`).join("")}</div></div>`});
h+=`<button onclick=submitQuiz()>Submit Quiz</button><div id=score></div>`;
document.getElementById("result").innerHTML=h}

function submitQuiz(){
let s=0; quizData.forEach((q,i)=>{if(answers[i]===q.answer)s++;});
let h=`<h3>Score: ${s}/${quizData.length}</h3>`;
quizData.forEach((q,i)=>{
const c=answers[i]===q.answer?"correct":"wrong";
h+=`<div class="quiz-card ${c}"><b>${q.question}</b>
<p>Your: ${answers[i]||"Not answered"}</p>
<p>Correct: ${q.answer}</p>
<p>${q.explanation}</p></div>`});
document.getElementById("score").innerHTML=h}

async function renderHistory(){
const r=await fetch(`${API}/history`); const hst=await r.json();
document.getElementById("content").innerHTML=hst.map(x=>
`<div><b>${x.title}</b> <button onclick="openModal(${x.id})">Details</button></div>`).join("")}

async function openModal(id){
const r=await fetch(`${API}/quiz/${id}`); const q=await r.json();
let h=`<h2>${q.title}</h2><p>${q.summary}</p>`;
q.data.quiz.forEach(x=>{h+=`<div class=quiz-card><b>${x.question}</b></div>`});
document.getElementById("modal-body").innerHTML=h;
document.getElementById("modal").classList.remove("hidden")}

function closeModal(){document.getElementById("modal").classList.add("hidden")}
render();
