# C yolu: en iyi render'ı al

Hazır bir Unreal sahnesinden, eldeki süre içinde alınabilecek en iyi kareyi ya da filmi almak. Sahnenin tamamı değil, **yalnızca kameranın gördüğü** ele alınır.

## 1. Hedef soruları

Sahneden okunabilen (mevcut kameralar, mevcut ışık, sürüm) sorulmaz, okunur ve teyit edilir; çıktı karttan okunur. Kalanlar Tur 1'in hemen ardından, seçilen yollar başlamadan, bir kez ve iki çağrıda sorulur. Sahnede kamera varsa önce onlardan alınmış "şu anki hali" karelerini göster: editör görünümünden önizleme, hiçbir şey kaydedilmez.

**Çağrı 1**

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Hangi kameralar kullanılsın? | Kamera | Sahnedeki kameralar (Önerilen) · Yeni kameralar öner · İkisi de | Hayır |
| Işık ve hava nasıl olsun? | Işık | Sahnedekini iyileştir (Önerilen) · Sahnedeki ışığı koru · Yeni profil seç | Hayır |
| Hangi render yolunu kullanalım? | Yol | Path Tracer (Önerilen) · Lumen · İkisini karşılaştır, sonra karar ver | Hayır |
| Ne kadar süremiz var? | Süre | Bugün · Birkaç gün · Sınır yok | Hayır |

**Çağrı 2**

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Ne kadar derine inelim? | Derinlik | Hızlı · Dengeli · Tam | Hayır |

Önerilen derinlik süreden çıkar: Bugün için Hızlı, Birkaç gün için Dengeli, Sınır yok için Tam. O şık ilk sıraya alınır ve "(Önerilen)" etiketini taşır. Işık sorusunda "Yeni profil seç" dendiyse "Hızlı" gösterilmez: yeni ışık, sahneye dokunmayı gerektirir.

- **A da seçildiyse** yalnızca `Yol` ve `Süre` sorulur; kamera ve ışık sahne kurulurken belirlenir, derinlik yoktur.
- **B de seçildiyse** derinlik sorulmaz (bölüm 2); denetimin teslim kameraları burada seçilenlerdir.
- Sahnede kamera yoksa kamera sorusu sorulmaz. O zaman ve yeni kamera istenince adaylar denetimden önce üretilir (`gates/10-kamera.md`, "Taslak kareler").
- "Sahnedekini iyileştir" ve "Sahnedeki ışığı koru" cevaplarında ışık en yakın profile bağlanır ve teyit edilir (`flow/analiz.md`, "1. Oku"); hangisinin seçildiği Kapı 7'nin notuna yazılır. İyileştirme mevcut gökyüzü sisteminin ayarlarıyla sınırlıdır (`policies/sadakat.md`, "Mevcut sahne"). Bu sistem bir render yoluyla uyumsuzsa şıklardan önce söyle.
- Kartta önceki işten onaylı hava profili varsa ışık sorusunun ilk şıkkı "Önceki işin havası: <profiller> (Önerilen)" olur, "Sahnedekini iyileştir" düşer; kayıtlı ışık durumu çağrılır, Tur 4 sorulmaz.
- "Yeni profil seç" denirse önce konum, kuzey, ana cephe ve şehir istenir, sonra `flow/soru-akisi.md` Tur 4 sorulur.
- Manipülasyona izin verildiyse mimari nesne listesi de teyit edilir (`flow/analiz.md`, "1. Oku").
- Süre karta saat olarak yazılır (`sure_siniri`). "Bugün" için kalan çalışma saatini, "Birkaç gün" için gün sayısını ve bilgisayarın günde kaç saat çalışabileceğini düz mesajla iste; "Sınır yok" için `yok` yaz.
- Ölçü ve film süresi Tur 6'da sorulur.

## 2. Derinlik

Derinlik ne olursa olsun, sahneye ilk dokunuştan önce kaydedilmemiş değişiklik sorulur ve kontrol noktası alınır (`policies/sadakat.md`, "Mevcut sahne").

| Derinlik | Sahneye ne kadar dokunulur | Kapılar | Ne zaman |
|---|---|---|---|
| **Hızlı** | Nesne, malzeme ve peyzaj değişmez; ışık, pozlama ve render ayarı değişir. Kamera düzeltmesi kopya kamerada yapılır. Bu seçim onaydır, ayrıca sorulmaz; önce kontrol noktası alınır. | 7 (yalnızca ölçüm ve ince ayar), 10 (ince ayar, çekim listesi), 13, 14, 15 | Süre bugün; sahne zaten iyi |
| **Dengeli** | Kamerada görünen kusurlar, eşik altı dokular, eksik yaşam izleri, ışık | Dar denetim; bulgulara göre 4, 5, 6, 7, 8, 9, 11'den gerekenler; sonra 10, 13, 14, 15 | Çoğu iş |
| **Tam** | B yolundaki denetimin tamamı ve seçilen düzeltmeler | `flow/analiz.md`, sonra 10, 13, 14, 15 | Süre var; sahne başka işlerde de kullanılacak |

B yolu da seçildiyse derinlik sorulmaz: "tam" sayılır.

- Yeni ya da dikey kamera eklemek sahneye dokunmak sayılmaz.
- "Sahnedeki ışığı koru" denmişse Kapı 7 yalnızca ölçer, ışığa dokunmaz.
- "Hızlı"da kıyas kamerası kurulmaz: ölçüm ve kıyas seçilen kameralardan yapılır, önce karesi "şu anki hali"dir.

