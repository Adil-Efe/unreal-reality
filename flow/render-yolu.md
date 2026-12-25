# C yolu: en iyi render'ı al

Hazır bir Unreal sahnesinden, eldeki süre içinde alınabilecek en iyi kareyi ya da filmi almak. Sahnenin tamamı değil, **yalnızca kameranın gördüğü** ele alınır.

## 1. Hedef soruları

Sahneden okunabilen (mevcut kameralar, mevcut ışık, sürüm) sorulmaz, okunur ve teyit edilir. Kalanlar iki çağrıda sorulur.

**Çağrı 1**

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Ne alınacak? | Çıktı | Durağan kare · Film · İkisi de | Hayır |
| Hangi kameralar? | Kamera | Sahnedeki kameralar (Önerilen) · Yeni kameralar öner · İkisi de | Hayır |
| Hangi ışık ve hava? | Işık | Sahnedeki ışığı koru · Sahnedekini iyileştir (Önerilen) · Yeni profil seç | Hayır |
| Hangi formatlar? | Format | Yatay · Dikey · İkisi de (Önerilen) | Hayır |

**Çağrı 2**

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Hangi render yolu? | Yol | Path Tracer (Önerilen) · Lumen · İkisini karşılaştır, sonra karar ver | Hayır |
| Ne kadar derine inelim? | Derinlik | Dengeli (Önerilen) · Hızlı · Tam | Hayır |
| Ne kadar süre var? | Süre | Bugün · Birkaç gün · Sınır yok | Hayır |

- "Yeni profil seç" denirse `flow/soru-akisi.md` Tur 4 sorulur.
- "Yeni kameralar öner" denirse Kapı 10 aday üretir.
- Sahnede kamera yoksa "Sahnedeki kameralar" şıkkı çıkarılır.
- Çözünürlük ve film süresi Tur 6'dan sorulur.

## 2. Derinlik

| Derinlik | Sahneye ne kadar dokunulur | Kapılar | Ne zaman |
|---|---|---|---|
| **Hızlı** | Hiç. Yalnızca ışık, pozlama, kamera ince ayarı ve render ayarı | 7 (yalnızca ölçüm ve ince ayar), 10 (ince ayar), 13, 14, 15 | Süre bugün; sahne zaten iyi |
| **Dengeli** | Kamerada görünen kusurlar, eşik altı dokular, eksik yaşam izleri, ışık | Dar denetim; bulgulara göre 4, 5, 6, 7, 8, 9, 11'den gerekenler; sonra 10, 13, 14, 15 | Çoğu iş |
| **Tam** | B yolundaki denetimin tamamı ve seçilen düzeltmeler | `flow/analiz.md`, sonra 13, 14, 15 | Süre var; sahne başka işlerde de kullanılacak |

B yolu da seçildiyse derinlik sorulmaz: "tam" sayılır.

## 3. Dar denetim

`flow/analiz.md` ile aynı mantık, tek farkla: **yalnızca seçilen kameralardan görünen** şeyler incelenir.

1. Her kameradan iki kare: sahnenin kendi ışığıyla ve nötr muayene ışığında.
2. Her kamerada görünen yüzeyleri listele; görünürlük sınıfını (yakın, orta, uzak) gerçek kamera mesafesinden hesapla.
3. Yalnızca bu yüzeyler için: doku kalitesi (`check_texture.py`), eskitme, çakışma ve titreme, zemine oturma.
4. Kareleri ölç (`measure_frame.py`).
5. Kamerayı denetle: düşey çizgiler, odak uzaklığı, yükseklik, güneş yönü, sahne kenarı.

Sahneye dokunulmaz. Kameradan görünmeyen her şey kapsam dışıdır ve raporda "bakılmadı" olarak belirtilir.

## 4. Yapılacaklar

Bulgular **kareye etkisine** göre sıralanır. Etki, bulgunun kadrajda kapladığı alan ve konumuyla tartılır: ana cephedeki eşik altı doku, köşedeki bir çakışmadan önce gelir.

