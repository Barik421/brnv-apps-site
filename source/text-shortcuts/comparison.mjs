// Review each linked vendor page before changing the verification date.
export function comparison(uk, usd) {
 const t=(a,b)=>uk?a:b
 const unknown=t("Ліміт не зазначено","No limit stated")
 const open=t("Відкритий код","Open source")
 const money=cents=>"$"+(cents/100).toFixed(2)
 const columns=uk?["Продукт","Безкоштовний план","За місяць","За рік","Можливості"]:
 ["Product","Free plan","Monthly","Yearly","Highlights"]
 const products=[
  ["BRNV Text Shortcuts","#pricing",t("Тарифи","Plans"),
   t(usd.Free.limits.activeShortcuts+" активних · 5 папок","40 active · 5 folders"),
   money(usd.Pro.monthly),money(usd.Pro.yearly),
   t("Офлайн без акаунта, імпорт із 5 джерел, синхронізація з власним Google Drive.","Offline without an account, import from five sources and sync with your own Google Drive.")],
  ["TextExpander","https://textexpander.com/pricing","",
   t("5 активних · зберігання без ліміту","5 active · unlimited storage of snippets"),"$6.00","$60.00",
   t("Заміна одного активного шортката раз на два тижні на Free. У Pro є вкладені шаблони й обчислення дат.","One active snippet swap every two weeks on Free. Pro includes nested snippets and date math.")],
  ["Text Blaze","https://blaze.today/plans/","",
   t("Кількість обмежена, число не вказано","Limited, count unspecified"),"$3.49","$35.88",
   t("У Pro є форми, умовні правила, зображення й таблиці.","Pro includes forms, conditional logic, images and tables.")],
  ["Espanso","https://espanso.org/","",unknown,"$0","$0",
   t("Форми, скрипти й налаштування у файлах. Windows, Linux і macOS.","Forms, scripts and file-based configuration on Windows, Linux and macOS.")],
  ["Beeftext","https://beeftext.org/","",unknown,"$0","$0",
   t("Заміна ключових слів через буфер обміну в програмах Windows.","Keyword expansion in Windows apps with copy and paste support.")]
 ]
 const render=([name,url,,limit,month,year,features],index)=>{
   const cells=[limit,month,year,features]
   return `<tr><th scope="row"><a href="${url}">${name} ${index?'↗':'↑'}</a>
   <small>${index===0?t("Попередні ціни","Preview pricing"):index>=3?open:"Free / Pro"}</small></th>
   ${cells.map((v,i)=>`<td><span>${columns[i+1]}</span>${v}</td>`).join("")}</tr>`
 }
 return `<section id="compare" class="wrap pads">
 <h2>${t("Порівняння з іншими програмами","Compare text expanders")}</h2>
 <p>${t("Ціна для однієї людини в доларах США. Порівнюємо окремий місяць і повну вартість року за річної оплати.","Individual prices in USD. Compare one month on monthly billing with the full cost of a year on annual billing.")}</p>
 <table aria-label="${t("Порівняння тарифів та функцій","Pricing and feature comparison")}">
 <thead><tr>${columns.map((c,i)=>`<th scope="col">${i===2?t("За місяць","Monthly"):i===3?t("За рік","Yearly"):c}</th>`).join("")}</tr></thead>
 <tbody>${products.map(render).join("")}</tbody></table>
 <small>${t("Перевірено 24 грудня 2026 року. Назви ведуть до джерел. Для платних планів наведено Pro, для відкритих програм — вартість використання. Якщо ліміт не зазначено, ми не припускаємо, що він відсутній.","Checked December 24, 2026. Product names link to sources. Prices cover Pro for paid options and standard use for open-source tools. An unspecified limit does not imply unlimited use.")}
 <a href="https://dashboard.blaze.today/upgrade_pro">${t("Річна ціна Text Blaze","Text Blaze annual price")} ↗</a></small>
 </section>`
}
