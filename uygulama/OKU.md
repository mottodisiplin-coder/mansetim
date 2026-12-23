# Haber uygulaması

- `gradle.properties`: uygulama adı, kimliği, haber adresi (`veriAdresi`), sürüm. Her yeni yüklemede `surumKodu` bir artar.
- `hakkinda.html`: sarı alanlar yayından önce doldurulur.
- `python3 web-hazirla.py ..`: sitenin son halini uygulamanın içine koyar (index.html, news.json, img/).
- Deneme: `gradle assembleDebug`  ·  Google Play: `gradle bundleRelease`
- `veriAdresi` olan sunucuda `news.json` ve `img/` bulunmalı ve `Access-Control-Allow-Origin` başlığı izin vermeli.

## İmza
Google Play paketi imzalı olmalı. Anahtarı sen oluştur, yedekle, kimseyle paylaşma:
`keytool -genkeypair -keystore anahtar.jks -alias yukleme -keyalg RSA -keysize 4096 -validity 10000`
Sonra `imza.properties` dosyasına `dosya=anahtar.jks`, `sifre=...`, `ad=yukleme` satırlarını yaz.
