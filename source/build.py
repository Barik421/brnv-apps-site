#!/usr/bin/env python3
"""Builds the BRNV Apps static site (EN + UK) into ../site."""
import html, json, os, re, shutil, subprocess, sys, time

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(SRC)
ICONS = os.path.join(SRC, 'node_modules/lucide-static/icons')
BASE = os.environ.get('SITE_BASE', 'https://brnvapps.com').rstrip('/')
V = str(int(time.time()))[-6:]

def icon(name):
    svg = open(f'{ICONS}/{name}.svg').read()
    svg = re.sub(r'<!--.*?-->', '', svg, flags=re.S).strip()
    svg = re.sub(r'<svg[^>]*>', lambda m: re.sub(r'\s(width|height|class)="[^"]*"', '', m.group(0)), svg, count=1)
    return svg.replace('<svg', '<svg class="ico" aria-hidden="true" focusable="false"', 1)

# ---------------------------------------------------------------- strings
T = {
 'en': dict(
  meta_title='BRNV Apps — Software studio. Any idea. Any platform.',
  meta_desc='BRNV Apps designs, builds and launches apps for Android, iOS, Windows, macOS and the web — custom projects, ready-made products and licensing.',
  og_locale='en_US', skip='Skip to content', nav_label='Main navigation', lang_label='Language', footer_nav='Footer navigation',
  nav_services='Services', nav_products='Products', nav_how='How we work', nav_about='About', nav_contact='Contact',
  cta_start='Start a project', cta_products='See our products',
  hero_label='Software studio · Open for projects', hero_title='Any idea. Any platform.',
  hero_sub='We design, build and launch apps for Android, iOS, Windows, macOS and the web — from the first sketch to the store listing.',
  platforms_label='Platforms we build for',
  alt_looper='BRNV Audio Looper — mix arrangement timeline on Windows', alt_conv_mobile='BRNV Currency Converter on a phone',
  services_title='What we build', services_sub='From the first sketch to the store listing — mobile, desktop and web.',
  discuss='Discuss',
  products_title='Our products', products_sub='Our own apps — proof that we ship real, working software.',
  filter_label='Filter products by platform', filter_all='All', in_dev_title='Coming next', in_dev_sub='Our biggest releases yet — already in development.', concept='Concept preview', notify='Get early access', in_dev_badge='In development',
  available='Available', coming='Coming soon',
  empty_macos='Our first macOS release is in the workshop. Need a custom macOS app?',
  how_title='How we work',
  banner_title="Have an idea? Let's build it.",
  banner_sub='Custom apps, ready-made products, licensing — pricing is discussed individually for each project.',
  about_title='About BRNV Apps',
  about_body='BRNV Apps is a software studio founded by Maksym Baranovych. We build fast, practical products for everyday work and life — our own apps and client projects, from the first idea to a published app on Android, iOS, Windows, macOS and the web.',
  about_f1='own products — released and in development', about_f2='platforms: Android, iOS, Windows, macOS, Web', about_f3='language: we build products for any market and audience', about_f3_big='Any',
  contact_title='Start a project', contact_sub="Tell us what you want to build or license. We'll reply directly to discuss scope and next steps.",
  contact_direct='Direct email',
  form_name='Name', form_email='Email', form_type='Project type', form_msg='Message', form_send='Send',
  ph_name='Your name', ph_msg='Tell us briefly about your idea or the product you are interested in…',
  form_ok="Thanks! We'll get back to you soon.", form_sending='Sending…',
  form_invalid='Please fill in your name, a valid email and a message.',
  form_err='Could not send the message right now.', form_mailto='Send it by email instead →',
  footer_privacy='Privacy Policy',
  types=[('android','Android app'),('ios','iOS app'),('windows','Windows app'),('macos','macOS app'),('web','Website or web app'),('extension','Browser extension'),('license','Buy or license a product'),('other','Other')],
  services=[
   ('smartphone','Android apps','Native Kotlin & Jetpack Compose apps, published to Google Play.','android'),
   ('apple','iOS apps','Native Swift & SwiftUI apps for iPhone and iPad, published to the App Store.','ios'),
   ('monitor','Windows desktop apps','Fast native apps for Windows 10 and 11, published to Microsoft Store.','windows'),
   ('laptop','macOS apps','Native desktop tools that feel at home on the Mac.','macos'),
   ('globe','Websites & web apps','Fast, SEO-ready, multilingual sites and web tools.','web'),
   ('puzzle','Browser extensions','Lightweight Chrome and Edge extensions for everyday tasks.','extension'),
   ('package','Ready-made products','Buy or license one of our apps for your business.','license'),
  ],
  steps=[('lightbulb','Idea','We map your goal, target platforms and the core features.'),
         ('pen-tool','Design','Clear flows and interfaces tailored to each platform.'),
         ('code-xml','Build','Clean, fast engineering with regular working builds you can try.'),
         ('rocket','Launch & support','Store listings, release checks and ongoing updates.')],
  products=dict(
   converter=dict(desc='Fast currency converter: 77 currencies + 19 cryptocurrencies, works offline.',
                  badges=[('Web','available'),('Android','available_play')], alt='BRNV Currency Converter web app'),
   looper=dict(desc='Turn a few tracks into a seamless mix from 15 minutes to 10 hours. Fully offline.',
               badges=[('Windows','available_ms')], alt='BRNV Audio Looper timeline editor'),
   shortcuts=dict(learn='Features and pricing', desc='Use short triggers to insert saved replies in supported Windows apps.',
     feats=['Personal shortcuts work offline without an account', 'Rich templates with fields: name, date, amount, dropdowns', 'Shared team folders with access roles'],
     demo_typed=';sig', demo_text=['Best regards,', 'The BRNV Apps team', 'brnvapps.com'], demo_label='Message'),
   family=dict(desc='Calm reminders to keep in touch with the people who matter, across time zones.',
     feats=['Reminds you at a good time — for you and for them', 'Birthdays, history and quick call, WhatsApp, Telegram', 'Private notes stay on your device'],
     m_title='Today', m_sec='Upcoming', m_name='Mom', m_meta='Kyiv · 21:30', m_call='Call', m_done='Done', m_b='Birthday in 6 days', m_bname='Anna'),
  ),
  badge_available_play='Available on Google Play', badge_available_ms='Available on Microsoft Store',
  cta_web='Open web app', cta_play='Google Play', cta_ms='Get it on Microsoft Store',
  privacy_title='Privacy Policy', privacy_back='Back to home',
  privacy_body="""<p>Last updated: 20 December 2026.</p>
<h2>What this website collects</h2>
<p>This website does not use analytics, advertising or tracking cookies.</p>
<p>When you send the contact form, the details you enter (name, email, project type and message) are delivered to our inbox through the Web3Forms service (web3forms.com). We use them only to reply to your request and do not share them with anyone else.</p>
<h2>Our apps</h2>
<p>Each BRNV app has its own privacy policy, available on its store page or website.</p>
<h2>Your rights</h2>
<p>You can ask us to delete any message you have sent by writing to <a href="mailto:hello@brnvapps.com">hello@brnvapps.com</a>.</p>""",
 ),
 'uk': dict(
  meta_title='BRNV Apps — студія розробки. Будь-яка ідея. Будь-яка платформа.',
  meta_desc='BRNV Apps проєктує, розробляє та запускає застосунки для Android, iOS, Windows, macOS і вебу — проєкти на замовлення, готові продукти та ліцензування.',
  og_locale='uk_UA', skip='Перейти до вмісту', nav_label='Головна навігація', lang_label='Мова', footer_nav='Навігація в підвалі',
  nav_services='Послуги', nav_products='Продукти', nav_how='Як ми працюємо', nav_about='Про нас', nav_contact='Контакти',
  cta_start='Почати проєкт', cta_products='Наші продукти',
  hero_label='Студія розробки · Відкриті до проєктів', hero_title='Будь-яка ідея. Будь-яка платформа.',
  hero_sub='Проєктуємо, розробляємо та запускаємо застосунки для Android, iOS, Windows, macOS і вебу — від першого ескізу до публікації в магазині.',
  platforms_label='Платформи, для яких ми розробляємо',
  alt_looper='BRNV Audio Looper — таймлайн міксу у Windows', alt_conv_mobile='BRNV Currency Converter на телефоні',
  services_title='Що ми створюємо', services_sub='Від першого ескізу до публікації в магазині — мобільні, десктопні й вебзастосунки.',
  discuss='Обговорити',
  products_title='Наші продукти', products_sub='Власні застосунки — доказ того, що ми випускаємо справжні робочі продукти.',
  filter_label='Фільтр продуктів за платформою', filter_all='Усі', in_dev_title='Далі буде', in_dev_sub='Наші найбільші релізи — вже в розробці.', concept='Концепт-превʼю', notify='Отримати ранній доступ', in_dev_badge='У розробці',
  available='Доступно', coming='Незабаром',
  empty_macos='Наш перший реліз для macOS уже в роботі. Потрібен застосунок для macOS на замовлення?',
  how_title='Як ми працюємо',
  banner_title='Є ідея? Втілимо її разом.',
  banner_sub='Застосунки на замовлення, готові продукти, ліцензування — вартість обговорюємо окремо для кожного проєкту.',
  about_title='Про BRNV Apps',
  about_body='BRNV Apps — студія розробки. Ми створюємо швидкі й практичні продукти для роботи та повсякдення — власні застосунки й проєкти клієнтів, від першої ідеї до опублікованого застосунку на Android, iOS, Windows, macOS і в вебі.',
  about_f1='власні продукти — випущені та в розробці', about_f2='платформи: Android, iOS, Windows, macOS, Web', about_f3='мова: створюємо продукти для будь-якого ринку й аудиторії', about_f3_big='Будь-яка',
  contact_title='Почати проєкт', contact_sub='Розкажіть, що ви хочете створити або ліцензувати. Ми відповімо напряму, щоб обговорити обсяг і наступні кроки.',
  contact_direct='Пошта напряму',
  form_name='Ім’я', form_email='Email', form_type='Тип проєкту', form_msg='Повідомлення', form_send='Надіслати',
  ph_name='Ваше ім’я', ph_msg='Коротко опишіть ідею або продукт, який вас цікавить…',
  form_ok='Дякуємо! Ми скоро зв’яжемося з вами.', form_sending='Надсилаємо…',
  form_invalid='Вкажіть ім’я, правильний email і повідомлення.',
  form_err='Зараз не вдалося надіслати повідомлення.', form_mailto='Надіслати поштою →',
  footer_privacy='Політика конфіденційності',
  types=[('android','Застосунок для Android'),('ios','Застосунок для iOS'),('windows','Застосунок для Windows'),('macos','Застосунок для macOS'),('web','Сайт або вебзастосунок'),('extension','Розширення для браузера'),('license','Купівля або ліцензія продукту'),('other','Інше')],
  services=[
   ('smartphone','Застосунки для Android','Нативні застосунки на Kotlin і Jetpack Compose з публікацією в Google Play.','android'),
   ('apple','Застосунки для iOS','Нативні застосунки на Swift і SwiftUI для iPhone та iPad з публікацією в App Store.','ios'),
   ('monitor','Застосунки для Windows','Швидкі нативні програми для Windows 10 і 11 з публікацією в Microsoft Store.','windows'),
   ('laptop','Застосунки для macOS','Нативні десктопні інструменти, що природно виглядають на Mac.','macos'),
   ('globe','Сайти й вебзастосунки','Швидкі багатомовні сайти й вебінструменти, готові до Google.','web'),
   ('puzzle','Розширення для браузера','Легкі розширення для Chrome і Edge для щоденних задач.','extension'),
   ('package','Готові продукти','Купіть або ліцензуйте один із наших застосунків для свого бізнесу.','license'),
  ],
  steps=[('lightbulb','Ідея','Визначаємо мету, платформи та ключові функції.'),
         ('pen-tool','Дизайн','Зрозумілі сценарії та інтерфейси під кожну платформу.'),
         ('code-xml','Розробка','Чистий, швидкий код і регулярні робочі збірки, які можна спробувати.'),
         ('rocket','Запуск і підтримка','Сторінки в магазинах, перевірка релізу та подальші оновлення.')],
  products=dict(
   converter=dict(desc='Швидкий конвертер валют: 77 валют і 19 криптовалют, працює офлайн.',
                  badges=[('Web','available'),('Android','available_play')], alt='Вебверсія BRNV Currency Converter'),
   looper=dict(desc='Перетворює кілька треків на безшовний мікс від 15 хвилин до 10 годин. Повністю офлайн.',
               badges=[('Windows','available_ms')], alt='Редактор таймлайну BRNV Audio Looper'),
   shortcuts=dict(learn='Можливості й тарифи', desc='Вставляйте готові відповіді за короткими тригерами в підтримуваних програмах Windows.',
     feats=['Особисті шорткати працюють офлайн без акаунта', 'Шаблони з полями: ім’я, дата, сума, списки', 'Спільні командні папки з правами доступу'],
     demo_typed=';підпис', demo_text=['З повагою,', 'команда BRNV Apps', 'brnvapps.com'], demo_label='Повідомлення'),
   family=dict(desc='Спокійні нагадування бути на зв’язку з близькими — з урахуванням часових поясів.',
     feats=['Нагадує в зручний час — і для вас, і для них', 'Дні народження, історія та швидкий дзвінок, WhatsApp, Telegram', 'Особисті нотатки лишаються на пристрої'],
     m_title='Сьогодні', m_sec='Найближчі', m_name='Мама', m_meta='Київ · 21:30', m_call='Подзвонити', m_done='Готово', m_b='День народження через 6 днів', m_bname='Анна'),
  ),
  badge_available_play='Доступно в Google Play', badge_available_ms='Доступно в Microsoft Store',
  cta_web='Відкрити вебверсію', cta_play='Google Play', cta_ms='Завантажити з Microsoft Store',
  privacy_title='Політика конфіденційності', privacy_back='На головну',
  privacy_body="""<p>Оновлено: 20 грудня 2026 року.</p>
<h2>Що збирає цей сайт</h2>
<p>Сайт не використовує аналітику, рекламу чи файли cookie для відстеження.</p>
<p>Коли ви надсилаєте форму, введені дані (ім’я, email, тип проєкту та повідомлення) надходять нам на пошту через сервіс Web3Forms (web3forms.com). Ми використовуємо їх лише для відповіді на ваш запит і нікому не передаємо.</p>
<h2>Наші застосунки</h2>
<p>Кожен застосунок BRNV має власну політику конфіденційності — на його сторінці в магазині або на сайті.</p>
<h2>Ваші права</h2>
<p>Ви можете попросити видалити надіслане повідомлення, написавши на <a href="mailto:hello@brnvapps.com">hello@brnvapps.com</a>.</p>""",
 ),
}

