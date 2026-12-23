# Siteyi uygulamanın içine koyar: yazı tiplerini yerelleştirir, veri adresini bağlar.
import re,shutil,pathlib,sys
kok=pathlib.Path(__file__).parent; site=pathlib.Path(sys.argv[1]); w=kok/'app/src/main/assets/www'
shutil.rmtree(w,ignore_errors=True); w.mkdir(parents=True); shutil.copytree(kok/'yazi',w/'yazi')
h=(site/'index.html').read_text()
h,n=re.subn(r'<link rel="stylesheet" href="https://fonts[^>]+>','<link rel="stylesheet" href="yazi/yazi.css">\n<script>window.VERI=window.Uygulama?Uygulama.veri():""</script>',h); assert n==1
h,n=re.subn(r'(Fotoğraflar arşivdendir[^<]*yazar\.)</p>',r'\1</p><p><a href="hakkinda.html">Hakkında, iletişim ve gizlilik</a></p>',h); assert n==1
(w/'index.html').write_text(h); shutil.copy(kok/'hakkinda.html',w)
import json
d=json.loads((site/'news.json').read_text()); (w/'news.json').write_text(json.dumps(d,ensure_ascii=False))
shutil.copytree(site/'arsiv',w/'arsiv')
