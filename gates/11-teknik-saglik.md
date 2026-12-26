# Kapı 11: Teknik sağlık

**Katman:** sunum. **Soru:** sahnede kusur var mı?

Performans kapısından ayrıdır: performans "akıcı çalışıyor mu?", bu kapı "hata, çakışma, titreme, tam oturmamış yer var mı?" diye sorar.

Mantık: **bul, sınıfla, düzelt, doğrula, kaydet.**

## Ne zaman çalışır

- **Hafif tarama:** her kapının sonunda, yalnızca durağan tarama ve yalnızca o kapıda eklenenler için. Kusur birikmeden yakalanır.
- **Tam tarama:** bu kapıda, teslim kameraları belli olduktan sonra. Görsel testler burada yapılır.

## 1. Bul

### Durağan tarama (render almadan, sahne verisinden)

Tablo aday listesi verir. Bakılan yerlerden görünmeyen aday elenir, kalanlara gözle bakılır. Bakılan yer hafif taramada kıyas kameraları ile karttaki teslim kameraları (taslak ya da kilitli); tam taramada teslim kameraları, film planları ve gezilebilir çıktıda yürüyüş yoludur. Bilerek konan çıkartma (decal) ve ince kaplama kusur sayılmaz.

| Aranan | Belirtisi |
|---|---|
| Üst üste binen yüzeyler | Aynı düzlemde, birbirine 1 mm'den yakın iki yüzey: titremenin en sık nedeni. Yalnızca sınır kutuları kesişen ya da aynı konumdaki nesneler arasında aranır |
| İç içe geçmiş modeller | Bir nesnenin hacmi diğerinin içinde |
| Havada kalan ya da gömülü nesne | Zemine temas etmesi gereken nesnenin altında boşluk ya da gömülme |
| Kopya nesne | Aynı konumda aynı model |
| Ters yüzey | Kameraya arkasını dönen görünür yüzey |
| Eksik doku koordinatı | Dokusu gerilmiş ya da düz görünen yüzey |
| Atanmamış malzeme | Varsayılan malzemeli yüzey |
| Orantısız ölçek | Eksenleri farklı ölçeklenmiş nesne (özellikle insan, araç, bitki) |
| Açık kenar | Kapalı olması gereken hacimde boşluk: ışık sızıntısının nedeni. Yalnızca sızıntı görülen hacimde aranır |
| Ağır varlık | Görünürlüğüne göre gereksiz yüksek çözünürlüklü doku ya da ağ |

### Görsel tarama (sahneye bakarak)

- **Çakışan yüzey denemesi.** Her işte, render yolu Path Tracer olsa bile: durağan taramada şüpheli kalan yerlerde, gerçek zamanlı görünümde, sabit kameradan 8 kare al. Kareler arasında değişen ya da çizgi çizgi bölünen yüzey çakışıyordur.
- **Titreme testi** (yalnızca film ya da gezilebilir çıktıda). Kamera sabit, sahnede hareket eden her şey durdurulmuş (rüzgâr, insan, su, bulut). Art arda en az 8 kare al, ikişerli karşılaştır. Fark 40 piksellik karolarda ölçülür, çünkü bütün karenin ortalaması titreyen ince öğeyi gizler. Gürültü tabanının üstünde değişen her karo bir kusurdur: yüzey titremesi, gölge kıpırdaması, yansıma ve aydınlatma gürültüsü, bitki pırıltısı. Fark haritasını `kiyas/` altına yaz.
- **Hareket testi** (yalnızca film ya da gezilebilir çıktıda). Kamera yürüyüş hızında, filmde planın kendi hızında ilerlerken kare al. Aniden beliren ya da değişen nesne (ayrıntı seviyesi sıçraması), geç yüklenen doku, beliren ve kaybolan gölge aranır.
- **Işık sızıntısı testi.** Kapalı hacimlerin köşe ve birleşimlerinde, dışarısı aydınlık içerisi karanlıkken ışık çizgisi aranır.
- **Kenar testi.** İnce çizgilerde (korkuluk, tel, doğrama, uzak çit) kırılma ve kaynaşma.
- **Sabit tur.** Tüm teslim kameraları, film planları ve gezilebilir çıktıda aralarındaki yürüyüş yolu boyunca yukarıdaki testler. Tur her projede aynı mantıkla çıkarılır; böylece projeler karşılaştırılabilir.

Titreme ve hareket testleri deneme boyunda, final render'da kullanılacak yolla ve ayarlarla yapılır (Lumen için Lumen, Path Tracer için Path Tracer); yalnızca gren kapalıdır. Film yolu kartta henüz belli değilse iki yolla da yapılır.

### Bağımsız göz