PRODUCTS = [
 dict(key='converter', name='BRNV Currency Converter', platforms='web,android', icon='icon-converter.svg',
      shot='converter-web.webp', links=[('cta_web', 'https://brnvconverter.com'), ('cta_play', 'https://play.google.com/store/apps/details?id=com.brnv.currencyconverter')]),
 dict(key='looper', name='BRNV Audio Looper', platforms='windows', icon='icon-audio-looper.webp',
      shot='audio-looper.webp', links=[('cta_ms', 'https://apps.microsoft.com/detail/9P2VDFWF67MS')]),
]
INDEV = [
 dict(key='shortcuts', name='BRNV Text Shortcuts', platforms='windows', icon='icon-text-shortcuts.svg', label='Windows'),
 dict(key='family', name='Family Call Reminder', platforms='android', icon='icon-family-call-reminder.svg', label='Android'),
]

e = html.escape

def services_html(t):
    out = []
    for ic, title, desc, typ in t['services']:
        wide = ' md:col-span-2' if typ == 'license' else ''
        out.append(f'''      <article class="reveal card{wide} p-6 flex flex-col justify-between gap-6 transition-colors hover:bg-surface-high hover:border-accent/40">
        <div class="flex flex-col gap-4">
          <span class="icon-tile">{icon(ic)}</span>
          <div class="flex flex-col gap-1.5">
            <h3 class="font-head text-title-lg">{e(title)}</h3>
            <p class="text-body-md text-muted text-pretty">{e(desc)}</p>
          </div>
        </div>
        <a href="#contact" data-type="{typ}" class="inline-flex items-center gap-1.5 text-label-lg text-accent hover:gap-2.5 transition-all self-start">{e(t['discuss'])} <span class="text-[16px]">{icon('arrow-right')}</span></a>
      </article>''')
    return '\n'.join(out)