## 3. Dar denetim

Yalnızca "dengeli" derinlikte yapılır; "tam"da yerini `flow/analiz.md` alır, A da seçildiyse yapılmaz.

`flow/analiz.md` ile aynı mantık, "Değişmez kural" bölümündeki geçici kopya dahil; tek farkla: **yalnızca seçilen kameralardan görünen** şeyler incelenir.

1. Her kameradan iki kare: sahnenin kendi ışığıyla ve nötr muayene ışığında (`gates/04-malzeme.md`, "Muayene ışığı").
2. Her kamerada görünen yüzeyleri listele; görünürlük sınıfını (yakın, orta, uzak) gerçek kamera mesafesinden hesapla.
3. Yalnızca bu yüzeyler için: doku kalitesi (`check_texture.py`), eskitme, çakışma, zemine oturma; film isteniyorsa titreme.
4. Kareleri ölç (`measure_frame.py`).
5. Kamerayı denetle: düşey çizgiler, odak uzaklığı, yükseklik, güneş yönü, sahne kenarı.

Özgün sahneye dokunulmaz. Kameradan görünmeyen her şey kapsam dışıdır ve raporda "bakılmadı" olarak belirtilir.

## 4. Yapılacaklar

Bulgular **kareye etkisine** göre sıralanır. Etki, bulgunun kadrajda kapladığı alan ve konumuyla tartılır: ana cephedeki eşik altı doku, köşedeki bir çakışmadan önce gelir.

Sun: her kamera için mevcut kare, en yakın gerçek fotoğraf, sıralı bulgu listesi, her bulgunun emeği ve **tahmini toplam süre**.

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Hangilerini yapalım? | Kapsam | Önerilenleri uygula (Önerilen) · Hepsini uygula · Listeden seçeceğim · Hiçbirini; doğrudan render al | Hayır |

"Önerilenler": seçilen süreye sığan, etkisi en yüksek bulgular. "Hızlı" derinlikte bu soru sorulmaz; "tam"da yerini `flow/analiz.md`, "6. Sor" tutar. Render sorularında seçilen ışık onaylı iştir; bu cevap ne olursa olsun Kapı 7 (güneş ufkun altındaysa Kapı 8 de) yürür. Tam otomatikte de sorulmaz: önerilenlerin kritik olanları uygulanır, kilitli öğeye dokunanlar bekler.

Seçilen işler ait oldukları kapıların yönergesiyle ve kapı sırasıyla yapılır; onaylanan satır ve açık kalan bulgu `flow/analiz.md`, "7. Uygula" bölümündeki gibi işlenir. Mevcut sahnede sadakat kuralı geçerlidir (`policies/sadakat.md`, "Mevcut sahne").

## 5. Render

A da seçildiyse C yolu buradan başlar.

Kapı 13'teki merdiven aynen: önizleme, deneme, (film için) titreme denemesi, final. Film kareleri Kapı 14'ten sonra videoya çevrilir (`recipes/render.md`, "Film birleştirme").

"İkisini karşılaştır" seçildiyse deneme basamağında aynı kameradan Path Tracer ve Lumen kareleri yan yana gösterilir, süre tahminleriyle; kullanıcı seçer, seçim `render_yolu` alanına yazılır.

Deneme karesinde gerçeklik sorusu sorulur. Kullanıcı onayladıysa ve KALDI yoksa manipülasyon sorusu **sorulmaz**; finale geçilir. KALDI çıkarsa `policies/olcum-ve-onay.md` bölüm 2 uygulanır.

## 6. Manipülasyon sorusu

Şu üç koşuldan biri varsa, deneme karesinden sonra sorulur:

- Ölçüm KALDI ve kullanıcı "Görüntüyü iyileştir" dedi,
- Kullanıcı deneme karesini yetersiz buldu,
- Kullanıcı kendisi istedi.

Kartta `manipulasyon: hayir` yazıyorsa manipülasyon şıkkı sunulmaz: sorun Unreal'de düzeltilir ya da kare olduğu gibi teslim edilir.

Önce sorunu adlandır ve hangi basamağın çözeceğini söyle (`gates/14-son-islem.md`, "Sorunu adlandır"). Yöntem, basamak ve araç soruları, şıkların nasıl daralacağı, karelerin nasıl gruplanacağı ve kararın finale nasıl taşınacağı `policies/son-islem.md`, "Akış" bölümündedir. "Bu karara diğer karelerde de uy" cevabı karta yazılır.

Uygulama, sadakat kontrolü ve kayıt: `gates/14-son-islem.md`. Tam otomatikte sorulmaz; ne yapılacağı `policies/son-islem.md`, "Tam otomatikte" bölümündedir.

## 7. Teslim

Kapı 15. Rapor, bu yolda şunları ayrıca içerir: bakılmayan alanlar, uygulanmayan bulgular ve sahnenin başka kameralardan aynı kalitede görünmeyebileceği uyarısı.

## Kayıt

Kartta `yollar`, `derinlik`, `render_yolu` ve `sure_siniri`; seçilen kameralar Kameralar tablosunda, `Işıklar` sütunu dolu. Uygulanmayan bulgular `yapilacaklar.md` içinde `bekliyor` olarak kalır; sahneye sonradan B yoluyla dönülürse oradan devam edilir.
