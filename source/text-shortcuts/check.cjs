const {chromium}=require("playwright")
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict")
const root=path.resolve(__dirname,"../..")
const base='https://brnvapps.com'
const html=url=>fs.readFileSync(path.join(root,url,url.endsWith("/")?"index.html":""),"utf8")
const pages=[...html("/sitemap.xml").matchAll(/<loc>https:\/\/brnvapps\.com([^<]*\/text-shortcuts\/[^<]*)<\/loc>/g)].map(m=>m[1])
assert.equal(new Set(pages).size,63)
const titles=new Set(),descriptions=new Set()
for(const url of pages){
 const body=html(url)
 assert(!body.includes('hreflang="ru"'))
 assert(body.includes('rel="canonical" href="'+base+url+'"'))
 assert.equal(body.match(/<h1>/g).length,1)
 titles.add(body.match(/<title>(.+?)<\/title>/)[1])
 descriptions.add(body.match(/name="description" content="(.+?)"/)[1])
 const alternates=[...body.matchAll(/<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"/g)]
 assert.equal(alternates.length,10)
 for(const [,lang,href] of alternates){
   const other=html(new URL(href).pathname)
   assert(other.includes('<html lang="'+(lang==='x-default'?'en':lang)+'">'))
   assert(other.includes('href="'+base+url+'"'))
 }
 for(const [,href] of body.matchAll(/href="([^"]+)"/g)){
  const a=new URL(href,base+url)
  if(a.origin!==base)continue
  const page=html(a.pathname)
  if(a.hash)assert(page.includes('id="'+a.hash.slice(1)+'"'),url+href)
 }
}
assert.equal(titles.size,63)
assert.equal(descriptions.size,63)
console.log("63 pages and metadata OK")
;(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME_BIN})
 try{
 const page=await b.newPage({reducedMotion:'reduce'})
 const errors=[]
 page.on('pageerror',e=>errors.push(e.message))
 await page.route('**/*',r=>r.fulfill({contentType:'text/html',body:html(new URL(r.request().url()).pathname)}))
 for(const url of pages){
   await page.goto(base+url)
   for(const width of [1440,1024,390,320]){
     await page.setViewportSize({width,height:820})
     const problem=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth||[...document.querySelectorAll(".panel,.plan,.controls,.btn")].some(n=>n.scrollWidth>n.clientWidth+2))
     if(problem)errors.push(url+' overflow '+width)
   }
   await page.evaluate(()=>{
    document.querySelector('#run').click()
    if(!document.querySelector('#editor').value)throw Error('demo')
    if(document.querySelector('#yearly')){
     document.querySelector('#yearly').click()
     document.querySelector('[data-unit="UAH"]').click()
     document.querySelector('#plus').click()
     if(!document.querySelector('#total').textContent.replace(/\D/g,'').includes('13794'))throw Error("pricing")
    }
   }).catch(e=>errors.push(url+e.message))
 }
 assert.deepEqual(errors,[])
 console.log('63 demos, 9 pricing calculators, 252 viewport checks OK')
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