def badge(t, plat, kind):
    if kind == 'available':
        return f'<span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-teal/10 text-teal text-label-sm"><span class="w-1.5 h-1.5 rounded-full bg-teal" aria-hidden="true"></span>{plat} · {e(t["available"])}</span>'
    if kind in ('available_ms', 'available_play'):
        return f'<span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-teal/10 text-teal text-label-sm"><span class="w-1.5 h-1.5 rounded-full bg-teal" aria-hidden="true"></span>{plat} · {e(t["badge_" + kind])}</span>'
    return f'<span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-surface-high text-muted text-label-sm">{plat} · {e(t["coming"])}</span>'

def products_html(t, root):
    out = []
    for i, p in enumerate(PRODUCTS):
        d = t['products'][p['key']]
        badges = '\n'.join('                ' + badge(t, pl, k) for pl, k in d['badges'])
        order = 'lg:order-last' if i % 2 else ''
        links = '\n'.join(f'''              <a href="{u}" class="{'btn-primary' if j == 0 else 'btn-secondary'} px-6 py-3" target="_blank" rel="noopener">{e(t[k])} <span class="text-[16px]">{icon('external-link')}</span></a>''' for j, (k, u) in enumerate(p['links']))
        out.append(f'''      <article data-platforms="{p['platforms']}" class="tilt reveal rounded-xl bg-surface border border-line p-6 lg:p-8">
        <div class="glare" aria-hidden="true"></div>
        <div class="relative grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
          <div class="lg:col-span-5 flex flex-col gap-5">
            <img src="{root}assets/img/{p['icon']}" width="56" height="56" alt="" class="w-14 h-14 rounded-md" loading="lazy">
            <div class="flex flex-col gap-2">
              <h3 class="font-head text-headline-md">{e(p['name'])}</h3>
              <p class="text-body-lg text-muted text-pretty">{e(d['desc'])}</p>
            </div>
            <div class="flex flex-wrap gap-2">
{badges}
            </div>
            <div class="flex flex-wrap gap-3">
{links}
            </div>
          </div>
          <div class="lg:col-span-7 {order}">
            <img src="{root}assets/img/{p['shot']}" width="1600" height="900" alt="{e(d['alt'])}" class="w-full h-auto rounded-lg border border-line" loading="lazy">
          </div>
        </div>
      </article>''')
    return '\n'.join(out)

