# Kapı 2: Envanter

**Katman:** doğruluk. **Soru:** elimizde ne var, neye ihtiyacımız var?

Mantık: **önce say, sonra karar ver, sonra tek seferde onaylat.** Projedeki her malzeme ve ürün burada analiz edilip listelenir. Bu kapının çıktısı, sonraki kapıların (çevre, malzeme, eskitme, peyzaj) iş emridir. Hiçbir doku ya da ürün bu listede olmadan sahneye girmez; doku denetimini geçmeyen doku hiçbir durumda kullanılmaz.

## Giriş koşulu

Kapı 1 geçildi. Kartta `peyzaj`, `yapay_isik` ve `yasam_izleri` dolu; değilse önce üçünü tek ekranda sor (`flow/soru-akisi.md`, "Tur 5").

## Yapılacaklar

### 1. Tara

Sahnedeki her malzemeyi, dokuyu ve modeli listele:

- Malzeme: adı, kaç nesnede kullanıldığı, kapladığı toplam yüzey alanı (m²).
- Doku: çözünürlük, hangi haritaların bulunduğu, dosya biçimi.
- Model: üçgen sayısı, kaç kopyası olduğu.

### 2. Önem ver

Her yüzeyi görünürlüğe göre sınıfla; ölçüt, karttaki `taslak` kameralara en yakın mesafesidir. Taslak kamera yoksa varsayılan: ana cephe, giriş, zemin kat ve göz hizasından görünen yol ile kaldırım **yakın**; diğer cepheler **orta**; çatı ve arka taraf **uzak**. Filmde ve gezilebilir çıktıda sınıf, yol boyunca en yakın mesafeye göre verilir. Kamera kapısından sonra bu sınıflar gerçek kameralara göre güncellenir.

| Sınıf | Anlamı | Doku yoğunluğu eşiği |
|---|---|---|
| yakın | Kameraya 10 m'den yakın ya da detay karesinde | 2000 px/m |
| orta | 10 ile 50 m | 1000 px/m |
| uzak | 50 m'den uzak | 500 px/m |
| görünmüyor | Hiçbir kameradan görünmez | Eşik yok |

Eşikler tabandır; mercek ve görüntü boyutuna göre yükselten formül Kapı 4'tedir.

### 3. Eşle

Her malzeme adını `depot/ceviri-tablosu.md` üzerinden kaynağa ve ürün kimliğine bağla. Tabloda olmayan terimi tek tek sorma, karşılığını öner:

1. Terimi adından, dokusundan ve referans görselden malzeme türüne çevir.
2. Önce Poliigon'da, yoksa Fab'da ara: aynı tür, en yakın renk, aynı modül ölçüsü (tuğla, karo, panel).
3. Ürün sayfasından çözünürlüğü ve gerçek genişliği oku. Eşiği tutmayan (piksel ÷ metre) ya da gerçek genişliği yazmayan aday gösterilmez.
4. Kadrajda en çok yer kaplayan en fazla dört malzemede üç aday hazırla; ötekilerde birini sen seç.

Adayların sırasını kapı raporuna yaz: seçilen doku Kapı 4'te indirilir, denetimden kalırsa sıradakine geçilir.

### 4. Karar ver

Her satır dört durumdan birini alır:

| Durum | Koşul | Sonraki adım |
|---|---|---|
| **kalır** | Mevcut doku `tools/check_texture.py` denetimini geçiyor; dosyası elde yoksa bilgisi Unreal'den okunur (Kapı 4) | Dokunulmaz |
| **yükseltilir** | Malzeme belli ama dokusu eşiğin altında | Aynı malzemenin kaliteli karşılığıyla değiştirilir (Kapı 4) |
| **eksik** | Referansta tarif var, doku yok | Önerilen karşılık seçilir; varsayım defterine `yorum` |
| **soru** | Poliigon'da da Fab'da da doku denetimini geçen adayı bulunamadı | Kullanıcıya sorulur ya da zor görev (`policies/sadakat.md`, "Zor görev"); tam otomatikte bekler |

Adı konmuş malzeme ve renk kilitlidir: "yükseltilir" yalnızca aynı malzemenin daha kaliteli karşılığı demektir, başka bir malzeme değil.

### 5. İhtiyaç listesi

Karttaki cevaplara göre gereken ürünleri ekle. Kaynak sırası: zorunlu, tercihli, opsiyonel.

