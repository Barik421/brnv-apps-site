import {readFileSync as read, writeFileSync as write, mkdirSync} from "node:fs"
import {resolve,join} from "node:path"

import {page} from "./content.mjs"
const here=import.meta.dirname
const out=resolve(here,"../..")
const release=null
const prices=JSON.parse(read(join(here,"prices.json"),"utf8"))
const css=read(join(here,"style.css"),"utf8")
const js=read(join(here,"page.js"),"utf8")
for(const lang of ["uk","en"]){
 const dir=join(out,lang==="uk"?"uk":"","text-shortcuts")
 mkdirSync(dir,{recursive:true})
 const base="https://brnvapps.com/"
 const route=(lang==="uk"?"uk/":"")+"text-shortcuts/"
 const title=lang==="uk"?"Шорткати для Windows і Chrome":"Text expansion for Windows and Chrome"
 const html=`<!doctype html><html lang="${lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><link rel="icon" href="/assets/img/icon-text-shortcuts.svg"><link rel="canonical" href="${base}${route}"><link rel="alternate" hreflang="uk" href="${base}uk/text-shortcuts/"><link rel="alternate" hreflang="en" href="${base}text-shortcuts/"><title>BRNV Text Shortcuts · ${title}</title><style>${css}</style></head>
 <body>${page(lang,release,prices.USD)}<script>const prices=${JSON.stringify(prices)};\n${js}</script></body></html>`
 write(join(dir,"index.html"),html.replace('href="en.html"','href="/text-shortcuts/"').replace('href="index.html"','href="/uk/text-shortcuts/"'))
}
