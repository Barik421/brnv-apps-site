import {comparison} from "./comparison.mjs"
export function page(lang, release, usd) {
 const uk=lang==="uk", t=(a,b)=>uk?a:b
 const icons={
 win:'<path fill="currentColor" stroke="none" d="M2 5l8-1v7H2zm10-1.3L22 2v9H12zM2 13h8v7l-8-1zm10 0h10v9l-10-1.7z"/>',
 chrome:'<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="4.3"/><path d="M12 7.7h9M8.3 14.2 3.8 6.4m12 7.6-4.6 8"/>',
 mail:'<rect x="2" y="5" width="20" height="14" rx="3"/><path d="m3 7 9 6 9-6"/>',
 check:'<path d="m5 12 4 4 10-10"/>',menu:'<path d="M3 7h18M3 17h18"/>',
 file:'<path d="M4 13v7h16v-7M12 3v12m-5-5 5 5 5-5"/>',
 folder:'<path d="M2 6q0-2 2-2h5l3 3h8q2 0 2 2v9q0 2-2 2H4q-2 0-2-2z"/>',
 user:'<circle cx="12" cy="7" r="4"/><path d="M4 21q0-8 8-8t8 8"/>',
 shield:'<path d="M12 2 3 6v5q1 7 9 11 8-4 9-11V6Z"/><path d="m8 11 3 3 5-5"/>',
 edit:'<path d="M3 21l5-1L21 7l-4-4L4 16zM14 6l4 4"/>',
 infinity:'<path d="M12 12C3 0-3 17 6 17c5 0 7-10 12-10 9 0 3 17-6 5Z"/>'
 }
 const icon=k=>`<svg aria-hidden="true" viewBox="0 0 24 24">${icons[k]}</svg>`
 const logo=`<a class="brand" href="#home"><i>Ⅰ</i><span>BRNV<small>Text Shortcuts</small></span></a>`
 const win=`<a class="btn red" href="#download">${icon("win")}${release?t("Завантажити для Windows","Download for Windows"):t("Windows · у розробці","Windows · In development")}</a>`
 const chrome=`<a class="btn" href="https://chromewebstore.google.com/detail/brnv-text-shortcuts/gknleebgchfajpjiijjmbbikfpdabmon" target="_blank" rel="noopener noreferrer">${icon("chrome")}${t("Додати до Chrome","Add to Chrome")}</a>`
 const why=t("Переваги","Benefits"), pricing=t("Тарифи","Pricing"), trial=t("Демо","Demo")
 const benefits=uk?[
 ["infinity","Вставляйте без ліміту","На Free доступні 40 активних шорткатів і 5 папок. Кількість вставок необмежена."],
 ["file","Заберіть свої шаблони із собою","Імпортуйте файли з Text Blaze, TextExpander, Raycast, Alfred і macOS. Записи можна перевірити до збереження."],
 ["shield","Працюйте без акаунта","Особисті шорткати доступні офлайн. Підключіть свій Google Drive, лише якщо потрібна синхронізація."],
 ["folder","Зберігайте контроль над бібліотекою","Експортуйте одну папку або все одразу. Видалені шорткати й папки можна відновити протягом 30 днів."],
 ["edit","Персоналізуйте одну відповідь","У Pro змінюйте ім’я, суму й статус перед вставкою. Шаблон зберігає оформлення й підтримує кілька тригерів."],
 ["user","Оновлюйте відповіді для всієї команди","У Business надавайте доступ до папки для використання або редагування. Зміни підтягуються автоматично."]
 ]:[
 ["infinity","Expand without counting","Free includes 40 active shortcuts and 5 folders. Use them as many times as you like."],
 ["file","Bring your existing library","Import from Text Blaze, TextExpander, Raycast, Alfred or macOS. Review entries before saving."],
 ["shield","Work without an account","Personal shortcuts work offline. Connect your own Google Drive only if you want to sync."],
 ["folder","Keep control of your library","Export one folder or everything. Restore deleted shortcuts and folders for 30 days."],
 ["edit","Personalize one reply","Fill in names, amounts and statuses with Pro. Keep rich formatting and use multiple triggers per template."],
 ["user","Update replies for the whole team","Business lets you choose who can use or edit each folder. Changes sync automatically."]]
 const lists=uk?[["40 активних шорткатів · 5 папок","Безлімітні вставки","Імпорт, експорт і Google Drive"],["Безлімітні шорткати й папки","Форматування та динамічні поля","Кілька тригерів і графіки"],["Усі можливості Pro","Спільні папки й права доступу","Запрошення поштою"]]:[["40 active shortcuts · 5 folders","Unlimited expansions","Import, export and Drive sync"],["Unlimited shortcuts and folders","Rich text and dynamic fields","Multiple triggers and charts"],["Everything in Pro","Shared folders and permissions","Email invitations"]]
 const card=(plan,i)=>`<article class="plan p${i}"><h3>${plan}</h3>
 <div class="price"><strong id="${plan}"></strong><small id="suffix${i}"></small></div>
 <ul>${lists[i].map(s=>`<li>${icon("check")}${s}</li>`).join("")}</ul>
${i===2?`<div class="calc"><label for="seats">${t("Місця","Seats")}</label><button id="minus" aria-label="${t("Зменшити","Decrease")}">−</button><input id="seats" type="number" min="5" value="5"><button id="plus" aria-label="${t("Збільшити","Increase")}">+</button></div><b id="total" aria-live="polite"></b>`:""}
 ${release?`<a class="btn" href="${i?'#trial':'#download'}">${[t("Почати безкоштовно","Get started free"),t("Спробувати Pro на 14 днів","Try Pro for 14 days"),t("Спробувати Business на 30 днів","Try Business for 30 days")][i]}</a>`:`<a class="btn" href="#compare">${t("Порівняти програми","Compare apps")} ↓</a>`}</article>`
 return `<header id="home"><div class="wrap bar">${logo}<nav id="nav"><a href="#why">${why}</a><a href="#pricing">${pricing}</a><a href="#compare">${t("Порівняння","Compare")}</a><a href="#platforms">Chrome</a><a href="#demo">${trial}</a><a href="#faq">FAQ</a></nav>
 <div class="langs"><a href="en.html" class="${uk?'':'on'}" lang="en">EN</a><a href="index.html" class="${uk?'on':''}" lang="uk">UA</a></div>
 <a href="#download" class="btn red">${icon('win')}${release?t("Завантажити","Download"):t("Платформи","Platforms")}</a><button aria-controls="nav" aria-expanded="false" id="menu" aria-label="${t('Меню','Menu')}">${icon('menu')}</button></div></header>
 <main><section class="wrap hero"><div><h1>${t("Кілька клавіш.<br>Готова відповідь.","A few keystrokes.<br>A complete reply.")}</h1>
 <p>${t("Перенесіть готові шорткати з TextExpander чи Text Blaze. Використовуйте їх у чатах, листах і документах навіть без інтернету.","Bring your shortcuts from TextExpander or Text Blaze. Reuse them in chats, emails and documents, even offline.")}</p>
 <a class="deal" href="#pricing">${t("40 шорткатів безкоштовно","40 shortcuts free")} <span>·</span> Pro <b id="heroPrice"></b> ↓</a>
 <div class="actions">${win}${chrome}</div><small>Windows 10 / 11 · x64 · ${t("Без обов’язкової реєстрації","No account required")}</small></div>
 <div class="mail panel"><div class="mailhead">${icon("mail")}<b>${t("Замовлення №4819 · Зміна адреси","Re: Order #4819 · Delivery update")}</b><small>${t("Чернетка","Draft")}</small></div>
 <div class="to">${t("Кому","To")} <span>maya.lin@example.org</span></div>
 <div class="body"><div class="tag"><code>;reply</code> ↓ <small>${t("Текст після вставки","Expanded reply")}</small></div>
 <div class="reply"><span id="output">${t("Вітаю, Має! Адресу доставки оновлено. Підтвердження надійде на вашу пошту.","Hi Maya, thanks for reaching out. I’ve updated your delivery address. You’ll receive a confirmation email shortly.")}</span><i></i></div>
 <div class="status"><small>● &nbsp;${t("Приклад","Example")}</small><button id="before"></button></div></div></div></section>
 <section class="why" id="why"><div class="wrap"><h2>${t("Чому варто перейти на Text Shortcuts?","Why switch to Text Shortcuts?")}</h2><div class="benefits">${benefits.map(([k,a,b])=>`<div>${icon(k)}<div><h3>${a}</h3><p>${b}</p></div></div>`).join("")}</div></div></section>
 <section id="pricing" class="paper"><div class="wrap">
 <div class="top"><h2>${t("Тарифи для Windows","Windows plans")}</h2><div class="controls"><div><button id="monthly">${t("На місяць","Monthly")}</button><button id="yearly">${t("На рік","Yearly")}</button></div><div>${['USD','EUR','UAH'].map(c=>`<button data-unit="${c}">${c}</button>`).join("")}</div></div></div>
 <div class="plans">${["Free","Pro","Business"].map(card).join("")}</div>
 <details><summary>${t("Як діють командні знижки?","How do team discounts work?")}</summary><p>${t("Від 5 місць. Знижка діє лише на місця у відповідному діапазоні. Ціна за кожне місце","Minimum 5 seats. Discounts apply only to seats within each band. Per-seat rates")} — <span id="tiers"></span>.</p></details>
 <p id="trial">${release?t("Попередні ціни. Оплату ще не підключено. Щоб спробувати Pro або Business (5 місць), відкрийте профіль у Windows, увійдіть через Google та виберіть доступний пробний період. Без картки й автопродовження.","Preview prices. Payments are not enabled. To try Pro or Business (5 seats), open Profile in Windows, sign in with Google and choose an available trial. No card or automatic renewal."):t("Windows-версія в розробці. Ціни попередні. Заплановані пробні періоди — 14 днів Pro та 30 днів Business на 5 місць. Оплату ще не підключено.","Windows is in development. Preview pricing with planned trials of 14 days for Pro and 30 days for Business (5 seats). Payments are not enabled.")} <a href="#download">${t("Доступність","Availability")} ↓</a></p></div></section>
${comparison(uk,usd)}
<section class="wrap pads" id="platforms"><h2>${t("Де ви друкуєте найчастіше?","Where do you type most?")}</h2><div class="pair">
 <article class="panel"><div class="mock"><small>${icon("chrome")} Chrome</small><p>${t("Дякую за зустріч! Повернуся з пропозицією завтра.","Thanks for your time today. I’ll send the proposal tomorrow.")}</p><code>;follow</code></div>
 <h3>${t("У браузері Chrome","In Chrome")}</h3><p>${t("Повторюйте готові відповіді у вебчатах і формах на підтримуваних сайтах. Програму Windows встановлювати не обов’язково.","Reuse replies in supported web chats and forms. The extension works independently of the Windows app.")}</p>${chrome}</article>
 <article class="panel"><div class="mock"><small>${icon("win")} Text Shortcuts</small><p><code>;reply</code> ${t("Зміна адреси","Delivery update")}</p><code>;refund</code> ${t("Повернення коштів","Refund approved")}</div>
 <h3>${t("У програмах Windows","Across Windows apps")}</h3><p>${t("Знайдіть відповідь за кількома словами через швидкий пошук. Зберігайте обране вгорі та призначайте свої гарячі клавіші.","Find a reply by searching for a few words. Pin favorites and set your own hotkeys for quick search and pause.")}</p>${win}</article></div></section>
 <section class="why"><div class="wrap pair feature"><div><code>Pro</code><h2>${t("Один шаблон для різних клієнтів","One template, a personal reply")}</h2><p>${t("Заповніть поля перед вставкою. Додайте дату, час або текст із буфера обміну. Початковий шаблон залишиться без змін.","Complete fields before expansion. Add a date, time or copied text while keeping the original template intact.")}</p></div>
 <div class="panel sample"><div class="tag"><b>B</b> <em>I</em> <u>U</u> <small>${t("Приклад шаблону","Example template")}</small></div><p><code>${t("Мая","Maya")}</code> <code>${t("450 ₴","$45")}</code> <code>${t("Схвалено","Approved")}</code></p>${t("Вітаю, Має! Повернення <strong>450 ₴</strong> схвалено.","Hi Maya, your <strong>$45</strong> refund has been approved.")}</div>
 <div><code>Business</code><h2>${t("Одна папка для всієї команди","One folder for the whole team")}</h2><p>${t("Запросіть колег поштою. Редактори оновлюють шаблони, а фахівці підтримки отримують нові відповіді автоматично.","Invite colleagues by email. Editors update templates and support agents receive the new replies automatically.")}</p><a href="#pricing">${t("Розрахувати ціну","Calculate team price")} ↑</a></div>
 <div class="panel sample">${icon("folder")} ${t("Підтримка клієнтів","Customer care")}<div class="person">Alex <code>${t("Може редагувати","Can edit")}</code></div><div class="person">Maya <code>${t("Може використовувати","Can use")}</code></div></div></div></section>
 <section id="demo" class="paper"><div class="wrap"><h2>${t("Спробуйте у браузері","Try a shortcut here")}</h2><p>${t("Наберіть тригер у полі або натисніть «Спробувати». Текст залишається в браузері.","Type the trigger below or press Try it. Text stays in your browser.")}</p>
 <div class="demo"><div class="controls"><div>${(uk?["Підтримка","Продажі","Підпис"]:["Support","Sales","Signature"]).map((s,i)=>`<button data-index="${i}">${s}</button>`).join("")}</div></div>
 <textarea id="editor" aria-label="${trial}" spellcheck="false"></textarea><div class="actions"><button id="run">${t("Спробувати","Try it")}</button><button id="reset">${t("Скинути","Reset")}</button><button id="copy">${t("Скопіювати текст","Copy text")}</button></div><small role="status" id="feedback"></small>
 <details><summary>${t("Як створити перший шорткат?","How do I create my first shortcut?")}</summary><p>${t("Скопіюйте відповідь. У Windows або Chrome створіть шорткат із тригером","Copy the reply. In Windows or Chrome create a shortcut with the trigger")} <code id="trigger"></code>. ${t("Вставте текст, збережіть і наберіть тригер у чернетці повідомлення. У режимі роздільника додайте пробіл.","Paste the text, save and type the trigger in a draft. Add a space in delimiter mode.")}</p></details></div></div></section>
 <section id="faq" class="wrap pads"><h2>${t("Часті запитання","Questions & answers")}</h2>
 ${(uk?[
 ["Як перенести мої шорткати?","У налаштуваннях Windows виберіть імпорт. Підтримуються Text Blaze (JSON v7 або CSV), TextExpander (CSV), Raycast (JSON), Alfred (.alfredsnippets) і заміни тексту macOS (XML .plist). Перед збереженням перевірте оформлення та команди інших програм."],
 ["Де зберігаються мої дані?","Особиста бібліотека зберігається на комп’ютері. Програма не шифрує локальну базу. Синхронізація з Google Drive підключається окремо. Дані профілю та спільні шаблони зберігаються на сервері сервісу."],
 ["Чи працюватиме вставка в кожному полі?","Захищені поля та окремі редактори можуть обмежувати вставку. У звичайних текстових полях оформлення не зберігається. Чутливі програми можна виключити."],
 ["Що буде після пробного періоду?","Особисті шорткати збережуться. На Free виберіть до 40 звичайних активних шорткатів і 5 папок. Для розширених функцій і спільних папок потрібен відповідний тариф."]]:
 [["How do I move my shortcuts?","Choose import in Windows settings. Supported sources include Text Blaze (JSON v7 or CSV), TextExpander (CSV), Raycast (JSON), Alfred (.alfredsnippets) and macOS text replacements (XML .plist). Review third-party commands and formatting before saving."],
 ["Where is my data stored?","Personal shortcuts stay on your computer. The local database is not encrypted by the app. Drive sync is optional. Profile data and shared templates are stored on the team service."],
 ["Does it work in every field?","Protected fields and some editors may limit insertion. Plain text fields discard formatting. You can exclude sensitive apps."],
 ["What happens after a trial?","Your personal shortcuts stay saved. Choose up to 40 eligible shortcuts and 5 folders on Free. Advanced tools and shared folders require the corresponding plan."]]).map(([q,a])=>`<details><summary>${q}</summary><p>${a}</p></details>`).join("")}</section>
 <section id="download" class="why"><div class="wrap"><h2>${t("Text Shortcuts для Windows","Text Shortcuts for Windows")}</h2>
 ${release?`<p>Windows 10 / 11 · x64 · v${release.version} · ${(release.bytes/1048576).toFixed(1)} MB</p><p>${t("Локальна тестова збірка без цифрового підпису. Розпакуйте ZIP та запустіть Brnv.Desktop.exe.","Local unsigned preview. Unzip the folder and run Brnv.Desktop.exe.")}</p><div class="actions"><a class="btn red" href="Text-Shortcuts-win-x64.zip" download>${icon("file")}${t("Завантажити ZIP","Download ZIP")}</a>${chrome}</div><details><summary>SHA-256</summary><p>${release.sha256}</p></details>`:`<p>${t("Завантаження для Windows готується.","Windows download is being prepared.")}</p>${chrome}`}</div></section></main>
 <footer class="wrap">${logo}<a href="https://brnvapps.com/${uk?'uk/':''}">BRNV Apps</a><a href="https://brnvapps.com/${uk?'uk/':''}privacy.html">${t("Приватність сайту","Site privacy")}</a><a href="#pricing">${pricing}</a><a href="#platforms">Chrome</a><a href="#compare">${t("Порівняння","Compare")}</a><a href="#faq">FAQ</a><a href="#home">↑ ${t("Нагору","Top")}</a></footer>`
}
