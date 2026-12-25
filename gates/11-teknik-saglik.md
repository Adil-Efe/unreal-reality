# Kapı 11: Teknik sağlık

**Katman:** sunum. **Soru:** sahnede kusur var mı?

Performans kapısından ayrıdır: performans "akıcı çalışıyor mu?", bu kapı "hata, çakışma, titreme, tam oturmamış yer var mı?" diye sorar.

Mantık: **bul, sınıfla, düzelt, doğrula, kaydet.**

## Ne zaman çalışır

- **Hafif tarama:** her kapının sonunda, yalnızca durağan tarama ve yalnızca o kapıda eklenenler için. Kusur birikmeden yakalanır.
- **Tam tarama:** bu kapıda, teslim kameraları belli olduktan sonra. Görsel testler burada yapılır.

## 1. Bul

### Durağan tarama (render almadan, sahne verisinden)

| Aranan | Belirtisi |
|---|---|
| Üst üste binen yüzeyler | Aynı düzlemde, birbirine 1 mm'den yakın iki yüzey: titremenin en sık nedeni |
| İç içe geçmiş modeller | Bir nesnenin hacmi diğerinin içinde |
| Havada kalan ya da gömülü nesne | Zemine temas etmesi gereken nesnenin altında boşluk ya da gömülme |
| Kopya nesne | Aynı konumda aynı model |
| Ters yüzey | Kameraya arkasını dönen görünür yüzey |
| Eksik doku koordinatı ya da ışık haritası | Dokusu gerilmiş ya da düz görünen yüzey |
| Atanmamış malzeme | Varsayılan malzemeli yüzey |
| Orantısız ölçek | Eksenleri farklı ölçeklenmiş nesne (özellikle insan, araç, bitki) |
| Açık kenar | Kapalı olması gereken hacimde boşluk: ışık sızıntısının nedeni |
| Ağır varlık | Görünürlüğüne göre gereksiz yüksek çözünürlüklü doku ya da ağ |

### Görsel tarama (sahneye bakarak)

- **Titreme testi.** Kamera sabit, sahnede hareket eden her şey durdurulmuş (rüzgâr, insan, su, bulut). Art arda en az 8 kare al. Kareler arasında değişen her piksel bir kusurdur: yüzey titremesi, gölge kıpırdaması, yansıma ve aydınlatma gürültüsü, bitki pırıltısı. Kareleri ikişerli karşılaştır; fark haritasını `kiyas/` altına yaz.
- **Hareket testi.** Kamera yürüyüş hızında ilerlerken kare al. Aniden beliren ya da değişen nesne (ayrıntı seviyesi sıçraması), geç yüklenen doku, beliren ve kaybolan gölge aranır.
- **Işık sızıntısı testi.** Kapalı hacimlerin köşe ve birleşimlerinde, dışarısı aydınlık içerisi karanlıkken ışık çizgisi aranır.
- **Kenar testi.** İnce çizgilerde (korkuluk, tel, doğrama, uzak çit) kırılma ve kaynaşma.
- **Sabit tur.** Tüm teslim kameraları ve aralarındaki yürüyüş yolu boyunca yukarıdaki testler. Tur her projede aynı mantıkla çıkarılır; böylece projeler karşılaştırılabilir.

Titreme ve hareket testleri, final render'da kullanılacak yolla ve ayarlarla yapılır (Lumen için Lumen, Path Tracer için Path Tracer).

## 2. Sınıfla

| Önem | Tanım | Ne olur |
|---|---|---|
| Kritik | Teslim kameralarında ya da film planlarında görünüyor | Düzeltilmeden kapı geçilmez |
| Orta | Serbest gezinirken görünüyor | Sunum modu ve dijital ikizde zorunlu; yalnızca render isteniyorsa isteğe bağlı |
| Düşük | Hiçbir kameradan görünmüyor | Raporda listelenir; düzeltilmesi sorulur |

## 3. Düzelt

- **Belirti değil neden düzeltilir.** Titreyen yüzeyi gizlemek, bulanıklaştırmak ya da örnek sayısını artırarak bastırmak yerine çakışan iki yüzey ayrılır. Önce `catalog/hata-katalogu.md` içinde aynı belirtiyi ara.
- **Güvenli düzeltmeler otomatik:** kopyayı gizleme, zemine oturtma, çakışan yüzeyleri ayırma (1 cm altı), eksik malzeme atama, ağır dokuyu görünürlüğüne göre küçültme.
- **Kilitli öğeye dokunan düzeltme:** 1 cm altı kaydırma otomatik ve `teknik-duzeltme` olarak yazılır; 1 cm ve üstü sorulur (`policies/sadakat.md`).
- **Hiçbir şey silinmez;** kopya ve hatalı nesne gizlenir, raporda listelenir.
- Düzeltmeler küçük gruplar halinde yapılır; her gruptan önce kayıt.

## 4. Doğrula

1. Aynı testi yeniden çalıştır: kusur gitti mi?
2. **Geri dönüş kontrolü:** aynı kameralardan önce/sonra kıyası. Düzeltme başka bir yeri bozduysa (kayan gölge, açılan boşluk, değişen görünüm) geçmez.
3. Düzeltme bir önceki kapının katmanını etkilediyse o kapıyı yeniden aç.

## 5. Kaydet

Çözülen her kusur türü `catalog/hata-katalogu.md` dosyasına: belirti, neden, çözüm, Unreal sürümü, render yolu. Aynı belirti bir sonraki projede aranmaz, katalogdan okunur.

## Geçme koşulu

- Kritik kusur: sıfır.
- Orta kusur: sunum modu ve dijital ikizde sıfır; render'da listelenmiş ve kullanıcıya sorulmuş.
- Titreme testi: teslim kameralarında kareler arası fark, sahnenin gürültü tabanının üstünde değil (taban, test sahnesinde her render yolu için ölçülüp `recipes/render.md` dosyasına yazılır; yazılana kadar fark haritası gözle değerlendirilir).

## Soru

Bulunan ve düzeltilen kusurların özeti, kalanların listesi. "Kalan kusurlardan düzeltilmesini istediğin var mı?" Düşük önemliler için.

## Kayıt

Teknik düzeltmeler varsayım defterine; yeni kusur türleri kataloğa; rapor `raporlar/11-teknik-saglik` (bulunan, düzeltilen, kalan sayıları ve fark haritaları).