def indev_html(t, root):
    sc, fm = t['products']['shortcuts'], t['products']['family']
    def feats(lst):
        return '\n'.join(f'<li class="flex gap-2.5"><span class="text-teal text-[18px] mt-0.5">{icon("check")}</span><span>{e(x)}</span></li>' for x in lst)
    def head(p, d):
        return f'''<div class="flex items-center gap-4">
            <img src="{root}assets/img/{p['icon']}" width="56" height="56" alt="" class="w-14 h-14 rounded-md shrink-0" loading="lazy">
            <div class="flex flex-col gap-1.5">
              <h4 class="font-head text-headline-md">{e(p['name'])}</h4>
              <span class="self-start inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-accent/15 text-muted text-label-sm"><span class="w-1.5 h-1.5 rounded-full bg-accent" aria-hidden="true"></span>{p['label']} · {e(t['in_dev_badge'])}</span>
            </div>
          </div>
          <p class="text-body-lg text-muted text-pretty">{e(d['desc'])}</p>
          <ul class="flex flex-col gap-2 text-body-md text-ink">{feats(d['feats'])}</ul>'''
    P = {p['key']: p for p in INDEV}
    lines = ''.join(f'<span class="block">{e(x)}</span>' for x in sc['demo_text'])
    shortcuts = f'''        <article data-platforms="windows" class="reveal rounded-xl bg-surface border border-line p-6 lg:p-8 flex flex-col gap-6">
          {head(P['shortcuts'], sc)}
          <figure class="flex-1 flex flex-col rounded-lg border border-line bg-bg overflow-hidden min-h-[260px]" aria-label="{e(t['concept'])}">
            <div class="flex items-center justify-between px-4 h-8 bg-surface-high border-b border-line">
              <span class="flex gap-1.5" aria-hidden="true"><span class="w-2.5 h-2.5 rounded-full bg-line"></span><span class="w-2.5 h-2.5 rounded-full bg-line"></span><span class="w-2.5 h-2.5 rounded-full bg-line"></span></span>
              <span class="text-label-sm text-muted">{e(t['concept'])}</span>
            </div>
            <div class="flex-1 p-6 flex flex-col justify-center gap-3">
              <span class="text-label-sm text-muted">{e(sc['demo_label'])}</span>
              <div class="sc-demo font-body text-body-lg text-ink min-h-[90px]" data-typed="{e(sc['demo_typed'])}" aria-hidden="true">
                <span class="sc-typed font-mono text-accent"></span><span class="sc-caret inline-block w-[2px] h-[1.1em] align-[-3px] bg-accent ml-0.5"></span>
                <div class="sc-out hidden">{lines}</div>
              </div>
            </div>
          </figure>
          <a href="{SHORTCUTS_URL}{'uk/' if root else ''}" class="btn-secondary px-6 py-3 self-start">{sc['learn']} <span class="text-[16px]">{icon('arrow-right')}</span></a>
        </article>'''
    family = f'''        <article data-platforms="android" class="reveal rounded-xl bg-surface border border-line p-6 lg:p-8 flex flex-col gap-6">
          {head(P['family'], fm)}
          <figure class="rounded-lg border border-line bg-bg overflow-hidden px-6 pt-3 flex flex-col items-center gap-3" aria-label="{e(t['concept'])}">
            <span class="self-end text-label-sm text-muted">{e(t['concept'])}</span>
            <div class="w-[230px] rounded-t-[28px] border-[5px] border-b-0 border-surface-top bg-[#141122] px-4 pt-4 pb-5 flex flex-col gap-3" aria-hidden="true">
              <div class="flex items-center justify-between"><span class="font-head text-title-lg">{e(fm['m_title'])}</span><span class="w-7 h-7 rounded-md bg-accent text-bg flex items-center justify-center text-[16px]">{icon('plus')}</span></div>
              <span class="text-[11px] uppercase tracking-wide text-muted">{e(fm['m_sec'])}</span>
              <div class="rounded-md border border-line bg-surface p-3 flex flex-col gap-2.5">
                <div class="flex items-center gap-2.5">
                  <span class="w-8 h-8 rounded-full bg-accent/20 text-accent text-label-sm flex items-center justify-center font-semibold">{e(fm['m_name'][0])}</span>
                  <div class="flex flex-col min-w-0"><span class="text-label-lg">{e(fm['m_name'])}</span><span class="text-[11px] text-muted truncate">{e(fm['m_meta'])}</span></div>
                  <span class="ml-auto text-[11px] font-mono px-1.5 py-0.5 rounded bg-teal/15 text-teal">20:30</span>
                </div>
                <span class="rounded-md bg-teal text-bg text-label-md font-semibold text-center py-2 flex items-center justify-center gap-1.5"><span class="text-[14px]">{icon('phone')}</span>{e(fm['m_call'])}</span>
                <span class="rounded-md bg-surface-high text-ink text-label-md text-center py-2 flex items-center justify-center gap-1.5"><span class="text-[14px]">{icon('check')}</span>{e(fm['m_done'])}</span>
              </div>
              <div class="rounded-md border border-line bg-surface p-3 flex items-center gap-2.5">
                <span class="w-8 h-8 rounded-full bg-[#FFD1AA]/20 text-[#FFD1AA] flex items-center justify-center text-[15px]">{icon('cake')}</span>
                <div class="flex flex-col min-w-0"><span class="text-label-lg">{e(fm['m_bname'])}</span><span class="text-[11px] text-muted">{e(fm['m_b'])}</span></div>
              </div>
            </div>
          </figure>
          <a href="#contact" data-type="other" class="btn-secondary px-6 py-3 self-start">{e(t['notify'])} <span class="text-[16px]">{icon('arrow-right')}</span></a>
        </article>'''
    return shortcuts + '\n' + family