Sun: her kamera için mevcut kare, en yakın referans, sıralı bulgu listesi, her bulgunun emeği ve **tahmini toplam süre**.

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Hangilerini yapalım? | Kapsam | Önerilenleri uygula (Önerilen) · Hepsini uygula · Listeden seçeceğim · Hiçbirini; doğrudan render al | Hayır |

"Önerilenler": seçilen süreye sığan, etkisi en yüksek bulgular. "Hızlı" derinlikte bu soru sorulmaz.

Seçilen işler ait oldukları kapıların yönergesiyle ve kapı sırasıyla yapılır. Mevcut sahnede sadakat kuralı geçerlidir (`policies/sadakat.md`, "Mevcut sahne").

## 5. Render

Kapı 13'teki merdiven aynen: önizleme, deneme, (film için) titreme denemesi, final.

"İkisini karşılaştır" seçildiyse deneme basamağında aynı kameradan Path Tracer ve Lumen kareleri yan yana gösterilir, süre tahminleriyle; kullanıcı seçer.

Deneme karesinde gerçeklik sorusu sorulur. Kullanıcı onayladıysa ve ölçüm GEÇTİ ise manipülasyon sorusu **sorulmaz**; finale geçilir.

## 6. Manipülasyon sorusu

Şu üç koşuldan biri varsa, deneme karesinden sonra sorulur:

- Ölçüm KALDI ya da SINIRDA,
- Kullanıcı deneme karesini yetersiz buldu,
- Kullanıcı kendisi istedi.

Kartta `manipulasyon: hayir` yazıyorsa sorulmaz: sorun Unreal'de düzeltilir ya da kare olduğu gibi teslim edilir.

Önce sorunu adlandır ve hangi basamağın çözeceğini söyle (`gates/14-son-islem.md`, "Sorunu adlandır"). Sonra:

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Bu kareye ne uygulayalım? | Yöntem | Yalnızca renk ve ton · Bölgesel düzeltme · Tüm görüntü · Unreal'de düzelt | Hayır |

Adlandırılan sorunu çözen şık ilk sıraya alınır ve "(Önerilen)" etiketini taşır. "Olduğu gibi teslim et" cevabı "Diğer" ile gelir. Kartta `manipulasyon: yalnizca-renk-ton` yazıyorsa bölgesel ve tüm görüntü şıkları çıkarılır.

**"Tüm görüntü"** seçilirse araç sorulur:

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Hangi araçla? | Araç | ChatGPT · Google Flow · ReRender | Hayır |

Araç önerisi: ilk projelerde aynı kare üç araçla denenir, bindirme puanı ve kullanıcı tercihi `catalog/hata-katalogu.md` dosyasına yazılır; yeterli kayıt birikince önerilen araç oradan gelir. O zamana kadar hiçbiri "(Önerilen)" etiketini taşımaz.

Birden fazla kare varsa soru kare kare sorulmaz: aynı sorunu taşıyan kareler gruplanır ve grup için bir kez sorulur. "Bu karara diğer karelerde de uy" cevabı karta yazılır.

Uygulama, sadakat kontrolü ve kayıt: `gates/14-son-islem.md`.

Tam otomatikte: birinci ve ikinci basamak sorulmadan uygulanır; tüm görüntü uygulanmaz, kare `insan-gozu-gerekli` olur.

## 7. Teslim

Kapı 15. Rapor, bu yolda şunları ayrıca içerir: bakılmayan alanlar, uygulanmayan bulgular ve sahnenin başka kameralardan aynı kalitede görünmeyebileceği uyarısı.

## Kayıt

Kartta `yollar: C`, derinlik, seçilen kameralar ve süre. Uygulanmayan bulgular `yapilacaklar.md` içinde `bekliyor` olarak kalır; sahneye sonradan B yoluyla dönülürse oradan devam edilir.
