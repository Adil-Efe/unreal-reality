# Kapı 5: Eskitme

**Katman:** yüzey. **Soru:** yapı yaşanmış mı, yoksa yeni basılmış gibi mi duruyor?

Kusursuz yüzey bilgisayar görüntüsünün en belirgin işaretidir. Ama rastgele serpilmiş kir de aynı derecede sahte durur. **Eskitme asla eşit dağılmaz, bir nedeni izler.**

## Giriş koşulu

Kapı 4 geçildi. Karttaki `eskitme` seviyesi belli.

## Seviyeler

| Seviye | Ne zaman | Görünüm |
|---|---|---|
| Yeni teslim | Satış görseli, teslim günü | Neredeyse temiz: yalnızca pürüzlülük farkı, çok hafif toz, derzlerde hafif ton |
| Hafif yaşanmış (varsayılan) | Çoğu proje | Bir iki yıl kullanılmış: su izleri başlamış, zemine yakın hafif kir, temas noktalarında parlama |
| Yaşanmış | Mevcut yapı, dijital ikiz, müşteri özellikle isterse | Belirgin su izi, yosun, solma, yama ve onarım izleri |

## Nedenler ve yerleri

Her eskitme katmanı bir fiziksel nedene bağlanır. Neden yoksa katman da yoktur.

| Neden | Nerede | Nasıl görünür |
|---|---|---|
| Akan su | Pencere denizliğinin altı, parapet altı, saçak altı, çörten çevresi | Aşağı doğru uzayan koyu ya da açık düşey izler |
| Sıçrayan su ve toz | Cephenin zemine yakın 30 ile 50 cm'si | Yukarı doğru azalan kir bandı |
| Biriken su | Zeminde çukur yerler, basamak dipleri | Koyulaşma, kenarında iz |
| El ve ayak teması | Kapı kolu çevresi, korkuluk üstü, basamak ortası | Yerel parlama ya da aşınma |
| Güneş | Güney ve batı cephe, ahşap ve boyalı yüzey | Solma, ton açılması |
| Nem ve gölge | Kuzey cephe, zemine yakın taş ve beton, ağaç altı | Yosun, koyulaşma |
| Kenar aşınması | Dış köşeler, basamak burunları, bordür | Açılan ton, hafif kırık |
| Derz ve birleşim | Karo ve tuğla derzleri, malzeme geçişleri | Koyulaşma, hafif birikinti |
| Araç | Otopark girişi, yol | Lastik izi, yağ lekesi |

## Yapılacaklar

1. **Ana malzemedeki katmanları kullan.** Eskitme, Kapı 4'te kurulan ana malzemelerin parametreleriyle yapılır; yeni malzeme yaratılmaz, doku üzerine elle boyanmaz.
2. **Yöne ve konuma bağla.** Katmanlar yüzeyin yönüne (yukarı bakan, aşağı bakan, kuzeye bakan), yüksekliğine (zemine yakınlık) ve kenarlara göre dağılır; böylece neden kuralı kendiliğinden sağlanır.
3. **Büyük ölçekli değişim ekle.** Geniş yüzeylerde metrelerce ölçekte hafif renk ve pürüzlülük farkı: tek renk, tek parlaklıkta büyük alan kalmaz.
4. **Seviyeyi tek parametreyle yönet.** Sahnenin tamamı tek bir "eskitme seviyesi" değerine bağlı olsun; seviye değişince her yer birlikte değişir.
5. **Önce pürüzlülük, sonra renk.** Gerçeklik hissinin çoğu parlaklık farkından gelir. Renk değişimi az tutulur.

## Sınırlar

- Eskitme **tasarımı değiştirmez.** Mimarın seçtiği renk ve malzeme aynı kalır; yalnızca yüzey yaşar.
- Eskitme serbest sınıftadır; her katman varsayım defterine yazılır.
- Yapısal hasar (çatlak, dökülme, kırık) yalnızca "yaşanmış" seviyede ve kullanıcı onayıyla.

## Otomatik kontrol

| Kontrol | Geçme koşulu |
|---|---|
| Kusursuz alan | Yakın ve orta sınıftaki hiçbir yüzeyde 4 m²'den büyük, tek renk ve tek pürüzlülükte alan yok |
| Desen tekrarı | Kir ve leke aynı biçimde tekrar etmiyor (aynı leke yan yana iki kez görünmüyor) |
| Neden uyumu | Su izleri yalnızca üstünde su kaynağı olan yerlerde; yosun yalnızca gölge ve nemli yüzeylerde; sıçrama bandı yalnızca zemine yakın |
| Seviye uyumu | Görünüm karttaki seviyeyle tutarlı ("yeni teslim"de belirgin leke yok) |
| Renk koruması | Eskitme sonrası yüzeyin ortalama rengi, Kapı 4'te onaylanan renkten belirgin sapmıyor |
| Doygunluk | Muayene kareleri `measure_frame.py --aile kapali` ölçümünde KALDI vermiyor |

## Referans kıyası

Muayene ışığında, Kapı 4'teki aynı kameralardan önce/sonra. Yanına:

- `references/craft/materials/` (yaşanmışlık ve kusur örnekleri),
- `references/real/materials-extra/` (gerçek yıpranma),
- `references/real/konya-street/` (yerel yapıların gerçek durumu).

Bir de yandan sıyıran ışıkla kare al: pürüzlülük farkı en iyi böyle görünür.

## Soru

"Yapı istediğiniz kadar yaşanmış görünüyor mu?" (Evet / Fazla olmuş / Az olmuş / Şurası yanlış).

## Kayıt

Varsayım defterine katmanlar; kartta kapı durumu; rapor `raporlar/05-eskitme`.

## Sık hatalar

- Her yere eşit kir: yapı kirli görünür ama gerçek görünmez.
- Kiri yalnızca renkle yapmak; pürüzlülüğe dokunmamak.
- Yeni teslim seviyesinde hiç eskitme yapmamak: en temiz yüzeyde bile parlaklık farkı vardır.
- Su izini su kaynağı olmayan duvara koymak.
