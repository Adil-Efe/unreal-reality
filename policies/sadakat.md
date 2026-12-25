# Referansa sadakat politikası

**Referansta olan kilitlidir, referansta olmayan varsayımdır, onaylanan her şey kilitlenir.**

Bu politika her kapıda geçerlidir. Bir öğeye dokunmadan önce hangi sınıfta olduğuna karar ver.

## Üç sınıf

| Sınıf | Ne girer | Ne yaparsın |
|---|---|---|
| **Kilitli** | Referans dosyada açıkça tanımlı olan: geometri, ölçü, konum, kat sayısı, cephe boşlukları, vaziyet yerleşimi, kuzey yönü, adı konmuş malzeme ve renk; ayrıca kullanıcının onayladığı her şey | Değiştirmezsin. Değişiklik gerekiyorsa durur ve sorarsın. |
| **Yorumlanan** | Referansta var ama belirsiz: "doğal taş" yazıyor ama ürün yok, peyzaj alanı çizili ama tür yok, aydınlatma var ama armatür yok | Depodan seçer, varsayım defterine `yorum` olarak yazar, gösterirsin. |
| **Serbest** | Referansta hiç yok: atmosfer, kamera, araç, insan, mobilya yerleşimi, parsel dışı çevre, yıpranma | Profil ve reçetelere göre yapar, varsayım defterine `serbest` olarak yazar, raporda belirtirsin. |

Emin değilsen öğeyi bir üst sınıfta say: serbest mi yorumlanan mı kararsızsan yorumlanan, yorumlanan mı kilitli mi kararsızsan kilitli.

## Dosyalar çelişirse

Sessizce karar verme. İki değeri yan yana göster ve sor. Soruda önerilen şık şu öncelik sırasına göre belirlenir:

1. Ölçü için AutoCAD
2. Form ve kütle için 3ds Max
3. Yerleşim için vaziyet planı
4. Malzeme ve renk için müşterinin gönderdiği görseller
5. Sözlü ya da yazılı tarif

Çelişkiyi ve verilen kararı varsayım defterine yaz. Aynı türden çelişki birden fazlaysa (örneğin tüm pencere genişlikleri) hepsini tek soruda topla.

## Varsayım defteri

`<proje>/unreal-reality/varsayim-defteri.md`. Her yorum, serbest seçim, otomatik karar ve düzeltme tek satırdır: ne, neden, hangi kaynaktan, durumu.

- Yorumlanan seçimleri **stüdyo** onaylar; müşteriye toplu olarak raporla sunulur. Her seçim için müşteriye dönülmez.
- Onaylanan satırın durumu `onaylandi` olur ve o öğe kilitli sınıfa geçer.
- Reddedilen satır silinmez; `reddedildi` olarak kalır ki aynı öneri yeniden yapılmasın.

## İyileştirme yerinde yapılmaz

Estetik gerekçeyle bir yeri değiştirmek kilitli öğeye dokunmak demektir. Yol:

1. Hedef görsel üret (zor görev protokolü: Google Flow, isteğe bağlı GPT Image).
2. Onay al.
3. Yeni hali **ayrı katmanda ya da alt seviyede** kur. Eskisini silme, gizle.
4. Aynı kameralardan önce/sonra kıyası yap.
5. Onaylanan yeni hal kilitli sınıfa geçer; eski hal kontrol noktasında kalır.

Referansı olmayan projelerde onaylanan hedef görsel ve yazılı tarif referans sayılır; aynı kurallar işler.

**Kapsam kilidi:** bir bölgeyi değiştirirken yalnızca o bölgeye dokun. Başlamadan önce neye dokunacağını listele; bitince aynı kameralardan çevresini de kıyasla. Listede olmayan bir şey değiştiyse geri al.

## İyileştirme önerisi

Bir şeyin daha iyi olabileceğini görürsen **öner, uygulama.** Raporun "öneriler" başlığına yaz. Kullanıcı isterse yukarıdaki yoldan geçer.

## Mevcut sahne

Mevcut bir Unreal sahnesinde çalışırken (B ve C yolları) referans dosyası (Max, çizim, plan) olmayabilir. O zaman **sahnenin denetim öncesi hali referans olur** ve karta `referans_durumu: sahne-referans` yazılır.

| Öğe | Sınıf |
|---|---|
| Yapının geometrisi, konumu, ölçüleri | Kilitli |
| Her yüzeydeki malzemenin türü ve rengi | Kilitli. Aynı malzemenin kaliteli dokusuyla değiştirmek serbesttir; başka malzemeye ya da başka renge geçmek sorulur |
| Sahnedeki kameralar | Kilitli; ince ayar (düşey çizgi düzeltmesi, pozlama) sorulur |
| Peyzajın yerleşimi | Kilitli; tür ve yoğunluk yorumlanan |
| Işık, atmosfer, eskitme, yaşam izleri, parsel dışı çevre | Serbest; ama mevcut hali silinmez, gizlenir |

Kurallar:

- Denetimden önce kontrol noktası alınır: `KN-00-denetim-oncesi-<tarih>`. "Sahnenin o günkü hali" budur.
- Sahnedeki mevcut nesneler `REF_` sayılır; taşınmaları gerekmez, ama skill'in eklediği her şey yine `UR_` katmanlarına gider.
- Her değişiklik yapılacaklar listesinde onaylanmış bir satıra dayanır. Listede olmayan iş yapılmaz.
- Sahnede açıkça hatalı olan şey (ölçek hatası, ters yüzey) "kilitli" diye korunmaz: bulgu olarak raporlanır, düzeltme sorulur.
- Referans dosyası sonradan gelirse `referans_durumu: dosya-var` olur ve Kapı 1'in sadakat kontrolleri çalıştırılır.

## Gerçekçilik ile sadakat çatışırsa

**Tasarım niyeti korunur, fizik düzeltilir.** Referans fiziksel olarak mümkün olmayan bir şey içeriyorsa (saf beyaz cephe, ayna gibi cam, gölgesiz bitki) niyeti koru, değeri gerçek aralığa çek. Beyaz cephe beyaz kalır ama değeri gerçek boyanın aralığına iner.

Bu düzeltmeler varsayım sayılmaz, onay beklemez; varsayım defterine `fizik-duzeltmesi` olarak yazılır ve raporda ayrı başlıkta bildirilir.

## Teknik düzeltme sınırı

Kusur gidermek için (çakışan yüzey, havada kalan nesne) kilitli bir öğeyi kaydırman gerekirse:

- **1 cm'nin altı:** otomatik yap, `teknik-duzeltme` olarak yaz.
- **1 cm ve üstü:** tasarımı değiştirir sayılır; sor.

## Doğrulama

Göz kararı yerine üç somut kontrol (Kapı 1'de ve kilitli bir öğeye dokunan her işten sonra):

1. **Üstten bindirme:** sahnenin tam tepeden görüntüsünü vaziyet planının üzerine bindir. Kayma varsa geçmez.
2. **Sayım:** kat, pencere, kapı ve blok sayılarını referansla karşılaştır.
3. **Kamera eşleme:** müşterinin elinde eski bir render varsa aynı açıdan kare al, yan yana koy.

## Render sonrası

Sadakat son görüntüde de geçerlidir. Manipülasyon uygulanan her kare Unreal çıktısının üzerine bindirilerek kontrol edilir; ayrıntı `policies/son-islem.md`.
