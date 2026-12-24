const $=id=>document.getElementById(id)
const uk=document.documentElement.lang==="uk"
let unit=uk?"UAH":"USD", period="monthly"
const format=value=>new Intl.NumberFormat(uk?"uk-UA":"en-US",{style:"currency",currency:unit,minimumFractionDigits:value%100?2:0}).format(value/100)
function render(){
 const catalog=prices[unit], tiers=catalog.Business.tiers
 const seats=Number($("seats").value)
 const suffix=period==="yearly"?(uk?"/рік":"/year"):(uk?"/міс.":"/month")
 for(const b of document.querySelectorAll("[data-unit],#monthly,#yearly"))
  b.setAttribute("aria-pressed",b.dataset.unit===unit||b.id===period)
 $("heroPrice").textContent=format(catalog.Pro[period])+suffix
 $("Free").textContent=format(0)
 $("Pro").textContent=format(catalog.Pro[period])
 $("Business").textContent=format(tiers[0][period])
 $("suffix1").textContent=suffix
 $("suffix2").textContent=(uk?"/місце":"/seat")+suffix
 $("minus").disabled=seats<=5
 const valid=Number.isSafeInteger(seats)&&seats>=5&&Number.isSafeInteger(seats*tiers[0][period])
 let cost=0
 $("tiers").textContent=tiers.map((tier,i)=>{
  const end=tiers[i+1]?.from-1
  cost+=Math.max(0,Math.min(end||seats,seats)-tier.from+1)*tier[period]
  return tier.from+(end?"–"+end:"+")+" · "+format(tier[period])
 }).join(" / ")
 $("total").textContent=valid?(uk?"За команду ": "Team total ")+format(cost)+suffix:(uk?"Введіть цілу кількість від 5":"Enter a whole number from 5")
}
for(const b of document.querySelectorAll("[data-unit]")) b.onclick=()=>{unit=b.dataset.unit;render()}
for(const p of ["monthly","yearly"]) $(p).onclick=()=>{period=p;render()}
$("seats").oninput=render
for(const id of ["minus","plus"]) $(id).onclick=()=>{$("seats").value=Math.max(5,Math.trunc(Number($("seats").value))+(id==="plus"?1:-1));render()}
render()
const draft=$("output").textContent
let expanded=true
function preview(){
 $("output").textContent=expanded?draft:";reply"
 $("before").textContent=expanded?(uk?"↶ До вставки":"↶ Show before"):(uk?"Після вставки →":"Show after →")
}
$("before").onclick=()=>{expanded=!expanded;preview()}
preview()
const examples=[[";reply",draft],[";follow",uk?"Дякую за зустріч! Чи зручно у вівторок обговорити наступні кроки?":"Thanks for your time today. Would Tuesday work for a quick follow-up?"],[";sig",uk?"З повагою,\nОлена Коваль\nДизайнерка продуктів":"Best regards,\nMaya Chen\nProduct designer"]]
const editor=$("editor")
let index=0
function reset(){
 editor.value=""
 $("feedback").textContent=""
 editor.placeholder=examples[index][0]
 $("trigger").textContent=examples[index][0]
 for(const b of document.querySelectorAll("[data-index]")) b.setAttribute("aria-pressed",Number(b.dataset.index)===index)
 $("copy").disabled=true
}
for(const b of document.querySelectorAll("[data-index]")) b.onclick=()=>{index=Number(b.dataset.index);reset()}
$("reset").onclick=reset
$("run").onclick=()=>{editor.value=examples[index][1];$("copy").disabled=false;$("feedback").textContent=""}
editor.oninput=()=>{
 $("feedback").textContent=""
 if(editor.value===examples[index][0]) $("run").click()
 $("copy").disabled=!editor.value
}
$("copy").onclick=async()=>{
 try{await navigator.clipboard.writeText(editor.value);$("feedback").textContent=uk?"Скопійовано":"Copied"}
 catch{editor.select();$("feedback").textContent=uk?"Скопіюйте виділений текст вручну":"Copy the selected text manually"}
}
reset()
function menu(open){$("menu").setAttribute("aria-expanded",open);$("nav").classList.toggle("show",open)}
$("menu").onclick=()=>menu(!$("nav").classList.contains("show"))
$("nav").onclick=()=>menu(false)
document.addEventListener("keydown",e=>{if(e.key==="Escape")menu(false)})
