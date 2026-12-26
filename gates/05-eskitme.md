# Kapı 5: Eskitme

**Katman:** yüzey. **Soru:** yapı yaşanmış mı, yoksa yeni basılmış gibi mi duruyor?

Kusursuz yüzey bilgisayar görüntüsünün en belirgin işaretidir. Ama rastgele serpilmiş kir de aynı derecede sahte durur. **Eskitme asla eşit dağılmaz, bir nedeni izler.**

## Giriş koşulu

Kapı 4 geçildi. Karttaki `eskitme` seviyesi belli; alan boş ya da `bekliyor` ise şimdi sor (`flow/soru-akisi.md`, "Tur 5").

## Seviyeler

| Seviye | Ne zaman | Görünüm |
|---|---|---|
| Yeni teslim | Satış görseli, teslim günü | Neredeyse temiz: yalnızca pürüzlülük farkı, çok hafif toz, derzlerde hafif ton |
| Hafif yaşanmış (varsayılan) | Çoğu proje | Bir iki yıl kullanılmış: su izleri başlamış, zemine yakın hafif kir, temas noktalarında parlama |
| Yaşanmış | Mevcut yapı ya da onun dijital ikizi, müşteri özellikle isterse | Belirgin su izi, yosun, solma, yama ve onarım izleri |

## Nedenler ve yerleri

Her eskitme katmanı bir fiziksel nedene bağlanır. Neden yoksa katman da yoktur.

| Neden | Nerede | Nasıl görünür | Yöntem |
|---|---|---|---|
| Akan su | Pencere denizliğinin altı, parapet altı, saçak altı, çörten çevresi | Aşağı doğru uzayan koyu ya da açık düşey izler | Çıkartma |
| Sıçrayan su ve toz | Cephenin zemine yakın 30 ile 50 cm'si | Yukarı doğru azalan kir bandı | Malzeme |
| Biriken su | Zeminde çukur yerler, basamak dipleri | Koyulaşma, kenarında iz | Çıkartma |
| El ve ayak teması | Kapı kolu çevresi, korkuluk üstü, basamak ortası | Yerel parlama ya da aşınma | Çıkartma |
| Güneş | Güney ve batı cephe, ahşap ve boyalı yüzey | Solma, ton açılması | Malzeme |
| Nem ve gölge | Kuzey cephe, zemine yakın taş ve beton, ağaç altı | Yosun, koyulaşma | Malzeme; ağaç altı çıkartma, Kapı 9'da |
| Kenar aşınması | Dış köşeler, basamak burunları, bordür | Açılan ton, hafif kırık | Malzeme |
| Derz ve birleşim | Karo ve tuğla derzleri, malzeme geçişleri | Koyulaşma, hafif birikinti | Malzeme |
| Araç | Otopark girişi, yol | Lastik izi, yağ lekesi | Çıkartma, Kapı 9'da |

## Yapılacaklar

1. **Yüzeye yayılan izleri malzemeyle ver** (toz, sıçrama, solma, yosun, derz, kenar aşınması). Kapı 4'te kurulan ana malzemelerin ayarları kullanılır; yeni malzeme yaratılmaz, doku üzerine elle boyanmaz. İzler yüzeyin yönüne (yukarı bakan, aşağı bakan, kuzeye bakan), yüksekliğine (zemine yakınlık) ve kenarlara göre dağılır; bu grupta neden kuralı böylece kendiliğinden sağlanır.
2. **Noktaya bağlı izleri çıkartmayla (decal) ver** (su, el, ayak). Önce sahnedeki kaynakları listele: denizlik, parapet, saçak, çörten, zemindeki çukur yerler, basamak, kapı kolu, korkuluk. Sonra izi listedeki yerlere `UR_Eskitme` katmanında tek tek koy; listede kaynağı olmayan yere iz konmaz.
3. **Araca ve bitkiye bağlı izleri bu kapıda yapma.** Lastik, yağ ve ağaç altı izleri, araçlar ve bitkiler yerleştikten sonra Kapı 9'un sonunda aynı kuralla eklenir.
4. **Büyük ölçekli değişim ekle.** Geniş yüzeylerde metrelerce ölçekte hafif renk ve pürüzlülük farkı: tek renk, tek parlaklıkta büyük alan kalmaz.
5. **Seviyeyi tek ayarla yönet.** Ana malzemeye bağlı yüzeylerin tamamı `EskitmeSeviyesi` değerine bağlıdır; seviye değişince hepsi birlikte değişir. Çıkartmaların yoğunluğunu aynı seviyeye göre sen ayarla.
6. **Önce pürüzlülük, sonra renk.** Gerçeklik hissinin çoğu parlaklık farkından gelir. Renk değişimi az tutulur.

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
| Doygunluk ve patlama | Yalnızca orta çekim ölçülür (Kapı 4'teki komutla): doygunluk dış üst sınırın, patlayan alan kendi sınırının üstünde değil. Kontrast ve alt sınırlar yargılanmaz, yakın çekim gözle kıyaslanır |

## Referans kıyası

Kapı 4'teki kareler, aynı kameralardan ve aynı ışıkta (`gates/04-malzeme.md`, "Muayene ışığı"), önce/sonra. Yandan ışıklı karede bu kez pürüzlülük farkına bak: en iyi böyle görünür. Gerçek fotoğraf:

- `references/real/materials-extra/` (gerçek yıpranma),
- `references/real/konya-street/` (yerel yapıların gerçek durumu).

`references/craft/materials/` (yaşanmışlık ve kusur örnekleri) sohbette ayrıca gösterilir.

## Soru

"Yapı istediğiniz kadar yaşanmış görünüyor mu?" (Evet · Fazla olmuş · Az olmuş · Şurası yanlış).

## Kayıt

Varsayım defterine katmanlar (`serbest`); kartta kapı durumu; rapor `raporlar/05-eskitme-<tarih>.md`.

## Sık hatalar

- Her yere eşit kir: yapı kirli görünür ama gerçek görünmez.
- Kiri yalnızca renkle yapmak; pürüzlülüğe dokunmamak.
- Yeni teslim seviyesinde hiç eskitme yapmamak: en temiz yüzeyde bile parlaklık farkı vardır.
- Su izini su kaynağı olmayan duvara koymak.
