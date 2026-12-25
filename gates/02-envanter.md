# Kapı 2: Envanter

**Katman:** doğruluk. **Soru:** elimizde ne var, neye ihtiyacımız var?

Mantık: **önce say, sonra karar ver, sonra tek seferde onaylat.** Bu kapının çıktısı, sonraki kapıların (çevre, malzeme, eskitme, peyzaj) iş emridir. Hiçbir doku ya da ürün bu listede olmadan sahneye girmez.

## Giriş koşulu

Kapı 1 geçildi.

## Yapılacaklar

### 1. Tara

Sahnedeki her malzemeyi, dokuyu ve modeli listele:

- Malzeme: adı, kaç nesnede kullanıldığı, kapladığı toplam yüzey alanı (m²).
- Doku: çözünürlük, hangi haritaların bulunduğu, dosya biçimi.
- Model: üçgen sayısı, kaç kopyası olduğu.

### 2. Önem ver

Her yüzeyi görünürlüğe göre sınıfla. Teslim kameraları henüz yoksa varsayılan: ana cephe, giriş ve zemin kat **yakın**; diğer cepheler **orta**; çatı ve arka taraf **uzak**. Kamera kapısından sonra bu sınıflar gerçek kameralara göre güncellenir.

| Sınıf | Anlamı | Doku yoğunluğu eşiği |
|---|---|---|
| yakın | Kameraya 10 m'den yakın ya da detay karesinde | 2000 px/m |
| orta | 10 ile 50 m | 1000 px/m |
| uzak | 50 m'den uzak | 500 px/m |
| görünmüyor | Hiçbir kameradan görünmez | Eşik yok |

### 3. Eşle

Her malzeme adını `depot/ceviri-tablosu.md` üzerinden bir depo koduna bağla. Tabloda olmayan terimi tahmin etme: listele ve Adım 6'da sor. Onaylanan her yeni eşleşmeyi tabloya ekle (bir kez çözülen terim bir daha sorulmaz).

### 4. Karar ver

Her satır dört durumdan birini alır:

| Durum | Koşul | Sonraki adım |
|---|---|---|
| **kalır** | Mevcut doku `tools/check_texture.py` denetimini geçiyor | Dokunulmaz |
| **yükseltilir** | Malzeme belli ama dokusu eşiğin altında | Depodaki karşılığıyla değiştirilir (Kapı 4) |
| **eksik** | Referansta tarif var, doku yok | Depodan seçilir; varsayım defterine `yorum` |
| **soru** | Depoda karşılığı yok ya da terim çözülemedi | Kullanıcıya sorulur ya da zor görev protokolü |

Adı konmuş malzeme ve renk kilitlidir: "yükseltilir" yalnızca aynı malzemenin daha kaliteli karşılığı demektir, başka bir malzeme değil.

### 5. İhtiyaç listesi

Karttaki cevaplara göre gereken ürünleri ekle. Kaynak sırası: zorunlu, tercihli, opsiyonel.

| İhtiyaç | Neye göre | Depodan |
|---|---|---|
| Gökyüzü ve atmosfer | Her projede | Ultra Dynamic Sky (zorunlu) |
| Hava ürünü | Seçilen profil: sis, yağmur, kar | EasyFog, EasyRain, EasySnow |
| Çim ve yer örtücü | Peyzaj var | Kentucky Bluegrass (zorunlu), White Clover |
| Çalı | Peyzaj var | Hedges Bundle Pack |
| Ağaç | Peyzaj, şehir iklimi, mevsim | Şehre uygun türler; Konya'da zeytin ve sekoya kullanılmaz |
| Arazi ve yol | Parsel dışı çevre | Brushify, Road Creator Pro |
| Su | Havuz ya da su öğesi var | Fluid Flux |
| Ateş | Şömine ya da ateş çukuru var | Realistic Fire VFX |
| Uzak plan orman | Çevrede ağaçlık alan | MAWI Broadleaf ya da Conifer |
| Dokular | "yükseltilir" ve "eksik" satırlar | Poliigon (zorunlu), sonra Fab |

Her ürünün seçilen render yoluyla (Path Tracer ya da Lumen) uyumunu depodaki kayıttan kontrol et. Kayıtta "test edilmedi" yazıyorsa listede işaretle.

### 6. Onay

Tek tablo sun: satır başına malzeme ya da ürün, durum, önerilen karşılık, önem sınıfı. Altında "soru" durumundaki satırlar için şıklı sorular. Onaylanan liste `<proje>/unreal-reality/envanter.md` olarak yazılır.

## Otomatik kontrol

- Sahnedeki her malzeme listede var (sayı tutuyor).
- "soru" durumunda satır kalmadı.
- Her "yükseltilir" ve "eksik" satırın bir depo kodu var.
- İhtiyaç listesindeki her ürün projede kurulu ya da kurulacak olarak işaretli.
- Ücretli kalem varsa karttaki bütçeyle karşılaştırıldı.

## Soru

"Bu liste doğru mu, eklemek ya da değiştirmek istediğin var mı?" Tam otomatikte sorulmaz; "soru" durumundaki satırlar bekletilir, geri kalanla devam edilir.

## Kayıt

- `envanter.md` proje klasöründe; sonradan eklenen her şey bu dosyaya işlenir.
- Varsayım defterine tüm "eksik" satırlar.
- Çeviri tablosuna yeni eşleşmeler (skill reposunda; kural değişikliği sayılmaz, veri eklemedir).
- Rapor: `raporlar/02-envanter`. Müşteri raporundaki "kullanılan malzemeler" bölümü bu listeden üretilir.