| İhtiyaç | Neye göre | Kapı | Depodan |
|---|---|---|---|
| Gökyüzü ve atmosfer | Her projede | 7 | Ultra Dynamic Sky (zorunlu) |
| Hava ürünü | Seçilen profil | 7 | `profiles/hava-profilleri.md` tablosundaki yardımcı ürün |
| Çim ve yer örtücü | Peyzaj var | 6 | Kentucky Bluegrass (zorunlu), White Clover |
| Çalı | Peyzaj var | 6 | Hedges Bundle Pack |
| Ağaç | Peyzaj, projenin iklimi, mevsim | 6 | İklime uygun türler; iklim dışı tür (Konya'da zeytin, sekoya) yalnızca istenirse |
| Yakın plan ağaç | Ön planda ağaç var | 6 | stüdyo seçecek |
| Arazi ve yol | Parsel dışı çevre | 3 | Brushify, Road Creator Pro |
| Su | Havuz ya da su öğesi var | 6 | Fluid Flux |
| Ateş | Şömine ya da ateş çukuru var | 8 | Realistic Fire VFX |
| Uzak plan orman | Çevrede ağaçlık alan | 3 | MAWI Broadleaf ya da Conifer |
| İnsan, araç, dış mekân eşyası | `yasam_izleri` cevabı; filmde ve gezilebilir çıktıda insan hareketli | 9 | stüdyo seçecek |
| Sokak öğesi | Kadrajda sokak var | 3, 9 | stüdyo seçecek |
| Armatür ve ışık dosyası | `yapay_isik` cevabı | 8 | stüdyo seçecek |
| Pencere arkası | Camlı cephe var | 4 | stüdyo seçecek |
| Dokular | "yükseltilir" ve "eksik" satırlar | 4 | Poliigon (zorunlu), sonra Fab |

"stüdyo seçecek" yazan rolde depodaki satıra bak: ürün seçilmişse onu kullan, seçilmemişse Fab'dan bir aday bul ve fiyatını yaz.

### 6. Onay

Hepsi tek seferde, bu sırayla:

1. **Üç adaylı malzemeler.** Malzeme başına, ürün sayfalarındaki görsellerden tek levha göster; sorular tek ekranda gelir. Önerdiğin aday 1 numaradır.

   ```
   python "<skill>/tools/compare_sheet.py" --levha --cikti "<veri>/kiyas/02-E01-adaylar.png" "<aday 1>" "<aday 2>" "<aday 3>"
   ```

   | Soru | Başlık | Şıklar | Çoklu |
   |---|---|---|---|
   | Cephe taşı için hangi aday kullanılsın? | Cephe taşı | 1 (Önerilen) · 2 · 3 · Başka aday göster | Hayır |

2. **Ürünü seçilmemiş roller.** Adayları fiyatlarıyla tek listede göster, hepsi için bir kez sor:

   | Soru | Başlık | Şıklar | Çoklu |
   |---|---|---|---|
   | Eksik ürünler için ne yapalım? | Ürünler | Listedeki adayları kullan (Önerilen) · Elimizdeki paketleri kullan · Yalnızca ücretsiz olanları kullan · Bu işte kullanma | Hayır |

3. **Tek tablo:** satır başına malzeme ya da ürün, durum, önerilen karşılık, önem sınıfı, ücretli kalemde fiyat; altında "soru" durumundaki satırlar için şıklı sorular. Fiyatı burada onaylanmayan kalem satın alınmaz. Tablonun sorusu kapının sorusudur.

Liste `<veri>/envanter.md` olarak yazılır; malzeme tablosunun başlığı her projede aynıdır:

| Kod | Malzeme (eski) | Önem | Durum | Karşılık (yeni) | Kaynak ve ürün kimliği | Çözünürlük | Gerçek ölçü | Denetim |
|---|---|---|---|---|---|---|---|---|

Kod `E01`, `E02` diye gider. "Malzeme (eski)" özgün varlığın adı ve takılı olduğu nesne grubudur; bir malzemeyi geri alma bu satırdan yapılır. İhtiyaç listesi aynı dosyada ayrı tablodur.

## Otomatik kontrol

- Sahnedeki her malzeme listede var (sayı tutuyor).
- "soru" durumunda satır kalmadı ya da tam otomatikte bekleyen olarak listelendi.
- Her "yükseltilir" ve "eksik" satırın kaynağı ve ürün kimliği var.
- İhtiyaç listesindeki her ürün projede kurulu ya da kurulacak olarak işaretli.
- Ücretli her kalemin fiyatı tabloda yazıyor.

## Soru

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Bu liste doğru mu? | Envanter | Evet, devam · Değiştireceklerim var | Hayır |

Tam otomatikte sorulmaz: ilk adaylar giydirilir, üç adayın levhası dönüş özetinde gösterilir. Yalnızca "soru" durumundaki satırlar ve satın alma bekletilir, geri kalanla devam edilir. Ücretli aday beklerken rol boş kalmaz: önce eldeki paket, sonra ücretsiz aday kullanılır; ikisi de yoksa rol bekler ve özete yazılır.

## Onaydan sonra: ürünü dene

Sahne kurulmadan önce yapılır; bitmeden Kapı 3'e geçilmez. Her ürünün seçilen render yoluyla (Path Tracer ya da Lumen) uyumunu depodaki kayıttan kontrol et; film yolu belli değilse iki yola göre de bak. Kayıtta "test edilmedi" yazıyorsa ürünü boş bir seviyeye koy, iki yolda da küçük bir deneme karesi al ve sonucu depoya yaz (tam otomatikte iç raporun "Skill için öneriler" bölümüne).

Bozuk çıkarsa önce ayarını düzeltip yeniden dene (`catalog/hata-katalogu.md`, "Render"). Yine bozuksa ürünün adını vererek sor:

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Bu ürün render'da düzgün çıkmıyor, ne yapalım? | Bozuk ürün | Yalnızca bu işte benzerini kullan (Önerilen) · Öteki render yoluna geç · Böyle kalsın | Hayır |

## Kayıt

- `envanter.md` proje klasöründe; sonradan eklenen her şey bu dosyaya işlenir.
- Varsayım defterine tüm "eksik" satırlar.
- Çeviri tablosuna yalnızca onaylanan eşleşmeler, depoya stüdyonun seçtiği ürünler (skill reposunda; kural değişikliği sayılmaz, veri eklemedir). Yazılan bir daha sorulmaz.
- Rapor: `raporlar/02-envanter-<tarih>.md`. Müşteri raporundaki "kullanılan malzemeler" bölümü bu listeden üretilir.