Sahneyi bu skill kurduysa son bakışı kuran değil, kurulum notlarını görmeyen ayrı bir Claude (alt ajan) yapar. İş başına bir kez yürür: B yolu da seçildiyse oradaki denetimde (`flow/analiz.md`), değilse burada.

- **Verilen:** sahne, referans dosyaları, kapıların kontrol tabloları ve bakılacak yerlerin listesi. Listede yalnızca nesne ve kamera adı yazar; içine taramada şüpheli çıkanlar, `kismen` ve SINIRDA kayıtları, tam otomatikte not düşülenler, varsayım defterindeki seçimler ve teslim kameraları girer.
- **Verilmeyen:** iş günlüğü, kapı raporları, varsayım defteri; bir yerin neden listede olduğu ve hangi kararın verildiği.
- **Ne yapar:** listeye ve kurulumda kullanılmamış üç yeni açıya bakar, sahnede hiçbir şeyi değiştirmez. Bulduğu, aşağıda ötekiler gibi sınıflanır.

Alt ajan açılamıyorsa aynı işi kendin yap ve rapora "denetim bağımsız değildi" yaz.

## 2. Sınıfla

| Önem | Tanım | Ne olur |
|---|---|---|
| Kritik | Teslim kameralarında ya da film planlarında görünüyor | Düzeltilmeden kapı geçilmez |
| Orta | Serbest gezinirken görünüyor | Sunum modu ve dijital ikizde zorunlu; yalnızca render isteniyorsa isteğe bağlı |
| Düşük | Bakılan yerlerin hiçbirinden görünmüyor | Elenir: düzeltilmez ve sorulmaz, raporda yalnızca sayısı yazılır |

## 3. Düzelt

- **Belirti değil neden düzeltilir.** Titreyen yüzeyi gizlemek, bulanıklaştırmak ya da örnek sayısını artırarak bastırmak yerine çakışan iki yüzey ayrılır. Önce `catalog/hata-katalogu.md` içinde aynı belirtiyi ara.
- **Güvenli düzeltmeler otomatik:** kopyayı gizleme, zemine oturtma, çakışan yüzeyleri ayırma (1 cm altı), eksik malzeme atama, ağır dokunun yerine görünürlüğüne göre küçültülmüş türevini atama.
- **Kilitli öğeye dokunan düzeltme:** 1 cm altı kaydırma otomatik ve `teknik-duzeltme` olarak yazılır; 1 cm ve üstü sorulur (`policies/sadakat.md`, "Teknik düzeltme sınırı").
- **Hiçbir şey silinmez;** kopya ve hatalı nesne `UR_Arsiv` katmanında gizlenir (`policies/sadakat.md`, "Gizleme"), raporda listelenir.
- Düzeltmeler küçük gruplar halinde yapılır; her gruptan önce kayıt.

## 4. Doğrula

1. Aynı testi yeniden çalıştır: kusur gitti mi?
2. **Geri dönüş kontrolü:** aynı kameralardan önce/sonra kıyası. Düzeltme başka bir yeri bozduysa (kayan gölge, açılan boşluk, değişen görünüm) geçmez.
3. Düzeltme bir önceki kapının katmanını etkilediyse o kapıyı yeniden aç (`policies/olcum-ve-onay.md` bölüm 7).

## 5. Kaydet

Çözülen her kusur türü `catalog/hata-katalogu.md` dosyasına: belirti, neden, çözüm, Unreal sürümü, render yolu. Aynı belirti bir sonraki projede aranmaz, katalogdan okunur.

## Geçme koşulu

- Kritik kusur: sıfır.
- Orta kusur: sunum modu ve dijital ikizde sıfır; render'da listelenmiş ve kullanıcıya sorulmuş.
- Titreme testi (yapıldıysa): hiçbir karo gürültü tabanının üstünde değil; üstünde olanlar fark haritasında işaretlenir. Taban, en kötü karonun ortalama farkıdır; render yoluna göre sayısı `recipes/render.md`, "Titreme tabanı" tablosundadır. Tabloda sayı yoksa fark haritası gözle değerlendirilir.

## Soru

Önce bulunan ve düzeltilen kusurların özeti ile kalanların numaralı listesi. Kalan varsa birinci soru, yoksa ikincisi sorulur.

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Kalan kusurlardan düzeltilmesini istediğiniz var mı? | Teknik | Hayır, böyle devam · Hepsini düzelt · Listeden seçeceğim | Hayır |
| Teknik kontrol tamam, devam edelim mi? | Teknik | Evet, devam · Değiştireceklerim var | Hayır |

## Kayıt

Teknik düzeltmeler varsayım defterine; yeni kusur türleri kataloğa; rapor `raporlar/11-teknik-saglik-<tarih>.md` (bulunan, düzeltilen, kalan ve elenen sayıları, fark haritaları, bağımsız gözün buldukları).
