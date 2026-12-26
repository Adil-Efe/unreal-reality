# Hava profilleri

Bir profil dört eksenin birleşimidir: **saat × gökyüzü × özel durum × mevsim.** Kartta her profil ayrı satırdır ve her biri için Kapı 7 ayrı geçilir; güneşi ufkun altında olanlar (P05, P06, P08) Kapı 8'de kapanır.

Buradaki değerler tanımdır: güneşin nerede olacağı, gökyüzünün ne durumda olacağı, hangi ürünün kullanılacağı, hangi sınırla ölçüleceği. **Unreal'deki ayar değerleri** (şiddet, sis yoğunluğu, bulut örtüsü, pozlama) deneme sahnesinde ölçülerek belirlenecek ve bu dosyanın sonundaki tabloya yazılacak; o zamana kadar her projede Kapı 7'deki kıyas ve ölçümle ayarlanır.

## Ortak kurallar

- Güneş konum, tarih ve saatten `tools/sun_position.py` ile hesaplanır (komut Kapı 7'de); "güneş yüksekliği" sütunu hedef aralıktır, saat ona göre seçilir. Aralığın ortası hedeflenir; ana cephe için saat aralık içinde kaydırılabilir.
- **Mevsim tarihleri:** ilkbahar 1 Mayıs, yaz 15 Temmuz, sonbahar 20 Ekim, kış 15 Ocak. Müşteri tarih verdiyse o geçerlidir.
- **Güneş o tarihte aralığa hiç girmiyorsa profil kurulmaz.** Kullanıcıya söyle, en yakın uygun profili öner; tarihi ya da aralığı sessizce değiştirme. Örnek: Konya'da öğle (P14) yalnızca ilkbahar ve yaz tarihinde tutar; güneş 20 Ekim'de en çok 42°, 15 Ocak'ta en çok 31° yükselir. Tek istisna tam tepe karedir: orada 40° yeter (`recipes/kamera.md`, R5).
- Yeni kurulan sahnede ana sistem Ultra Dynamic Sky'dır (GK-01); mevcut sahne kendi gökyüzü sistemini korur (Kapı 7, adım 4). Yardımcı ürün ana sistemin üzerine eklenir.
- Her profilin iki ayarı vardır: **gerçekçi** ve **sunum**. Fark yalnızca ton ve doygunluktadır; güneş, gölge ve fizik aynıdır.
- Ölçüm ailesi `profiles/sinirlar.json` içindeki ailedir.
- Mevsim, güneşin yolunu (tarih), bitkilerin durumunu (Kapı 6) ve gün uzunluğunu belirler. Her profilin mevsimi kendi kart satırında yazar; orada yoksa karttaki `mevsim` alanı geçerlidir.

## Çekirdek set

| Kod | Profil | Güneş yüksekliği | Gökyüzü | Atmosfer | Yardımcı ürün | Ölçüm ailesi | Kıyas (gerçeklik) | Kıyas (kalite hedefi) |
|---|---|---|---|---|---|---|---|---|
| P01 | Berrak ikindi | 25 ile 40° | Açık, birkaç ince bulut | Hafif pus, uzak plan soluk | yok | gunduz | `real/daytime-clear` | `coastal-hotel` |
| P02 | Parçalı bulutlu gündüz | 30 ile 55° | Yüzde 30 ile 60 küme bulut | Temiz | yok | gunduz | `real/partly-cloudy` | yok |
| P03 | Sabah golden hour ve hafif pus | 5 ile 15° | Açık, ufukta sıcak | Belirgin pus, ışık huzmeleri | EasyFog (hafif) | altin-saat | yok (eksik) | `terraced-housing` |
| P04 | Akşam golden hour | 5 ile 15° | Açık ya da az bulutlu | Sıcak, hafif pus | yok | altin-saat | yok (eksik) | `coastal-villa` |
| P05 | Akşam blue hour | −2 ile −6° | Açık; batı ufku hâlâ aydınlık | Temiz, soğuk | yok | blue-hour | `real/blue-hour-building` | `hillside-residence` |
| P06 | Blue hour ve ıslak zemin | −2 ile −6° | Açılan bulutlar | Nemli; zeminde yansıma ve birikinti | yok | blue-hour | `real/blue-hour-building`, `weather/rainy` | `courtyard-house` (ıslak zemin) |
| P07 | Kapalı yumuşak | 20 ile 50° (görünmez) | Tam kapalı, parlak gri | Nötr; sert gölge yok | yok | kapali | `real/overcast` | `courtyard-house` |
| P08 | Gece | −12° altı | Koyu lacivert, tam siyah değil | Temiz; lamba çevresinde hafif hale | yok | gece | yok (eksik) | yok |

## İkinci dalga

| Kod | Profil | Güneş yüksekliği | Gökyüzü | Atmosfer | Yardımcı ürün | Ölçüm ailesi | Kıyas |
|---|---|---|---|---|---|---|---|
| P09 | Gün batımı | 0 ile 5° | Renkli ufuk, yüksek bulut | Sıcak pus | yok | altin-saat | Pinterest `sunset` (aşırı doygun; yalnızca duygu) |
| P10 | Sis | 10 ile 30° (soluk) | Görünmez | Yoğun sis; uzak yapılar silüet | EasyFog | sis | `real/fog-city`, `forest-residence` |
| P11 | Fırtına öncesi | 15 ile 40° | Koyu, ağır bulut; yer yer ışık | Berrak, kontrastlı | yok | kapali | Pinterest `sky` |
| P12 | Kar | 10 ile 25° | Kapalı ya da açık | Soğuk; karla aydınlanan gölgeler | EasySnow | kar | `weather/snowy`, `season/winter` |
| P13 | Kuşluk | 20 ile 35° | Açık | Temiz, serin | yok | gunduz | `real/daytime-clear` |
| P14 | Öğle | 55° üstü | Açık | Temiz | yok | gunduz | `real/daytime-clear` |

**Öğle uyarısı:** stüdyo kütüphanesindeki hiçbir kare öğle ışığında değil. Tepeden gelen ışık cepheyi düzleştirir. Kullanıcı seçerse uyar ve P01'i öner.

## Profile özgü kurallar

- **P03, P04 (golden hour):** ışık yandan ve alçaktan; cephede uzun gölge ve yaprak gölgesi. Güneş alan yüzey patlamaz. Gerçek fotoğraf eksik olduğu için doygunluk sınırı yok: Pinterest panolarının doygunluğu (0,71) hedef **değildir**; stüdyo kareleri (0,35 dolayı) hedeftir.
- **P05, P06 (blue hour):** süre kısadır; güneş −2 ile −6° arasındayken gökyüzü ile yapay ışık dengededir. Gökyüzü siyaha düşmez. Yapay ışık Kapı 8 kurallarıyla.
- **P06 (ıslak zemin):** ıslaklık malzemenin `Islaklik` ayarıyla açılır (Kapı 7, adım 7); yağmur yağmaz, yeni durmuştur. Birikintiler çukur yerlerde; yansımada gökyüzü ve ışıklar görünür. EasyRain yalnızca yağmur yağan kare istenirse eklenir.
- **P07 (kapalı):** en dürüst profil; malzeme ve eskitme en iyi burada okunur. Gökyüzü düz beyaz olmaz, hafif ton farkı taşır.
- **P08 (gece):** gökyüzü tam siyah değildir; şehir ışığı ve ay hafif aydınlatır. Pencere oranı yüzde 15 ile 40; gün batımından sonraki ilk üç saatte akşam oranı geçerlidir (Kapı 8, kural 6).
- **P10 (sis):** derinlik katman katman azalır; lamba çevresinde hale. Path Tracer'da sis desteği kısmidir: deneme karesiyle doğrula.
- **P11 (fırtına öncesi):** ölçüm sınırı yaklaşıktır; düz kapalı hava fotoğraflarından gelir, bu profilin kontrastı daha yüksektir.
- **P12 (kar):** kar yukarı bakan yüzeylerde ve korunaklı köşelerde birikir; düşey yüzeylerde ve saçak altında birikmez. Yol kenarında kirli kar. Bitkiler kış halindedir (Kapı 6). Gerçek kar fotoğrafı eklenene kadar sayısal sınır yoktur, karar gözledir.

## Gün eğrisi (sunum modu ve dijital ikiz)

Profiller tek bir günün duraklarıdır. Önerilen sıra:

`P03 sabah golden hour → P13 kuşluk → P14 öğle → P01 berrak ikindi → P04 akşam golden hour → P09 gün batımı → P05 blue hour → P08 gece`

- Her durak, Kapı 7 ve 8'de saklanan ışık durumudur. O tarihte tutmayan durak (örneğin kışın P14) atlanır ve kullanıcıya söylenir.
- Güneşin yeri her an tarih ve saatten hesaplanır, duraklar arasında ara değerle bulunmaz. Gökyüzü, pozlama ve yapay ışıklar duraklar arasında birlikte ve sıçramadan değişir.
- Pencerelerin yanan payı güneş +3 ile 0° arasındayken akşam oranına çıkar (Kapı 8, kural 6); sokak lambaları 0 ile −3° arasındayken yanar. İkisi de kademelidir; sabaha karşı aynı kural ters yönde işler.

Hava durumu profilleri (P06, P07, P10, P12) gün eğrisinin üzerine ayrı bir seçenek olarak eklenir.

## Unreal ayar değerleri

Deneme sahnesinde ölçülerek doldurulacak. Her satır: profil, ayar (gerçekçi ya da sunum), Ultra Dynamic Sky ayarları, yardımcı ürün ayarları, pozlama, deneme sahnesindeki ölçüm sonucu, tarih, Unreal sürümü.

| Profil | Ayar | Gökyüzü ayarları | Yardımcı ürün | Pozlama | Ölçüm | Tarih | Sürüm |
|---|---|---|---|---|---|---|---|

## Aday profiller

Bir projede onaylanan ve yukarıdaki tanımdan farklılaşan ayarlar buraya aday olarak yazılır; stüdyo onayıyla ana tabloya geçer.

| Tarih | Proje kodu | Hangi profilden türedi | Fark | Durum |
|---|---|---|---|---|