def steps_html(t):
    out = []
    for n, (ic, title, desc) in enumerate(t['steps'], 1):
        out.append(f'''      <li class="reveal card p-6 flex flex-col gap-4">
        <div class="flex items-center justify-between"><span class="icon-tile">{icon(ic)}</span><span class="font-head text-headline-md text-[#6E6A94]" aria-hidden="true">0{n}</span></div>
        <h3 class="font-head text-title-lg">{e(title)}</h3>
        <p class="text-body-md text-muted text-pretty">{e(desc)}</p>
      </li>''')
    return '\n'.join(out)

def jsonld(t, lang):
    return json.dumps({
      "@context": "https://schema.org",
      "@graph": [
        {"@type": "Organization", "@id": BASE + "/#org", "name": "BRNV Apps", "url": BASE + "/",
         "logo": BASE + "/assets/img/apple-touch-icon.png", "email": "hello@brnvapps.com",
         "slogan": t['hero_title'], "founder": {"@type": "Person", "name": "Maksym Baranovych"}, "sameAs": ["https://github.com/Barik421", "https://brnvconverter.com"]},
        {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "BRNV Apps", "inLanguage": ["en", "uk"], "publisher": {"@id": BASE + "/#org"}},
        {"@type": "WebApplication", "name": "BRNV Currency Converter", "url": "https://brnvconverter.com", "applicationCategory": "FinanceApplication", "operatingSystem": "Web, Android", "sameAs": ["https://play.google.com/store/apps/details?id=com.brnv.currencyconverter"], "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "author": {"@id": BASE + "/#org"}},
        {"@type": "SoftwareApplication", "name": "BRNV Audio Looper", "applicationCategory": "MultimediaApplication", "operatingSystem": "Windows 10, Windows 11", "url": "https://apps.microsoft.com/detail/9P2VDFWF67MS", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "author": {"@id": BASE + "/#org"}},
      ]}, ensure_ascii=False)

def fill(tpl, vals):
    tpl = re.sub(r'\{\{icon:([a-z0-9-]+)\}\}', lambda m: icon(m.group(1)), tpl)
    def rep(m):
        k = m.group(1)
        if k not in vals: sys.exit(f'missing key {k}')
        return vals[k]
    return re.sub(r'\{\{([a-z0-9_]+)\}\}', rep, tpl)

LOGO_MARK = '<rect x="4" y="4" width="26" height="26" rx="7" fill="#7F77DD"/><polyline points="20,10 12,17 20,24" fill="none" stroke="#0E0C17" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="34" y="4" width="26" height="26" rx="7" fill="#3A3466"/><rect x="4" y="34" width="26" height="26" rx="7" fill="#3A3466"/><rect x="34" y="34" width="26" height="26" rx="7" fill="#2DD4BF"/><polyline points="44,40 52,47 44,54" fill="none" stroke="#0E0C17" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
ON = 'bg-accent text-bg'
OFF = 'text-muted hover:text-ink transition-colors'

def page_vals(lang):
    t = T[lang]
    root = '' if lang == 'en' else '../'
    v = {k: (e(x) if isinstance(x, str) else x) for k, x in t.items()}
    # JS strings must not be HTML-escaped twice; they go inside a JS string literal
    for k in ('form_err', 'form_invalid', 'form_sending'):
        v[k] = t[k].replace('\\', '\\\\').replace('"', '\\"')
    v.update(lang=lang, root=root, base=BASE, v=V,
             canonical=BASE + ('/' if lang == 'en' else '/uk/'),
             home='./' if lang == 'en' else './',
             en_href=('./' if lang == 'en' else '../'), uk_href=('uk/' if lang == 'en' else './'),
             en_cls=ON if lang == 'en' else OFF, uk_cls=ON if lang == 'uk' else OFF,
             en_cur='aria-current="page"' if lang == 'en' else '', uk_cur='aria-current="page"' if lang == 'uk' else '',
             privacy_href='privacy.html', font_sub='latin' if lang == 'en' else 'cyrillic', logo_mark=LOGO_MARK)
    return t, v, root

def build_index(lang):
    t, v, root = page_vals(lang)
    v['services'] = services_html(t)
    v['products'] = products_html(t, root)
    v['indev'] = indev_html(t, root)
    v['steps'] = steps_html(t)
    v['hero_title_html'] = ' '.join(f'<span class="whitespace-nowrap">{e(w)}</span>' for w in t['hero_title'].split(' '))
    v['type_options'] = '\n'.join(f'              <option value="{k}">{e(lbl)}</option>' for k, lbl in t['types'])
    v['jsonld'] = jsonld(t, lang)
    tpl = open(f'{SRC}/index.tpl.html').read()
    return fill(tpl, v)

def build_privacy(lang):
    t, v, root = page_vals(lang)
    v['privacy_body'] = t['privacy_body']
    v['canonical'] = BASE + ('/privacy.html' if lang == 'en' else '/uk/privacy.html')
    v['en_href'] = 'privacy.html' if lang == 'en' else '../privacy.html'
    v['uk_href'] = 'uk/privacy.html' if lang == 'en' else 'privacy.html'
    tpl = open(f'{SRC}/privacy.tpl.html').read()
    return fill(tpl, v)

SHORTCUTS_URL = 'https://shortcuts.brnvapps.com/'
SHORTCUTS_LANGS = ['', 'uk/', 'de/', 'es/', 'fr/', 'it/', 'pt/', 'pl/', 'ja/']
SHORTCUTS_ROUTES = ['', 'textexpander-alternative/', 'text-blaze-alternative/', 'text-expander-for-customer-support/',
                    'text-expander-for-windows/', 'text-expander-for-chrome/', 'free-text-expander/']

def write_shortcuts_redirects():
    """Old /text-shortcuts/ URLs forward to the product site."""
    for lang in SHORTCUTS_LANGS:
        for route in SHORTCUTS_ROUTES:
            target = SHORTCUTS_URL + lang + route
            d = os.path.join(OUT, lang, 'text-shortcuts', route)
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, 'index.html'), 'w').write(
                f'<!DOCTYPE html>\n<html><head><meta charset="utf-8"><title>BRNV Text Shortcuts</title>'
                f'<link rel="canonical" href="{target}"><meta name="robots" content="noindex">'
                f'<meta http-equiv="refresh" content="0; url={target}"></head>'
                f'<body><a href="{target}">{target}</a></body></html>\n')

