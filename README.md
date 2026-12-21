# BRNV Apps — studio website

**Any idea. Any platform.** Static site for BRNV Apps (EN + UK), hosted on GitHub Pages.

- `index.html`, `uk/`, `assets/` — the built site (do not edit by hand)
- `source/` — templates, texts, styles and the build script

## Edit and rebuild

```bash
cd source
npm install
python3 build.py    # base URL: https://brnvapps.com (writes CNAME too)
```

Texts for both languages live in `source/build.py` (`T['en']`, `T['uk']`). The contact form sends to mbrnvwork@gmail.com via FormSubmit.
