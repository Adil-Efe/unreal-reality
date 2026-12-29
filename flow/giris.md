# Giriş kapısı

Her yeni işin ilk sorusu: **ne yapmak istiyorsunuz?** Cevap, hangi yolların hangi sırayla yürüneceğini belirler. Proje kartı zaten varsa bu kapı atlanır ve kalınan yerden devam edilir; kullanıcı yeni bir iş isterse (örneğin bitmiş projeden yeni render) aşağıdaki "Aynı projede yeni iş" bölümü uygulanır.

## Beş yol

| Kod | Yol | Ne zaman | Ne yapar | Dosya |
|---|---|---|---|---|
| A | Unreal'e geçir | Max, AutoCAD ya da tarif var; Unreal sahnesi yok | Sahneyi kurar: Kapı 1 ile 12; sunum modu ya da dijital ikiz isteniyorsa ardından Kapı 15 | `flow/soru-akisi.md`, `gates/` |
| B | Projeyi analiz et | Unreal sahnesi var | Sahneye dokunmadan denetler; eksikleri ve yapılacakları çıkarır | `flow/analiz.md` |
| C | En iyi render'ı al | Unreal sahnesi var; amaç kare ya da film | Kameranın gördüğünü denetler, render alır, gerekirse manipülasyon sorar | `flow/render-yolu.md` |
| E | Yalnızca ayarla gerçekçi yap | Unreal sahnesi bitmiş; doku ve model değişmesin isteniyor | Işık, malzeme, lamba ve render ayarlarını deneme sahnesinde işe yarayan değerlere getirir; tek komutla geri alınır | `flow/ayar-yolu.md` |
| D | Yalnızca manipülasyon | Elde hazır kare var | Unreal açılmaz; son işlem tek başına ya da öteki işlerin ardından çalışır | `flow/yalniz-manipulasyon.md` |

## Soru

AskUserQuestion bir soruda en fazla dört şık kabul eder. Bu yüzden A, B, C ve "Hepsi" birinci soruda, E ikinci, D üçüncü soruda durur. Üçü **aynı çağrıda** sorulur.

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Ne yapmak istiyorsunuz? | İş | Hepsi: uçtan uca · Unreal'e geçir · Projeyi analiz et · En iyi render'ı al | Evet |
| Hazır bir Unreal projesi, doku ve model değiştirmeden yalnızca ayarlarla gerçekçi yapılsın mı? | Ayar modu | Hayır, yukarıda seçtiğim iş yapılsın · Evet, yalnızca ayarlarla | Hayır |
| Render'dan sonra karede manipülasyon yapılsın mı? | Manipülasyon | Gerekirse evet; deneme karesinden sonra sorulsun (Önerilen) · Yalnızca renk ve ton · Hayır: Unreal karesi teslim edilir · Elimde hazır kare var: yalnızca manipülasyon | Hayır |

Şık açıklamaları:

- **Hepsi: uçtan uca:** sahne yoksa kurulur, sonra bağımsız denetimden geçer, render alınır, gerekiyorsa manipülasyon uygulanır.
- **Unreal'e geçir:** referanstan sahneyi kurar; render almaz.
- **Projeyi analiz et:** mevcut sahneye dokunmadan eksik ve yapılacaklar listesi çıkarır.
- **En iyi render'ı al:** mevcut sahneden en iyi kareyi almak için gerekenleri yapar.
- **Evet, yalnızca ayarlarla:** ışık, yüzey, lamba ve render ayarları değişir; doku, model, renk ve kadraj aynı kalır. Kopyada çalışır, geri alınabilir.

Kullanıcı ilk mesajında niyetini açıkça söylediyse ("şu projeden render al") birinci soruyu sorma; karta yaz ve yola gir. C varsa manipülasyon yine sorulur.

## Cevabın yorumu

**"Elimde hazır kare var"** tek başına seçildiyse yalnızca D yolu yürür. Birinci soruda bir iş de seçildiyse tek soruyla teyit et; "ek olarak" cevabında D en sona eklenir, öteki işler silinmez:

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Elinizdeki hazır kareyi nasıl ele alalım? | Hazır kare | Seçtiğim işlere ek olarak, en sonda (Önerilen) · Yalnızca hazır kare işlensin | Hayır |

