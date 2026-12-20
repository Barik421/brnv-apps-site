#!/usr/bin/env python3
"""Builds the BRNV Apps brand book (HTML -> PDF) and store templates."""
import re, os

B = '/home/claude/brand'
ICONS = '/home/claude/brnv-apps-site/source/node_modules/lucide-static/icons'
FONTS = '/home/claude/brnv-apps-site/source/fonts'

def svg_file(name, **attrs):
    s = open(f'{B}/svg/{name}').read().strip()
    a = ' '.join(f'{k.replace("_", "-")}="{v}"' for k, v in attrs.items())
    return s.replace('<svg ', f'<svg {a} ', 1)

def inner(name):
    return re.sub(r'^<svg[^>]*>|</svg>$', '', open(f'{B}/svg/{name}').read().strip())

def glyph(name, color, size, sw=2):
    s = open(f'{ICONS}/{name}.svg').read()
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S).strip()
    s = re.sub(r'<svg[^>]*>', f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">', s, count=1)
    return s

MARK = inner('brnv-mark-dark.svg')
MARK_S = inner('brnv-mark-small-dark.svg')

def marker(size=26):
    """Brand marker used in the corner of product icons: teal tile with a code chevron."""
    return f'<svg width="{size}" height="{size}" viewBox="0 0 26 26"><rect width="26" height="26" rx="7" fill="#2DD4BF"/><polyline points="10,7 17,13 10,19" fill="none" stroke="#0E0C17" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def app_icon(glyph_name, color, size=150):
    g = glyph(glyph_name, color, int(size * 0.46), 2.2)
    m = int(size * 0.2)
    return f'''<div class="appicon" style="width:{size}px;height:{size}px;border-radius:{int(size*0.225)}px">
      <div class="aglyph">{g}</div><div class="amark" style="right:{int(size*0.09)}px;bottom:{int(size*0.09)}px">{marker(m)}</div></div>'''

PRODUCTS = [
    ('BRNV Currency Converter', 'arrow-left-right', '#7F77DD', 'Фіолетовий', 'Violet'),
    ('BRNV Audio Looper', 'audio-waveform', '#5AB0FF', 'Небесний', 'Sky'),
    ('BRNV Text Shortcuts', 'text-cursor-input', '#FF8A65', 'Кораловий', 'Coral'),
    ('Family Call Reminder', 'phone-call', '#2DD4BF', 'Бірюзовий', 'Teal'),
]

COLORS = [
    ('Midnight', '#0E0C17', '14, 12, 23', 'Основний фон, текст на акцентних кнопках', '#F2F0FF'),
    ('Surface', '#1A1728', '26, 23, 40', 'Картки, панелі, фон іконок застосунків', '#F2F0FF'),
    ('Line', '#2E2A48', '46, 42, 72', 'Рамки, роздільники', '#F2F0FF'),
    ('Violet', '#7F77DD', '127, 119, 221', 'Головний акцент: кнопки, посилання, знак', '#0E0C17'),
    ('Teal', '#2DD4BF', '45, 212, 191', 'Другий акцент: «доступно», успіх, маркер бренду', '#0E0C17'),
    ('Lavender', '#A9A3E8', '169, 163, 232', 'Другорядний текст', '#0E0C17'),
    ('Snow', '#F2F0FF', '242, 240, 255', 'Основний текст на темному', '#0E0C17'),
]

def font_face():
    out = []
    for fam, name, w in [('inter', 'Inter', '100 900'), ('manrope', 'Manrope', '200 800')]:
        for sub in ['latin', 'latin-ext', 'cyrillic']:
            out.append(f"@font-face{{font-family:'{name}';font-weight:{w};src:url(file://{FONTS}/{fam}-{sub}-wght-normal.woff2) format('woff2')}}")
    return '\n'.join(out)

CSS = font_face() + '''
@page{size:1280px 800px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,sans-serif;color:#F2F0FF;background:#0E0C17;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:1280px;height:800px;padding:64px 80px;position:relative;overflow:hidden;page-break-after:always;background:#0E0C17;display:flex;flex-direction:column}
.page:last-child{page-break-after:auto}
h1{font-family:Manrope;font-weight:800;font-size:72px;letter-spacing:-2px;line-height:1.02}
h2{font-family:Manrope;font-weight:800;font-size:44px;letter-spacing:-1px;line-height:1.1;margin-bottom:10px}
h3{font-family:Manrope;font-weight:700;font-size:20px;margin-bottom:8px}
p,li{font-size:16px;line-height:1.6;color:#A9A3E8}
.kicker{font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:#2DD4BF;margin-bottom:14px;font-weight:600}
.foot{position:absolute;left:80px;right:80px;bottom:34px;display:flex;justify-content:space-between;font-size:12px;color:#6E6A94}
.lead{font-size:20px;line-height:1.5;color:#A9A3E8;max-width:860px}
.grid{display:grid;gap:20px}
.card{background:#1A1728;border:1px solid #2E2A48;border-radius:16px;padding:24px}
.tag{display:inline-block;font-size:12px;padding:4px 10px;border-radius:99px;background:#282344;color:#A9A3E8;margin-right:6px}
ul{padding-left:18px}li{margin:4px 0}
.ok{color:#2DD4BF;font-weight:600}.no{color:#FF8A8A;font-weight:600}
.sw{border-radius:14px;height:120px;padding:14px;display:flex;flex-direction:column;justify-content:flex-end;font-size:13px}
.mono{font-family:ui-monospace,Menlo,monospace}
.appicon{position:relative;background:#1A1728;border:1px solid #2E2A48;display:flex;align-items:center;justify-content:center}
.amark{position:absolute;line-height:0}
.aglyph{line-height:0}
table{border-collapse:collapse;width:100%}td,th{text-align:left;padding:9px 10px;border-bottom:1px solid #2E2A48;font-size:14px;color:#A9A3E8;vertical-align:top}th{color:#F2F0FF;font-weight:600}
.dont{position:relative;background:#1A1728;border:1px solid #2E2A48;border-radius:14px;height:150px;display:flex;align-items:center;justify-content:center;overflow:hidden}
.dont .x{position:absolute;top:10px;right:12px;width:26px;height:26px;border-radius:50%;background:#FF6B6B;color:#0E0C17;font-weight:800;display:flex;align-items:center;justify-content:center;font-size:15px}
.cap{font-size:13px;color:#A9A3E8;margin-top:8px}
'''

def foot(n, title):
    return f'<div class="foot"><span>BRNV Apps · Брендбук v1.0</span><span>{n:02d} · {title}</span></div>'

def horiz(color='dark', h=64):
    return svg_file(f'brnv-logo-horizontal-{color}.svg', height=h)

pages = []

# 1 Cover
pages.append(f'''<section class="page" style="justify-content:space-between;background:radial-gradient(60% 70% at 80% 30%,rgba(127,119,221,.28),transparent 70%),#0E0C17">
  <div>{horiz('dark', 56)}</div>
  <div><p class="kicker">Брендбук · версія 1.0 · грудень 2026</p>
  <h1>Any idea.<br>Any platform.</h1>
  <p class="lead" style="margin-top:22px">Правила, за якими виглядає все, що робить BRNV Apps: сайт, застосунки, сторінки в магазинах і соцмережі.</p></div>
  <div style="display:flex;gap:10px"><span class="tag">Android</span><span class="tag">iOS</span><span class="tag">Windows</span><span class="tag">macOS</span><span class="tag">Web</span></div>
</section>''')

# 2 Brand
pages.append(f'''<section class="page"><p class="kicker">01 · Бренд</p><h2>Хто ми</h2>
<p class="lead">BRNV Apps — студія розробки. Ми створюємо власні продукти й беремося за проєкти клієнтів — від ідеї до опублікованого застосунку на будь-якій платформі.</p>
<div class="grid" style="grid-template-columns:1fr 1fr 1fr;margin-top:34px">
 <div class="card"><h3>Назва</h3><p><b style="color:#F2F0FF">BRNV Apps</b> — завжди так: BRNV великими, Apps з великої. Не «Brnv», не «BRNV apps», не «BRNVApps».</p></div>
 <div class="card"><h3>Слоган</h3><p><b style="color:#F2F0FF">Any idea. Any platform.</b><br>Будь-яка ідея. Будь-яка платформа.<br><br>Завжди дві фрази з крапками, без змін слів.</p></div>
 <div class="card"><h3>Позиціювання</h3><p>Студія, а не фрилансер: «ми», «студія», «команда». Не «інді», не «я роблю апки».</p></div>
</div>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:20px">
 <div class="card"><h3>Тон текстів</h3><ul><li>Коротко й упевнено: одна думка — одне речення.</li><li>Конкретика замість епітетів: «77 валют і 19 криптовалют», а не «величезний вибір».</li><li>Без вигаданих цифр, відгуків і клієнтів.</li></ul></div>
 <div class="card"><h3>Назви продуктів</h3><ul><li>Формат: <b style="color:#F2F0FF">BRNV + що робить</b> — BRNV Currency Converter, BRNV Audio Looper, BRNV Text Shortcuts.</li><li>Скорочено в меню й іконках: Converter, Looper, Shortcuts.</li><li>Family Call Reminder поки виняток — вирішити до релізу.</li></ul></div>
</div>{foot(2,'Бренд')}</section>''')

# 3 Logo anatomy
pages.append(f'''<section class="page"><p class="kicker">02 · Логотип</p><h2>Знак: платформи + код</h2>
<div style="display:flex;gap:56px;align-items:center;margin-top:24px">
 <div class="card" style="padding:44px;line-height:0"><svg width="300" height="300" viewBox="0 0 64 64">{MARK}</svg></div>
 <div style="flex:1">
  <p class="lead" style="margin-bottom:24px">Чотири плитки — це платформи, для яких ми робимо продукти. Стрілки <span class="mono" style="color:#F2F0FF">&lt; &gt;</span> у двох плитках — код. Разом знак читається як «пишемо код під будь-яку платформу».</p>
  <table><tr><th>Елемент</th><th>Значення</th><th>Колір</th></tr>
  <tr><td>Плитка зі стрілкою «&lt;»</td><td>Початок: ідея, код</td><td>Violet #7F77DD</td></tr>
  <tr><td>Дві контурні плитки</td><td>Платформи, що чекають на продукт</td><td>Violet, контур</td></tr>
  <tr><td>Плитка зі стрілкою «&gt;»</td><td>Результат: запущений продукт</td><td>Teal #2DD4BF</td></tr>
  <tr><td>Напис «BRNV Apps»</td><td>Manrope ExtraBold, у кривих</td><td>Snow #F2F0FF</td></tr></table>
 </div></div>{foot(3,'Логотип')}</section>''')

# 4 Versions
pages.append(f'''<section class="page"><p class="kicker">02 · Логотип</p><h2>Версії</h2>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:18px">
 <div><div class="card" style="height:150px;display:flex;align-items:center;justify-content:center;background:#0E0C17">{horiz('dark',60)}</div><p class="cap">Основна · на темному · <span class="mono">brnv-logo-horizontal-dark</span></p></div>
 <div><div class="card" style="height:150px;display:flex;align-items:center;justify-content:center;background:#F6F5FF;border-color:#DAD5EE">{horiz('light',60)}</div><p class="cap">На світлому · <span class="mono">brnv-logo-horizontal-light</span></p></div>
 <div><div class="card" style="height:150px;display:flex;align-items:center;justify-content:center;background:#7F77DD;border:0">{horiz('white',60)}</div><p class="cap">Одноколірна біла · на фото й кольорі · <span class="mono">-white</span></p></div>
 <div><div class="card" style="height:150px;display:flex;align-items:center;justify-content:center;background:#FFFFFF;border:0">{horiz('black',60)}</div><p class="cap">Одноколірна темна · друк, документи · <span class="mono">-black</span></p></div>
</div>
<div style="display:flex;gap:20px;margin-top:22px;align-items:center">
 <div class="card" style="line-height:0;padding:18px"><svg width="72" height="72" viewBox="0 0 64 64">{MARK}</svg></div><p style="width:230px">Знак окремо — коли назва вже є поруч або місця мало.</p>
 <div class="card" style="line-height:0;padding:18px"><svg width="72" height="72" viewBox="0 0 64 64">{MARK_S}</svg></div><p style="width:300px">Малий знак — для 48 px і менше: суцільні плитки, товщі стрілки. Фавікон, вкладки, малі аватарки.</p>
</div>{foot(4,'Версії логотипа')}</section>''')

# 5 Clear space + min size
pages.append(f'''<section class="page"><p class="kicker">02 · Логотип</p><h2>Вільне поле й мінімальний розмір</h2>
<div style="display:flex;gap:48px;margin-top:22px;align-items:flex-start">
 <div class="card" style="width:560px;height:330px;display:flex;align-items:center;justify-content:center;background:#0E0C17">
  <div style="position:relative;padding:24px;border:1.5px dashed #6E6A94;border-radius:6px;line-height:0">
   <div style="position:absolute;left:0;top:0;width:24px;height:24px;background:rgba(45,212,191,.3)"></div>
   <div style="position:absolute;right:0;bottom:0;width:24px;height:24px;background:rgba(45,212,191,.3)"></div>
   <span style="position:absolute;left:6px;top:-20px;font-size:12px;line-height:1;color:#2DD4BF">X</span>
   {horiz('dark',60)}
  </div>
 </div>
 <div style="flex:1">
  <h3>Вільне поле = X</h3><p>X — ширина однієї плитки знака (≈ 40% його висоти). З усіх боків логотипа нічого не ставимо ближче, ніж на X: ні текст, ні краї екрана, ні інші логотипи.</p>
  <h3 style="margin-top:26px">Мінімальні розміри</h3>
  <table><tr><th>Версія</th><th>Екран</th><th>Друк</th></tr>
  <tr><td>Горизонтальний логотип</td><td>120 px завширшки</td><td>30 мм</td></tr>
  <tr><td>Знак</td><td>48 px</td><td>12 мм</td></tr>
  <tr><td>Малий знак</td><td>16 px</td><td>5 мм</td></tr></table>
 </div></div>{foot(5,'Вільне поле')}</section>''')

# 6 Don'ts
def dont(content, cap):
    return f'<div><div class="dont"><span class="x">✕</span>{content}</div><p class="cap">{cap}</p></div>'
h = horiz('dark', 44)
pages.append(f'''<section class="page"><p class="kicker">02 · Логотип</p><h2>Так не можна</h2>
<div class="grid" style="grid-template-columns:repeat(3,1fr);margin-top:18px">
 {dont(f'<div style="transform:scaleX(1.45)">{h}</div>', 'Розтягувати чи стискати')}
 {dont(f'<div style="transform:rotate(-14deg)">{h}</div>', 'Повертати й нахиляти')}
 {dont(f'<div style="filter:hue-rotate(150deg) saturate(1.6)">{h}</div>', 'Міняти кольори знака')}
 {dont(f'<div style="filter:drop-shadow(0 6px 6px #000) drop-shadow(0 0 12px #7F77DD)">{h}</div>', 'Додавати тіні, світіння, обводки')}
 {dont(f'<div style="position:absolute;inset:0;background:repeating-linear-gradient(45deg,#FF8A65 0 14px,#5AB0FF 14px 28px)"></div><div style="position:relative">{h}</div>', 'Ставити на строкатий фон')}
 {dont(f'<div style="display:flex;align-items:center;gap:12px"><svg width="44" height="44" viewBox="0 0 64 64">{MARK}</svg><span style="font-family:Georgia,serif;font-size:30px;font-style:italic">Brnv apps</span></div>', 'Змінювати шрифт і написання назви')}
</div>{foot(6,'Заборони')}</section>''')

# 7 Colors
sw = ''.join(f'<div><div class="sw" style="background:{hx};color:{tc};border:1px solid #2E2A48"><b style="font-size:15px">{n}</b><span class="mono">{hx}</span></div><p class="cap" style="font-size:12px">RGB {rgb}<br>{use}</p></div>' for n, hx, rgb, use, tc in COLORS)
pages.append(f'''<section class="page"><p class="kicker">03 · Кольори</p><h2>Палітра</h2>
<p class="lead">Темна тема — основна. Фіолетовий — головний акцент, бірюзовий — лише для коротких сигналів.</p>
<div class="grid" style="grid-template-columns:repeat(7,1fr);gap:14px;margin-top:26px">{sw}</div>
<h3 style="margin-top:26px">Пропорції на екрані</h3>
<div style="display:flex;height:34px;border-radius:10px;overflow:hidden;border:1px solid #2E2A48">
 <div style="flex:60;background:#0E0C17"></div><div style="flex:25;background:#1A1728"></div><div style="flex:10;background:#7F77DD"></div><div style="flex:5;background:#2DD4BF"></div></div>
<p class="cap">60% фон · 25% поверхні · 10% фіолетовий · 5% бірюзовий. На світлому фоні: фіолетовий #5B52B8, бірюзовий #14B8A6, фон #F6F5FF.</p>
{foot(7,'Кольори')}</section>''')

# 8 Typography
pages.append(f'''<section class="page"><p class="kicker">04 · Шрифти</p><h2>Типографіка</h2>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:18px">
 <div class="card"><p class="tag">Заголовки</p><div style="font-family:Manrope;font-weight:800;font-size:64px;letter-spacing:-1.5px;margin:14px 0 6px">Manrope</div>
 <p>ExtraBold 800 · Bold 700. Щільний трекінг (−1…−2% для великих розмірів). Латиниця й кирилиця. Безкоштовний (Google Fonts, OFL).</p>
 <div style="font-family:Manrope;font-weight:800;font-size:30px;margin-top:14px;color:#F2F0FF">Будь-яка ідея. Any platform.</div></div>
 <div class="card"><p class="tag">Текст і інтерфейс</p><div style="font-family:Inter;font-weight:600;font-size:64px;letter-spacing:-1px;margin:14px 0 6px">Inter</div>
 <p>Regular 400 · Medium 500 · SemiBold 600. Для тексту, кнопок, підписів і інтерфейсу застосунків. Безкоштовний (OFL).</p>
 <div style="font-family:Inter;font-size:18px;margin-top:14px;color:#F2F0FF;line-height:1.5">Проєктуємо, розробляємо та запускаємо застосунки — від першого ескізу до публікації.</div></div>
</div>
<table style="margin-top:22px"><tr><th>Роль</th><th>Шрифт</th><th>Розмір / висота рядка</th><th>Де</th></tr>
<tr><td>Дисплей</td><td>Manrope 800</td><td>64 / 70 (мобільний 38 / 44)</td><td>Головний заголовок, обкладинки</td></tr>
<tr><td>Заголовок розділу</td><td>Manrope 800</td><td>44 / 50 (мобільний 30 / 36)</td><td>Розділи сайту, слайди</td></tr>
<tr><td>Текст</td><td>Inter 400</td><td>18 / 28 · 15 / 24</td><td>Описи, абзаци</td></tr>
<tr><td>Кнопки й підписи</td><td>Inter 600 / 500</td><td>14 / 20 · 12 / 16</td><td>Кнопки, бейджі, мітки</td></tr></table>
{foot(8,'Типографіка')}</section>''')

# 9 App icon system
icons = ''.join(f'<div style="text-align:center">{app_icon(g, c, 150)}<p class="cap" style="margin-top:12px"><b style="color:#F2F0FF">{n.replace("BRNV ","")}</b><br>{ua} {c}</p></div>' for n, g, c, ua, en in PRODUCTS)
pages.append(f'''<section class="page"><p class="kicker">05 · Іконки застосунків</p><h2>Одна сімʼя іконок</h2>
<p class="lead">Кожен продукт має свій колір і символ, але всі іконки збудовані за одним шаблоном, тому разом виглядають як студія.</p>
<div style="display:flex;gap:46px;margin-top:30px;justify-content:center">{icons}</div>
<div class="grid" style="grid-template-columns:1fr 1fr 1fr;margin-top:30px">
 <div class="card"><h3>Фон</h3><p>Surface #1A1728 з ледь помітною рамкою. Без градієнтів і фото.</p></div>
 <div class="card"><h3>Символ продукту</h3><p>Лінійна піктограма в кольорі продукту, ≈ 46% ширини іконки, по центру. Лінії округлі, товщина ≈ 9% символу.</p></div>
 <div class="card"><h3>Маркер BRNV</h3><p>Бірюзова плитка зі стрілкою «&gt;» у правому нижньому куті, ≈ 20% ширини. Це спільна ознака всіх продуктів.</p></div>
</div>{foot(9,'Іконки застосунків')}</section>''')

# 10 Platform specs
pages.append(f'''<section class="page"><p class="kicker">05 · Іконки застосунків</p><h2>Вимоги платформ</h2>
<p class="lead">Малюємо одну іконку 1024 × 1024 за шаблоном, далі експортуємо під кожен магазин.</p>
<table style="margin-top:22px"><tr><th>Платформа</th><th>Що потрібно</th><th>Особливості</th></tr>
<tr><td><b style="color:#F2F0FF">iOS / App Store</b></td><td>1024 × 1024 PNG</td><td>Без прозорості й без заокруглень — iOS сама обрізає кути. Тому фон на весь квадрат.</td></tr>
<tr><td><b style="color:#F2F0FF">Android / Google Play</b></td><td>Адаптивна іконка 108 dp + іконка для Play 512 × 512 PNG</td><td>Передній план і фон окремо. Усе важливе — в центральному колі 66 dp; маркер BRNV теж має влізти в це коло.</td></tr>
<tr><td><b style="color:#F2F0FF">Windows / Microsoft Store</b></td><td>MSIX: Square44, Square150, Wide310×150, StoreLogo у масштабах 100–400%</td><td>Символ без фону-квадрата на малих розмірах (taskbar), з фоном — на плитках.</td></tr>
<tr><td><b style="color:#F2F0FF">macOS</b></td><td>1024 × 1024, тіло іконки 824 × 824 з заокругленням ≈ 185 px</td><td>Навколо — прозорий відступ 100 px і легка тінь, як у системних іконок.</td></tr>
<tr><td><b style="color:#F2F0FF">Web</b></td><td>favicon.svg + 32 / 16 PNG, apple-touch-icon 180 × 180</td><td>Для фавікону — малий знак або спрощений символ продукту.</td></tr></table>
<p class="cap" style="margin-top:16px">Вимоги магазинів час від часу змінюються — перед релізом звір розміри з актуальною документацією.</p>
{foot(10,'Вимоги платформ')}</section>''')

# 11 Store screenshots
phone = lambda title, sub, c: f'''<div style="width:200px;height:433px;border-radius:22px;background:#0E0C17;border:1px solid #2E2A48;overflow:hidden;display:flex;flex-direction:column;align-items:center;padding:22px 16px 0;background:radial-gradient(80% 50% at 50% 0%,{c}55,transparent 70%),#0E0C17">
  <div style="font-family:Manrope;font-weight:800;font-size:19px;line-height:1.15;text-align:center">{title}</div>
  <div style="font-size:11px;color:#A9A3E8;text-align:center;margin-top:6px">{sub}</div>
  <div style="margin-top:18px;width:150px;flex:1;border-radius:20px 20px 0 0;border:4px solid #29243F;border-bottom:0;background:#1A1728;display:flex;flex-direction:column;gap:8px;padding:14px 10px">
   <div style="height:10px;width:60%;background:#2E2A48;border-radius:4px"></div><div style="height:44px;background:#221E35;border-radius:8px"></div><div style="height:44px;background:#221E35;border-radius:8px"></div><div style="height:24px;background:{c};border-radius:8px;opacity:.9"></div></div></div>'''
pages.append(f'''<section class="page"><p class="kicker">06 · Магазини</p><h2>Скриншоти в App Store, Google Play, Microsoft Store</h2>
<div style="display:flex;gap:40px;margin-top:18px">
 <div style="display:flex;gap:16px">{phone('77 валют<br>і 19 крипто','Курси навіть без інтернету','#7F77DD')}{phone('Віджет<br>на головному','Курс завжди перед очима','#7F77DD')}</div>
 <div style="flex:1">
  <h3>Структура кадру</h3><ul><li>Зверху заголовок: Manrope 800, 2 рядки максимум, одна вигода на кадр.</li><li>Під ним рядок пояснення: Inter, Lavender.</li><li>Знизу пристрій зі справжнім екраном застосунку — без вигаданих даних.</li><li>Фон Midnight із мʼяким світінням кольору продукту.</li><li>Перший кадр — головна функція, далі по одній фішці на кадр.</li></ul>
  <h3 style="margin-top:18px">Розміри</h3>
  <table><tr><td>App Store iPhone 6.9"</td><td class="mono">1320 × 2868</td></tr><tr><td>Google Play телефон</td><td class="mono">1080 × 1920 (9:16)</td></tr><tr><td>Google Play feature graphic</td><td class="mono">1024 × 500</td></tr><tr><td>Microsoft Store</td><td class="mono">1920 × 1080</td></tr></table>
  <p class="cap">Шаблони лежать у папці <span class="mono">templates/</span> архіву.</p>
 </div></div>{foot(11,'Скриншоти для магазинів')}</section>''')

# 12 Files
pages.append(f'''<section class="page"><p class="kicker">07 · Файли</p><h2>Що в архіві</h2>
<table style="margin-top:18px"><tr><th>Папка / файл</th><th>Для чого</th></tr>
<tr><td class="mono">logo/svg/brnv-logo-horizontal-*.svg</td><td>Основний логотип: dark, light, white, black. Векторний, масштабується без втрат.</td></tr>
<tr><td class="mono">logo/svg/brnv-mark-*.svg</td><td>Знак окремо в тих самих 4 варіантах.</td></tr>
<tr><td class="mono">logo/svg/brnv-mark-small-*.svg</td><td>Малий знак для 48 px і менше.</td></tr>
<tr><td class="mono">logo/png/</td><td>Готові PNG: знак 16–1024 px, горизонтальні логотипи, іконка 180/512/1024, аватарка 800 px.</td></tr>
<tr><td class="mono">templates/</td><td>Шаблони скриншотів для App Store, Google Play і Microsoft Store, feature graphic для Google Play.</td></tr>
<tr><td class="mono">fonts/</td><td>Manrope та Inter (OFL) — вебверсії, що стоять на сайті.</td></tr>
<tr><td class="mono">BRNV-Apps-Brandbook.pdf</td><td>Цей документ.</td></tr></table>
<div style="margin-top:auto;display:flex;align-items:center;justify-content:space-between">{horiz('dark',48)}<p>mbrnvwork@gmail.com · github.com/Barik421</p></div>
</section>''')

html = f'<!DOCTYPE html><html lang="uk"><head><meta charset="utf-8"><title>BRNV Apps — Брендбук</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
open(f'{B}/brandbook.html', 'w').write(html)
print('pages', len(pages))