def main():
    os.makedirs(f'{OUT}/uk', exist_ok=True)
    os.makedirs(f'{OUT}/assets/js', exist_ok=True)
    os.makedirs(f'{OUT}/assets/css', exist_ok=True)
    for lang, path in (('en', 'index.html'), ('uk', 'uk/index.html')):
        open(f'{OUT}/{path}', 'w').write(build_index(lang))
    for lang, path in (('en', 'privacy.html'), ('uk', 'uk/privacy.html')):
        open(f'{OUT}/{path}', 'w').write(build_privacy(lang))
    shutil.copy(f'{SRC}/site.js', f'{OUT}/assets/js/site.js')
    shutil.copytree(f'{SRC}/fonts', f'{OUT}/assets/fonts', dirs_exist_ok=True)
    shutil.copytree(f'{SRC}/img', f'{OUT}/assets/img', dirs_exist_ok=True)
    shutil.copy(f'{SRC}/favicon.svg', f'{OUT}/favicon.svg')
    open(f'{OUT}/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n')
    urls = [('/', '/uk/'), ('/privacy.html', '/uk/privacy.html')]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for en, uk in urls:
        for loc in (en, uk):
            modified = '2026-12-20' if 'privacy' in loc else '2026-12-24'
            sm.append(f'  <url><loc>{BASE}{loc}</loc><lastmod>{modified}</lastmod>'
                      f'<xhtml:link rel="alternate" hreflang="en" href="{BASE}{en}"/>'
                      f'<xhtml:link rel="alternate" hreflang="uk" href="{BASE}{uk}"/></url>')
    sm.append('</urlset>')
    open(f'{OUT}/sitemap.xml', 'w').write('\n'.join(sm) + '\n')
    open(f'{OUT}/.nojekyll', 'w').write('')
    open(f'{OUT}/CNAME', 'w').write(BASE.split('://')[1] + '\n')
    subprocess.run([os.path.join(SRC, 'node_modules/.bin/tailwindcss'), '-c', f'{SRC}/tailwind.config.js',
                    '-i', f'{SRC}/input.css', '-o', f'{OUT}/assets/css/site.css', '--minify'], check=True)
    write_shortcuts_redirects()
    print('built', BASE)

if __name__ == '__main__':
    main()