**"Hepsi"** seçildiyse yanında başka ne seçilmiş olursa olsun A, B ve C birlikte seçilmiş sayılır.

**"Evet, yalnızca ayarlarla"** seçildiyse E yürür. Birinci soruda ayrıca "Hepsi" ya da "Unreal'e geçir" seçilmişse çelişki vardır; tek soruyla teyit et:

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Ayar modu bitmiş sahne ister, sahne kurmaz. Hangisini yapalım? | Teyit | Yalnızca ayar modu (Önerilen) · Önce sahne kurulsun, ayar modu olmasın | Hayır |

Birden fazla yol seçildiğinde **sıra her zaman A, B, E, C'dir** ve her yol bir öncekinin çıktısını kullanır; D varsa en sonda yürür:

| Seçim | Ne olur |
|---|---|
| A | Kapı 1 ile 12. Render alınmaz; yalnızca kapıların kıyas kareleri. Sunum modu ya da dijital ikiz isteniyorsa Kapı 15 ile, değilse kısa iç raporla kapanır (`gates/15-teslim.md`, "İşin kapanışı") |
| B | Denetim raporu ve yapılacaklar listesi; uygulama ayrıca sorulur |
| C | Render soruları, derinliğe göre dar denetim, Kapı 13 ile 15 |
| A + B | Sahne kurulur, sonra kurulum notlarını görmeyen ayrı bir göz denetler (`flow/analiz.md`, "Sahneyi az önce biz kurduysak") |
| A + C | Tam hat: Kapı 1 ile 15. Dar denetim yapılmaz; C, `flow/render-yolu.md` bölüm 5'ten başlar |
| B + C | Render soruları denetimden önce sorulur; seçilen kameralarla tam denetim, seçilen düzeltmeler, sonra render. C'nin dar denetimi atlanır (B onu kapsar) |
| E | Işık, malzeme ve lamba ayarları, sonra render: `flow/ayar-yolu.md`. Render bu yolun içindedir, C ayrıca seçilmez |
| B + E | Önce denetim; bulgulardan ayarla çözülenler E ile yapılır, ötekiler `yapilacaklar.md` içinde bekler |
| E + C | E sayılır; render soruları bir kez sorulur |
| A + B + C (Hepsi) | Kapı 1 ile 12, bağımsız denetim ve düzeltmeler, Kapı 13 ile 15 |

Manipülasyon cevabı karta `manipulasyon` alanına yazılır: `evet`, `yalnizca-renk-ton` ya da `hayir`. C ve E seçilmediyse cevap kullanılmaz, `-` yazılır; C sonradan eklenirse o zaman sorulur. D varsa `evet` yazılır. Yöntem şimdi sorulmaz; gerekirse deneme karesinden sonra sorulur (`flow/render-yolu.md`, "6. Manipülasyon sorusu").

## Durum kontrolü

Yola girmeden önce seçimin sahnenin durumuyla uyuştuğunu doğrula. Çıktıyla ilgili satırlara Tur 1'den hemen sonra bakılır:

