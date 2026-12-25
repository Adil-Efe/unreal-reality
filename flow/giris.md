# Giriş kapısı

Her yeni işin ilk sorusu: **ne yapmak istiyorsun?** Cevap, hangi yolların hangi sırayla yürüneceğini belirler. Proje kartı zaten varsa bu kapı atlanır ve kalınan yerden devam edilir; kullanıcı yeni bir iş isterse (örneğin bitmiş projeden yeni render) kapı yeniden sorulur ve karta yeni bir iş satırı eklenir.

## Dört yol

| Kod | Yol | Ne zaman | Ne yapar | Dosya |
|---|---|---|---|---|
| A | Unreal'e geçir | Max, AutoCAD ya da tarif var; Unreal sahnesi yok | Sahneyi kurar: Kapı 1 ile 12 | `flow/soru-akisi.md`, `gates/` |
| B | Projeyi analiz et | Unreal sahnesi var | Sahneye dokunmadan denetler; eksikleri ve yapılacakları çıkarır | `flow/analiz.md` |
| C | En iyi render'ı al | Unreal sahnesi var; amaç kare ya da film | Kameranın gördüğünü denetler, render alır, sonunda manipülasyon sorulur | `flow/render-yolu.md` |
| D | Yalnızca manipülasyon | Elde hazır kare var | Unreal açılmaz; son işlem tek başına çalışır | `flow/yalniz-manipulasyon.md` |

## Soru

AskUserQuestion bir soruda en fazla dört şık kabul eder. Bu yüzden A, B, C ve "Hepsi" birinci soruda, D ikinci soruda durur. İkisi **aynı çağrıda** sorulur.

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Ne yapmak istiyorsun? | İş | Hepsi: uçtan uca · Unreal'e geçir · Projeyi analiz et · En iyi render'ı al | **Evet** |
| Render sonrası manipülasyon? | Manipülasyon | Gerekirse evet; deneme karesinden sonra sor (Önerilen) · Yalnızca renk ve ton · Hayır: Unreal karesi teslim edilir · Elimde hazır kare var: yalnızca manipülasyon | Hayır |

Şık açıklamaları:

- **Hepsi: uçtan uca:** sahne yoksa kurulur, sonra bağımsız denetimden geçer, render alınır, gerekiyorsa manipülasyon uygulanır.
- **Unreal'e geçir:** referanstan sahneyi kurar; render almaz.
- **Projeyi analiz et:** mevcut sahneye dokunmadan eksik ve yapılacaklar listesi çıkarır.
- **En iyi render'ı al:** mevcut sahneden en iyi kareyi almak için gerekenleri yapar.

Kullanıcı ilk mesajında niyetini açıkça söylediyse ("şu projeden render al") soruyu sorma; karta yaz ve yola gir.

## Cevabın yorumu

**"Elimde hazır kare var"** seçildiyse birinci sorunun cevabı dikkate alınmaz: yalnızca D yolu yürür.

**"Hepsi"** seçildiyse yanında başka ne seçilmiş olursa olsun A, B ve C birlikte seçilmiş sayılır.

Birden fazla yol seçildiğinde **sıra her zaman A, B, C'dir** ve her yol bir öncekinin çıktısını kullanır:

| Seçim | Ne olur |
|---|---|
| A | Kapı 1 ile 12. Render alınmaz; yalnızca kapıların kıyas kareleri. Sonunda çıktı türüne göre sahne hazır |
| B | Denetim raporu ve yapılacaklar listesi; uygulama ayrıca sorulur |
| C | Dar denetim, derinlik seçimi, Kapı 13 ile 15 |
| A + B | Sahne kurulur, sonra kuran gözden bağımsız bir denetimden geçer. Denetim, kapılarda "kısmen" ile geçilen ve tam otomatikte not düşülen her şeyi yeniden tartar |
| A + C | Tam hat: Kapı 1 ile 15 |
| B + C | Tam denetim, seçilen düzeltmeler, sonra render. C'nin dar denetimi atlanır (B onu kapsar) |
| A + B + C (Hepsi) | Kapı 1 ile 12, bağımsız denetim ve düzeltmeler, Kapı 13 ile 15 |

Manipülasyon cevabı karta `manipulasyon` alanına yazılır: `evet`, `yalnizca-renk-ton` ya da `hayir`. Bu soru Tur 6'daki manipülasyon izni sorusunun yerini tutar; orada yeniden sorulmaz. "Gerekirse evet" seçildiğinde yöntem şimdi sorulmaz; `flow/render-yolu.md` içindeki manipülasyon sorusu deneme karesinden sonra sorulur. Yalnızca A ya da yalnızca B seçildiyse (render yok) bu soru sorulmaz.

## Durum kontrolü

Yola girmeden önce seçimin sahnenin durumuyla uyuştuğunu doğrula:

| Durum | Ne yaparsın |
|---|---|
| A seçildi ama Unreal projesinde zaten dolu bir sahne var | Sor: mevcut sahnenin üzerine mi devam edilsin (B'ye çevir), yeni seviyede mi kurulsun? Mevcut sahnenin üzerine yazma |
| B ya da C seçildi ama Unreal sahnesi yok ya da boş | Söyle: önce sahnenin kurulması gerekir; A'yı eklemeyi öner |
| B ya da C seçildi ve Unreal bağlantısı yok | Kullanıcıdan projeyi açmasını iste; sahne hakkında tahmin yürütme |
| D seçildi ama kare yanında Unreal çıktıları (EXR, maske) da var | Söyle: bunlar varsa sadakat kontrolü tam yapılabilir; yollarını iste |

## Yola göre sorulacaklar

Giriş sorusundan sonra `flow/soru-akisi.md` içindeki turlardan yalnızca seçilen yolun ihtiyaç duyduğu sorular sorulur:

| Tur | A | B | C | D |
|---|---|---|---|---|
| 0 Kimlik (ad, müşteri, konum) | Evet | Evet | Evet | Yalnızca ad |
| 1 Çıktı, ayar, format, çalışma biçimi | Evet | Evet | Evet | Yalnızca ayar |
| 2 Şehir ve dosya envanteri | Evet | Evet (referans dosyası var mı diye) | Yalnızca şehir | Hayır |
| 3 Referans | Evet | Evet | Evet | Evet |
| 4 Hava | Evet | Hayır (sahnedeki okunur) | Evet | Hayır |
| 5 İçerik (eskitme, peyzaj, yapay ışık, yaşam izleri) | Evet | Hayır (sahnedeki okunur) | Yalnızca derinlik "dengeli" ya da "tam" ise | Hayır |
| 6 Teslim (çözünürlük, süre, bütçe) | Evet | Hayır | Evet | Yalnızca bütçe |

B yolunda sahneden okunabilen hiçbir şey sorulmaz; okunan değerler karta `sahneden-okundu` notuyla yazılır.

## Kayıt

Kartın `Niyet` bölümüne:

- `yollar:` seçilen kodlar sırayla (örnek: `A, B, C`)
- `manipulasyon:` `evet` | `yalnizca-renk-ton` | `hayir` (kartın Teslim bölümünde)
- `referans_durumu:` `dosya-var` | `sahne-referans` (bkz. `policies/sadakat.md`, "Mevcut sahne")

İş günlüğüne: "giriş: yollar <kodlar>".