| Durum | Ne yaparsın |
|---|---|
| A seçildi ama Unreal projesinde zaten dolu bir sahne var | Sor: mevcut sahnenin üzerine mi devam edilsin (B'ye çevir), yeni seviyede mi kurulsun? Mevcut sahnenin üzerine yazma |
| A seçildi, Unreal projesi yok | Kullanıcıdan boş bir proje açmasını iste; gerekenlerin tek listesi `gates/01-aktarim.md`, "Hazırlık" |
| A yarıda, C istendi | Açık kapıları göster ve sor: önce onlar mı bitsin, sahnenin bugünkü haliyle mi render alınsın? |
| B, C ya da E seçildi ama Unreal sahnesi yok ya da boş | Söyle: önce sahnenin kurulması gerekir; A'yı eklemeyi öner |
| Unreal bağlantısı yok (A, B, C ya da E) | Eksik olanı adıyla söyle (`SKILL.md`, "Unreal ile çalışma"); sahne hakkında tahmin yürütme |
| Çıktı kare ya da film, ama C de E de seçilmedi | Render alınmayacağını söyle, C'yi eklemeyi öner |
| Çıktı yalnızca sunum modu ya da dijital ikiz, ama yalnızca C seçildi | Uyar: C yalnızca kare ve film üretir, gezilebilir uygulama Kapı 12'de kurulur. Çıktıyı mı, işi mi değiştireceğini sor |
| D seçildi ama kare yanında Unreal çıktıları (EXR, maske) da var | Söyle: bunlar varsa sadakat kontrolü tam yapılabilir; yollarını iste |

## Yola göre sorulacaklar

Giriş sorusundan sonra `flow/soru-akisi.md` içindeki turlardan yalnızca seçilen yolun ihtiyaç duyduğu sorular sorulur. Birden fazla yolda aynı soru bir kez sorulur; A varsa A sütunu geçerlidir.

| Tur | A | B | C |
|---|---|---|---|
| 0 Kimlik (ad, müşteri, konum, kuzey, ana cephe) | Evet | Evet | Ad ve müşteri |
| 1 Çıktı, ayar, çalışma biçimi | Evet | Evet | Evet |
| Render soruları (`flow/render-yolu.md` bölüm 1), Tur 1'in hemen ardından | C de varsa: render yolu ve süre | C de varsa: derinlik dışında hepsi | Evet |
| 2 Şehir ve dosya envanteri | Evet | Evet (referans dosyası var mı diye) | Hayır |
| 3 Referans | Evet | Evet | Evet |
| 4 Hava | Evet | Hayır (sahnedeki okunur) | Hayır (sahnedeki okunur) |
| 5 İçerik (eskitme, peyzaj, yapay ışık, yaşam izleri) | Kendi kapısında | Yalnızca hedef: `flow/analiz.md`, "Denetimden önce sor" | Derinlik "dengeli" ya da "tam" ise, düzeltmenin açtığı kapıda |
| 6 Teslim (ölçü, süre, dış servis izni, rapor) | Evet | Dış servis izni ve rapor; yalnızca düzeltme uygulatılınca | Evet |

- E yolu C sütununu kullanır; ışık değişecekse konum ve kuzey de istenir. Kendi soruları `flow/ayar-yolu.md` bölüm 2'dedir.
- C'de "Yeni profil seç" denirse konum bilgileri ve Tur 4 de sorulur (`flow/render-yolu.md` bölüm 1).
- Tam otomatikte sonraya bırakılan soruların hepsi başta sorulur.
- D yolunun bütün sorularını `flow/yalniz-manipulasyon.md` sorar.

B yolunda sahneden okunabilen hiçbir şey sorulmaz; okunan değerler karta `sahneden-okundu` notuyla yazılır.

## Aynı projede yeni iş

Bitmiş işten sonra aynı projede yeni bir şey istenirse (örneğin iki kare daha):

1. Kartın o günkü halini `<veri>/kart-is-<no>.md` olarak sakla (`<no>` biten işin numarası, ilk iş 1); kartın "İşler" tablosunda o işin satırı yoksa ekle.
2. Giriş sorusunu yeniden sor.
3. Proje bilgisini (kimlik, konum, dosyalar) yeniden sorma. Kartın Niyet, Teslim, Kameralar, Render ve Manipülasyon bölümleri yeni iş için yeniden doldurulur: her soruda eski değer önerilen şık olur ve bir kez teyit edilir. Kamera kodları işler arasında sürer: son kod `K03` ise yeni kamera `K04` olur. Kıyas kameralarının satırları (`KK1` ile `KK5`) kalır.
4. Kapı 10, 13, 14 ve 15 yeniden `bekliyor` olur. Öteki kapıların durumu kalır; sahne o günden beri değiştiyse `policies/olcum-ve-onay.md` bölüm 7 uygulanır.

## Kayıt

Karta:

- `yollar:` seçilen kodlar sırayla (örnek: `A, B, C`; E, C'den önce; D en sonda)
- `manipulasyon:` `evet` | `yalnizca-renk-ton` | `hayir` | `-`
- `model_kaynagi` ve `referans_durumu` Tur 2'de dosyalar sorulunca yazılır. Tur 2 sorulmayan C işinde `mevcut-sahne` ve `sahne-referans` yazılır (`policies/sadakat.md`, "Mevcut sahne")

İş günlüğüne: "giriş: yollar <kodlar>".
