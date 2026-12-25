# unreal-reality: sistem planı

Durum: onaylandı (25 Aralık 2026).

Bu belge, beyin fırtınasında alınan kararların tamamını toplar. Skill dosyaları bu plana göre yazılır.

## 1. Amaç ve kapsam

Müşteriden gelen mimari proje (3ds Max, AutoCAD, vaziyet planı; bazen hiçbiri) Unreal Engine'e aktarılır ve üç çıktıdan biri ya da birkaçı üretilir: render, sunum modu, dijital ikiz.

Tek ölçüt: sahnenin gerçek hayata en yakın görünmesi. Skill'in işi bu kaliteyi şansa ve uzun uğraşa değil, sisteme bağlamak ve her projede aynı asgari seviyeyi sağlamaktır.

Kapsam dışı (şimdilik): iç mekân profilleri. Dış mekân oturduktan sonra eklenir. `fine-uretim` skill'inden tamamen bağımsızdır.

## 2. Temel ilkeler

1. **Sor, varsayma.** Skill ihtiyaç duyduğu her bilgiyi şıklı sorularla alır. Bir kez sorar, proje kartına yazar, bir daha sormaz.
2. **İki katman.** Fizik katmanı pazarlıksızdır (gerçek ölçek, fiziksel ışık birimleri, fiziksel kamera, gerçek malzeme değerleri). Hava katmanı seçilebilir (profiller).
3. **Referansta olan kilitlidir, olmayan varsayımdır, onaylanan her şey kilitlenir.**
4. **Alttaki katman bitmeden üstteki yargılanmaz.** Işık kötü malzemeyi gizler ama düzeltmez.
5. **Göz kararından önce ölçüm.** Sayıyla ölçülebilen her şey otomatik kontrol edilir; insan onayı yalnızca gerçekten göz gereken yere harcanır.
6. **Her kapıda önce/sonra kıyası ve rapor.**
7. **Hiçbir şey silinmez.** Değişiklik ayrı katmanda yapılır, eskisi saklanır.
8. **Skill kendi kurallarını değiştirmez;** önerir ve onay alır.

## 3. Çalışma biçimleri

Proje başında sorulur.

| Biçim | Davranış |
|---|---|
| Adım adım | Her adımda onay |
| Kapı onaylı (varsayılan) | Her kapının sonunda onay |
| Tam otomatik | Onay beklenmez; hakem sayısal sınırlar ve referans kıyasıdır |

**Tam otomatik kuralları**

- Kapılar kalkmaz. "Kısmen" yoktur: kapı ya geçilir ya da iş yeniden denenir.
- Seçim sırası: zorunlu ürün, tercihli ürün, onaylanmış projelerde en çok kullanılan. Her seçim varsayım defterine "otomatik karar" olarak yazılır.
- Her kapıdan sonra önce/sonra görselleri ve rapor proje klasörüne yazılır.
- Birkaç denemede geçilemeyen kapı "insan gözü gerekli" diye işaretlenir; skill bağımsız diğer işlere geçer.
- Dönüşte tüm otomatik kararlar tek listede, ayrı ayrı geri alınabilir halde sunulur.

**Tam otomatikte bile bekleyen şeyler** (geri alınabilen serbest, geri alınamayan bekler):

1. Silme yapılmaz; eski hal gizlenir.
2. Kilitli öğe yerinde değiştirilmez; iyileştirme ayrı katmanda alternatif olarak hazırlanır.
3. Müşteriye hiçbir şey gönderilmez.
4. Proje başında belirlenen bütçeyi aşan para ya da kredi harcanmaz.

Ayrıca son işlemin üçüncü basamağı (tüm görüntüyü yeniden üretme) tam otomatikte uygulanmaz.

## 4. Proje başı soru akışı

**Giriş kapısı (25 Aralık 2026'da eklendi).** İlk soru niyettir ve çoklu seçimlidir: Hepsi (uçtan uca), Unreal'e geçir (A), Projeyi analiz et (B), En iyi render'ı al (C). Aynı çağrıda manipülasyon sorulur; "elimde hazır kare var" cevabı yalnızca manipülasyon yoludur (D). Birden fazla yol seçilince sıra A, B, C'dir.

- **B, analiz:** sahneye dokunmadan on beş kapının kontrol kısmı çalışır; bulgular önem ve emeğe göre sıralanır; kullanıcı neyin uygulanacağını seçer.
- **C, render:** yalnızca kameranın gördüğü denetlenir; derinlik hızlı, dengeli ya da tam; manipülasyon yöntemi deneme karesinden sonra, gerekiyorsa sorulur.
- **D:** maske yoksa tüm görüntü manipülasyonuna izin verilir; rapora "geri bindirme yapılamadı" yazılır.
- **Mevcut sahnede sadakat:** referans dosyası yoksa sahnenin denetim öncesi hali referans olur.

Ayrıntı: `flow/giris.md` ve yol dosyaları.

Her seferinde en fazla dört soru; her soruda önerilen şık işaretli ve "sonra karar veririm" seçeneği var.

| Aşama | Sorular |
|---|---|
| Kimlik | Proje adı, müşteri, şehir (şimdilik yalnızca Konya), parsel konumu ve kuzey |
| Niyet | Çıktı türü (render, sunum modu, dijital ikiz), ayar (gerçekçi, sunum), format (yatay, dikey, ikisi), çalışma biçimi |
| Envanter | Eldeki dosyalar: 3ds Max, AutoCAD, vaziyet planı, eski render, malzeme listesi, saha fotoğrafı, hiçbiri |
| Referans | Referans görsel ya da video: müşteri verdi, kütüphaneden seç, ikisi, yok |
| Hava | Saat, gökyüzü, mevsim, özel durum (birden fazla profil seçilebilir) |
| İçerik | Eskitme seviyesi, peyzaj durumu, insan ve araç, yapay ışık |
| Teslim | Müşteri donanımı, rapor biçimi (web sayfası, PDF), manipülasyon izni (evet, yalnızca renk ve ton, hayır), bütçe |

Envanter cevabı senaryoyu belirler: tam referans, kısmi referans, sıfırdan geliştirme. Kapılara özel sorular o kapıya gelindiğinde sorulur. Aynı projeye dönüldüğünde yalnızca özet ve "nereden devam edelim?" gelir.

Şehir yalnızca şehir görünümü ve peyzaj tür seçimi için kullanılır.

## 5. Referans sistemi

| Tür | Görevi | Yeri |
|---|---|---|
| Gerçek fotoğraflar (`references/real/`) | Gerçeklik ölçüsü | Skill reposu |
| Pinterest panoları | Hava hedefi | Skill reposu |
| Stüdyo kütüphanesi (`references/studio/`) | Kalite hedefi | Skill reposu |
| Müşteri referansı | Projeye özel beklenti | Yalnızca proje klasörü |

- Referans kopyalanmaz, çözümlenir: ışık yönü, ton, doygunluk, kamera yüksekliği ve hareketi çıkarılır, en yakın profile ve reçeteye bağlanır, "şunu anladım" diye teyit istenir.
- Müşteri referansı gerçeklik sınırlarını aşıyorsa skill söyler ve "sunum" ayarını önerir.
- Videolar repoda tutulmaz; bağlantı ve çözümleme tutulur.
- Müşteri referansı, sen istersen proje sonunda stüdyo kütüphanesine terfi eder.

## 6. Referansa sadakat politikası

| Sınıf | Ne girer | Skill ne yapar |
|---|---|---|
| Kilitli | Referansta açıkça tanımlı: geometri, ölçü, konum, kat sayısı, cephe boşlukları, vaziyet, kuzey, adı konmuş malzeme ve renk | Değiştirmez; gerekirse durur ve sorar |
| Yorumlanan | Referansta var ama belirsiz | Depodan seçer, varsayım olarak işaretler, gösterir |
| Serbest | Referansta yok: atmosfer, kamera, araç, insan, mobilya, parsel dışı çevre, yıpranma | Profil ve reçetelere göre yapar, raporda belirtir |

- **Çelişkide öncelik:** ölçü için AutoCAD, form için 3ds Max, yerleşim için vaziyet planı, malzeme ve renk için müşteri görselleri, son olarak sözlü tarif. Çelişki sessizce çözülmez, yan yana gösterilip sorulur.
- **Varsayım defteri:** her yorum ve uydurma proje kartında tek satır (ne, neden, kaynak, durum).
- **Yorumlanan seçimleri stüdyo onaylar;** müşteriye toplu sunulur.
- **Skill iyileştirme önerebilir ama uygulamaz.**
- **İyileştirme yerinde yapılmaz:** hedef görsel, onay, ayrı katmanda kurulum, aynı kameralardan kıyas, onaylanan hal kilitlenir.
- **Fizik düzeltmesi:** tasarım niyeti korunur, fizik düzeltilir; raporda ayrı başlık.
- **Doğrulama:** üstten bindirme, sayım (kat, pencere, blok), kamera eşleme.

## 7. Zor görev protokolü

Depoda karşılığı olmayan ya da referansı bulunmayan bölgeler için:

1. Bölgenin görüntüsü alınır ya da betimlenir.
2. Hedef görsel üretilir: Google Flow (varsayılan) ya da GPT Image (sorulur). Skill adımı kendisi yürütür; kullanıcıdan yalnızca araca giriş yapması istenir.
3. Hedef görsel onaylanır.
4. Model gerekiyorsa ChatGPT ile Blender'da üretilir; doku ve hazır model Poliigon ve Fab'dan alınır.
5. Projeye ayrı katmanda eklenir, kapıdan geçirilir.

## 8. Kalite kapıları

### Ortak yapı

Her kapı aynı beş adımdan oluşur: giriş koşulu, otomatik kontrol (kalırsa skill kendi düzeltir), referans kıyası, soru ("İstediğiniz gerçeklik seviyesine ulaştı mı?": evet, hayır, kısmen), kayıt.

- Her katman kusurunu en çok gösteren koşulda yargılanır: malzeme ve eskitme nötr muayene ışığında ve yakından; peyzaj göz hizasından ve yan ışıkta; yapay ışık blue hour'da güneş kapalıyken; doğal ışık profilin kendi saatinde.
- Muayene ışığı sabittir: her projede aynı nötr gökyüzü.
- Geçilmiş katmanda değişiklik olursa yalnızca etkilenen kapılar yeniden açılır.
- Proje başındaki cevaplara göre kapılar açılır ya da atlanır.

### Kapı listesi

| # | Kapı | Katman | Neye bakılır |
|---|---|---|---|
| 1 | Aktarım | Doğruluk | Ölçek, birim, pivot, eksik parça, üstten bindirme, sayım |
| 2 | Envanter | Doğruluk | Gelen malzeme, doku ve modellerin dökümü; ihtiyaç listesi |
| 3 | Çevre ve bağlam | Doğruluk | Komşu yapılar, yollar, arazi eğimi, ufuk, şehir görünümü |
| 4 | Malzeme (girişinde doku kalitesi) | Yüzey | Atama, döşeme ölçeği, değer aralığı, tekrar |
| 5 | Eskitme | Yüzey | Nedenli yıpranma, tekrar eden kir deseni |
| 6 | Peyzaj | Yüzey | Üç katman, tür uyumu, zemine oturma, geçiş bölgeleri |
| 7 | Doğal ışık ve atmosfer | Işık | Profil değerleri, sayısal sınırlar |
| 8 | Yapay ışıklandırma | Işık | Fiziksel birim, renk sıcaklığı, denge, pencere dağılımı |
| 9 | Yaşam izleri | Sunum | Araç, insan, eşya; ölçek ve doğallık |
| 10 | Kamera | Sunum | Düşey çizgiler, yükseklik, odak, kadraj |
| 11 | Teknik sağlık | Sunum | Çakışma, titreme, oturmama, ışık sızıntısı |
| 12 | Performans | Sunum | Kare hızı, yükleme; yalnızca sunum modu ve dijital ikiz |
| 13 | Render | Çıktı | Profil seçimi, render merdiveni |
| 14 | Son işlem | Çıktı | Manipülasyon gerekli mi, sadakat bindirmesi |
| 15 | Teslim | Çıktı | Çözünürlük, gürültü, dosya düzeni, rapor |

Çökme koruması bir kapı değildir; tüm kapıların altında sürekli çalışır (bölüm 13).

### Kapı ayrıntıları

**Envanter.** Tara (her malzeme, doku, model), önem ver (yakın, orta, uzak, görünmüyor), eşle (çeviri tablosu), karar ver (kalır, yükseltilir, eksik, soru), ihtiyaç listesi çıkar (hava, peyzaj, çevre ürünleri), tek tabloda onaylat. Çıktısı sonraki kapıların iş emridir.

**Doku kalitesi.** Eşiği geçmeyen doku sahneye girmez. Kaynak sırası: zorunlu ürünler, Poliigon, Fab, kendi üretim. İnternetten bulunmuş görsel ve müşterinin düşük çözünürlüklü dokusu kullanılmaz; yalnızca "hangi malzeme isteniyor" bilgisini verir.

| Kontrol | Eşik |
|---|---|
| Yoğunluk | Metre başına yakın plan 2000, orta 1000, uzak 500 piksel; en yakın kamerada bir doku pikseli bir ekran pikselini aşmaz |
| Harita seti | Renk, normal, pürüzlülük zorunlu; yakın planda yükseklik de |
| Gerçek ölçü | Bilinmeyen ölçülü doku girmez |
| Temizlik | Gömülü gölge, sıkıştırma izi, büyütme yok |
| Fizik aralığı | Değer gerçek malzeme aralığında |
| Teknik ayar | Renk dışı haritalar doğrusal; normal yönü Unreal'e uygun |

Tekrar görünüyorsa çözüm sırası: daha geniş alan kaplayan doku, varyasyon katmanı, eskitme.

**Eskitme.** Seviye: yeni teslim, hafif yaşanmış (varsayılan), yaşanmış. Eskitme asla eşit dağılmaz, bir nedeni izler (su izi, sıçrama kiri, el teması, köşe aşınması, derz koyulaşması, kuzey cephede yosun). Tasarım rengi değişmez.

**Peyzaj.** Tür şehre ve iklime uyar; mevsime göre yaprak durumu değişir. Üç katman zorunlu: yer örtücü, çalı, ağaç. Geçiş bölgeleri (çim ve kaldırım birleşimi, ağaç dibi, bordür) ayrıca bakılır. Referansta yerleşim varsa kilitli, tür belirtilmemişse yorumlanan.

**Yapay ışıklandırma.** Fiziksel birim ve gerçek armatür dağılımı. Varsayılan 2700 ile 3000 K; sahnede en fazla üç farklı sıcaklık. Işık duvarı sıyırır, yol ışığı alçak ve aşağı dönük, havuzlar arasında karanlık kalır. Pencerelerin hepsi yanmaz, aynı parlaklıkta ve renkte olmaz. Asıl sınav denge: blue hour'da gökyüzü ve cephe aynı karede okunur.

**Yaşam izleri.** İnsan kullanılır. Gezilebilir çıktılarda insanlar ya hareketli olur ya da uzak planda kalır.

**Teknik sağlık.** Bul (durağan tarama ve görsel tarama: titreme testi, hareket testi, ışık sızıntısı, sabit tur), sınıfla (kritik, orta, düşük), düzelt (belirti değil neden; 1 cm altı kaydırma otomatik, üstü sorulur), doğrula, kaydet. Her kapının sonunda hafif tarama, kameradan sonra tam tarama.

**Performans.** İki hedef: stüdyo (RTX 5090, en yüksek ayar) ve müşteri (ölçeklenebilir; donanım bilinmiyorsa orta seviye kart varsayılır).

## 9. Sayısal sınırlar

Sınırlar elle yazılmaz: `tools/calibrate_limits.py`, referans kütüphanesindeki görsellerin tek tek ölçümlerinden `profiles/sinirlar.json` dosyasını üretir. Kütüphane büyüdükçe yeniden çalıştırılır. Ölçüm **müşterinin göreceği son karede** yapılır (`tools/measure_frame.py`).

Her ölçü için iki bant vardır:

| Sonuç | Anlamı | Kapıya etkisi |
|---|---|---|
| Geçti | Değer, referans görsellerin yüzde 10 ile 90 dilimi içinde | Geçer |
| Sınırda | Referanslarda görülen ama uç bir değer | Geçer; göz kontrolü istenir, tam otomatikte not düşülür |
| Kaldı | Hiçbir referans görselde görülmeyen değer | Geçmez |

25 Aralık 2026 itibarıyla iç bantlar:

| Aile | Ayar | Doygunluk | Kontrast (stop) | Kaynak | Durum |
|---|---|---|---|---|---|
| Gündüz | Gerçekçi | 0,19 ile 0,39 | 4,2 ile 7,0 | 31 gerçek fotoğraf | Kalibre |
| Gündüz | Sunum | 0,26 ile 0,37 | 4,9 ile 7,1 | 6 stüdyo render'ı | Geçici |
| Kapalı | Gerçekçi | 0,11 ile 0,35 | 4,0 ile 7,5 | 12 gerçek fotoğraf | Geçici |
| Sis | Gerçekçi | 0,04 ile 0,39 | 3,7 ile 6,4 | 14 gerçek fotoğraf | Geçici |
| Blue hour | Gerçekçi | 0,33 ile 0,59 | 4,2 ile 7,3 | 16 gerçek fotoğraf | Geçici |
| Golden hour, gece | İkisi | yok | yok | Gerçek fotoğraf eksik | Ölçülecek |

Notlar:

- **İlk önerilen dar aralıklar bırakıldı.** Pano ortancalarından türetilen ilk sınırlar (örneğin gündüz doygunluk 0,20 ile 0,40, renk sıcaklığı 6000 ile 7200 K, siyah alan en fazla %2) denendiğinde gerçek gündüz fotoğraflarının 19'undan yalnızca 4'ü geçti. Sınırlar bu yüzden görsellerin tek tek dağılımına göre yeniden üretildi.
- **Renk sıcaklığı tavsiye niteliğindedir.** Tüm karenin ortalamasından hesaplandığı için gökyüzü ve bitki oranına göre çok değişir (gerçek gündüz fotoğraflarında 5000 ile 13700 K). Aralık dışı değer uyarı verir, kapıyı kapatmaz.
- **Ölçüm göz kararının yerini tutmaz.** Bu sınırlar "gerçek fotoğrafta hiç görülmeyen" değerleri yakalar (aşırı doygunluk, patlama, ezilmiş siyah). Sınırı geçen bir kare kötü olabilir; her kapıda referans kıyası ayrıca yapılır.
- "Geçici" sınırlar az sayıda örneğe dayanır; 20 görselin altındaki her aile böyle işaretlenir.
- Sunum ayarı için ayrı örnek yoksa gerçekçi sınırın doygunluk üst değeri 0,05 artırılır.

## 10. Hava profilleri

Eksenler: saat (şafak, sabah golden hour, kuşluk, öğle, ikindi, akşam golden hour, gün batımı, akşam blue hour, gece) × gökyüzü (açık, parçalı bulutlu, kapalı, puslu, sisli) × özel durum (ıslak zemin, fırtına öncesi, kar, sonbahar) × mevsim.

Çekirdek set: berrak ikindi; parçalı bulutlu gündüz; sabah golden hour ve hafif pus; akşam golden hour; akşam blue hour; blue hour ve ıslak zemin; kapalı yumuşak; gece. İkinci dalga: gün batımı, sis, fırtına, kar.

Kurallar:

- Güneş konumu şehir ve tarihten hesaplanır.
- Cephe uyumu kontrol edilir: seçilen saatte ana cephe ışık alıyor mu?
- Dijital ikiz ve sunum modunda profiller tek bir gün eğrisinin duraklarıdır.
- Her profilin iki ayarı vardır: gerçekçi ve sunum.
- Ana sistem Ultra Dynamic Sky. Sis, yağmur ve kar profillerinde ilgili Easy ürünü üzerine eklenir. EasyAtmos yalnızca tek kareli kahraman render'da kullanılır.

## 11. Malzeme deposu

Depo skill reposunda durur ve tüm projelerde ortaktır.

**Kayıt alanları:** kod, ad, kategori, sınıf (zorunlu, tercihli, opsiyonel), kaynak ve kimlik, gerçek ölçü, değer ve pürüzlülük aralığı, nerede kullanılır ve kullanılmaz, uyumlu eskitme katmanları, kıyas fotoğrafı, render yolu uyumu (Lumen, Path Tracer), geçmiş.

**Mekanizmalar:** çeviri tablosu (müşteri terimi → depo kodu), ana malzeme yapısı (az ana malzeme, çok türev; eskitme, ıslaklık, kar katmanları ana malzemede), terfi kuralı (onaylı projede kullanılan ürün tercihli olur; zorunluya yalnızca senin kararınla girer).

**Başlangıç envanteri**

| Rol | Ürün | Sınıf |
|---|---|---|
| Gökyüzü | Ultra Dynamic Sky | Zorunlu |
| Çim | Kentucky Bluegrass | Zorunlu |
| Doku | Poliigon (sınırsız üyelik) | Zorunlu |
| Atmosfer | EasyAtmos | Tercihli |
| Sis | EasyFog | Tercihli |
| Yağmur | EasyRain | Tercihli |
| Kar | EasySnow | Tercihli |
| Arazi | Brushify | Tercihli |
| Yol | Road Creator Pro | Tercihli |
| Su | Fluid Flux | Tercihli |
| Ateş | Realistic Fire VFX | Tercihli |
| Yonca | White Clover v1.2 | Tercihli |
| Çit | Hedges Bundle Pack | Tercihli |
| Ağaç | Nanite Wind Tree, taranmış Olea europaea | Tercihli (Konya ikliminde yalnızca müşteri isterse) |
| Orman | MAWI Broadleaf ve Conifer Forest Biome | Tercihli |
| Orman | MAWI Redwood Forest Biome | Tercihli (Konya ikliminde kullanılmaz) |

Bekleyen: stüdyonun vereceği ek zorunlu ürün listesi; her ürünün iki render yolunda test edilmesi.

## 12. Kamera

**Durağan reçeteler**

| Reçete | Yükseklik | Odak |
|---|---|---|
| Kahraman üç çeyrek | 1,6 m | 24 ile 35 mm |
| Dik cephe | Cephe ortası | 35 ile 50 mm |
| Avlu, tek kaçış noktası | 1,6 m | 24 ile 28 mm |
| Eğik kuşbakışı | 30 ile 120 m | 24 ile 35 mm |
| Tam tepe | Parsele göre | 35 mm |
| Sokak, yaya gözü | 1,6 m | 35 mm |
| Ön plan çerçeveli | 1,6 m | 35 ile 50 mm |
| Detay | Değişken | 50 ile 85 mm |
| İçeriden dışarıya | 1,2 ile 1,6 m | 24 ile 35 mm |

Kurallar: tam kare sensör; 18 mm altı yok; düşey çizgiler dik (kamera eğilmez, görüntü kaydırılır); güneş yanda ya da arkada; kameralar `K01`, `K02` diye adlandırılır ve onaydan sonra kilitlenir; her kahraman kamera yatay ve dikey için ayrı kadrajla kurulur, dikey kare kırpılmaz.

Yerleştirme: skill yapının sınırlarından ve güneş yönünden aday konumlar hesaplar, her reçete için önizleme alır, sen seçersin.

**Hareket kuralları** (referans videolardan): açılış binayla yapılmaz; plan sırası geniş, orta, ayrıntı; plan süresi 3 ile 6 saniye ve tek hareket; hareket yavaştır; her planda ön plan bulunur; gezilebilir çıktıda yürüyüş gerçek insan hızındadır ve kamera yüzeylerin içinden geçmez.

## 13. Çökme koruması

- **Önleme:** ağır işlemden önce kayıt; büyük işler parçalara bölünür; bellek kontrolü; arka plan derlemesi bitmeden yeni işe başlanmaz.
- **Kontrol noktası:** her kapı geçildiğinde adlandırılmış kayıt.
- **İş günlüğü:** her adım başlarken ve biterken proje kartına yazılır.
- **Kurtarma:** Unreal yeniden açılır, son kontrol noktası hafif taramayla doğrulanır, günlükten devam edilir. Çöken adım aynı şekilde tekrarlanmaz: önce daha küçük parçalarla, sonra farklı yöntemle; üçüncü çökmede durdurulur ve bildirilir.
- **Kayıt:** tetikleyici ve çözüm hata kataloğuna girer.

## 14. Render

Ortam: Unreal'in son sürümü (her projede okunup karta yazılır), RTX 5090. Varsayılan yol Path Tracer.

| Profil | Yol | Ne için |
|---|---|---|
| Kahraman kare | Path Tracer | Durağan kareler, camlı cepheler |
| Film | Süre varsa Path Tracer, yoksa Lumen (kare sayısı ve tahmini süreyle sorulur) | Tanıtım filmi |
| Canlı | Lumen, gerçek zamanlı | Sunum modu, dijital ikiz |

**Render merdiveni:** önizleme (kadraj ve ışık onayı), deneme (son ayarlarla küçük boyut; sınırlar burada ölçülür), titreme denemesi (yalnızca film; 2 saniyelik parça), final.

Kurallar:

- Aynı sahne iki yolda da aynı görünmeli; Path Tracer karesi Lumen'in doğruluk kontrolüdür.
- Ayarlar hazır şablon olarak skill'de durur ve test sahnesinde ölçülerek sabitlenir; forumdan ezber alınmaz.
- Durağan Path Tracer karesinde örnekler uzamsaldır; animasyonda zamansal.
- Isınma kareleri her şablonda tanımlıdır.
- Çok büyük baskı işlerinde parçalı Lumen render yerine Path Tracer kullanılır.
- Her kare iki kopya çıkar: doğrusal EXR ve doğrudan kullanılacak görüntü; maske için nesne kimliği katmanı.
- Her render'ın ayarı, süresi ve sonucu proje kartına yazılır.
- Sürüm değişince test sahnesi yeniden render alınır.

## 15. Son işlem

Hedef: Unreal çıktısı tek başına teslim edilebilir olmalıdır. Manipülasyon yalnızca bu tutmadığında devreye girer ve tek amacı gerçekçiliği artırmaktır; tasarım değiştirilmez, öğe eklenmez.

| Basamak | Sorun | Araç | Risk |
|---|---|---|---|
| 1. Renk ve ton | Görüntü yapay ya da fazla temiz | Adobe bağlayıcısı | Yok |
| 2. Bölgesel düzeltme | Tek bölge kötü | Adobe bağlayıcısı, maskeli üretken dolgu | Düşük |
| 3. Tüm görüntü | Genel gerçeklik hissi eksik | ChatGPT, Flow, ReRender | Yüksek |

- Sorunu çözen en düşük basamak kullanılır.
- Kare sınırları geçiyorsa soru sorulmaz. Geçmiyorsa skill sorunu ve önerdiği basamağı gösterir; şıklar: önerileni uygula, başka basamak, Unreal'de düzelt, olduğu gibi teslim et.
- Üçüncü basamakta mimari, nesne kimliği maskesiyle Unreal çıktısından geri bindirilir; ardından bindirme kontrolü yapılır.
- Unreal çıktısı her zaman saklanır.
- Her manipülasyon nedeniyle hata kataloğuna yazılır ve ilgili kapıya iş olarak döner.
- Başarı ölçüsü: manipülasyon gerektiren kare oranı projeden projeye düşer.

Doğrulanacak: Adobe bağlayıcısının EXR desteği, dışarıdan maske kabulü, çözünürlük sınırı ve kredi tüketimi.

## 16. Rapor

Her işin sonunda proje klasörüne yazılır. Biçim proje başında sorulur.

Başlıklar: ne yapıldı; önce ve sonra; ölçümler ve sınırlar; varsayımlar; teknik düzeltmeler ve fizik düzeltmeleri; açık konular; öneriler.

İki sürüm: iç rapor (hepsi) ve müşteri raporu (görseller, onay bekleyen varsayımlar, öneriler; teknik ayrıntı yok).

## 17. Kendini geliştirme

- **Proje sonu kaydı:** ne tuttu, ne tutmadı; kapılardaki "hayır" cevapları ve gerekçeleri.
- **Hata kataloğu:** belirti, neden, çözüm. Teknik kusurlar, çökmeler ve manipülasyon nedenleri buraya girer.
- **Aday profil ve reçete:** onaylanan yeni bir görünüm aday olarak kaydedilir; senin onayınla kalıcı olur.
- **Depo büyümesi:** terfi kuralıyla.
- **Sabit test sahnesi:** yeni kurulacak küçük bir sahnedir (tek blok, bir avlu, bir yol, üç katmanlı peyzaj). Her profil, ürün ve render şablonu bu sahnede denenir; sürüm ya da kural değişince yeniden render alınır.
- Skill kural değişikliğini önerir, uygulamaz.

## 18. Dosya yerleşimi

**Skill reposu** (`Adil-Efe/unreal-reality`, özel):

```
SKILL.md                 çekirdek: akış ve yönlendirme (kısa)
policies/                sadakat, tam otomatik, son işlem, çökme koruması
gates/                   her kapı için bir dosya
profiles/                hava profilleri ve sayısal sınırlar
recipes/                 kamera, hareket, render şablonları
depot/                   malzeme deposu, çeviri tablosu
catalog/                 hata kataloğu, öğrenilenler
templates/               proje kartı, rapor şablonları
tools/                   ölçüm ve kontrol betikleri
references/              gerçek fotoğraflar, panolar, stüdyo kütüphanesi
docs/                    bu plan
```

**Proje klasörü** (her Unreal projesinin yanında): proje kartı, varsayım defteri, iş günlüğü, kontrol noktaları listesi, müşteri referansları, raporlar ve önce/sonra görselleri.

## 19. Kurulum sırası

1. Çekirdek ve proje kartı: `SKILL.md`, soru akışı, kart şablonu.
2. Politikalar: sadakat, tam otomatik, çökme koruması.
3. Kapılar 1 ile 4 (aktarım, envanter, çevre, malzeme) ve ölçüm betikleri.
4. Sabit test sahnesi ve ilk hava profilleri; geçici sınırların kesinleştirilmesi.
5. Kapılar 5 ile 12.
6. Render şablonları ve son işlem.
7. Rapor şablonları ve kendini geliştirme kayıtları.
8. Gerçek bir projede ilk uçtan uca deneme.

## 20. Kurulum, güncelleme ve yedek

**Kurulum: genel (tek kopya).** Skill, kullanıcının genel skill klasörüne repo klonu olarak kurulur ve her projede kullanılabilir:

```
git clone https://github.com/Adil-Efe/unreal-reality.git "$HOME/.claude/skills/unreal-reality"
```

- Kurulum, `SKILL.md` yazıldıktan sonra yapılır; o dosya olmadan klasör skill sayılmaz.
- Güncelleme: klasörde `git pull`. Skill üzerinde yapılan her değişiklik bu klondan commit edilip gönderilir; ikinci bir çalışma kopyası tutulmaz.
- Başka bir bilgisayara kurulum aynı komuttur (GitHub hesabının repoya erişimi olmalı).

**Projeye kurulum yapılmaz.** Unreal projesinin klasörüne skill kopyalanmaz; oraya yalnızca o projenin verisi yazılır (`unreal-reality/` alt klasörü: proje kartı, varsayım defteri, iş günlüğü, müşteri referansları, raporlar). Gerekçe: her projede ayrı skill kopyası, depo ve hata kataloğunun projeler arasında ayrışmasına yol açar.

**Yedek: üç katman.**

1. GitHub (özel repo): asıl yedek; her değişiklik gönderilir.
2. Sürüm etiketi: her onaylı aşamada etiket atılır (`plan-v1`, sonra `v0.1` ...); istenen sürüme dönülebilir.
3. Yerel paket: etiket atıldığında repo tek dosya halinde (`git bundle`) Masaüstü'ndeki `unreal-reality-yedek` klasörüne yazılır. İnternet ya da GitHub olmadan `git clone <paket>` ile geri yüklenir.

Proje verisi (kart, raporlar) skill reposuna girmez; Unreal projesiyle birlikte yedeklenir.

## 21. Açık konular

1. Stüdyonun vereceği ek zorunlu ürün listesi.
2. Depodaki ürünlerin Path Tracer ve Lumen uyum testi.
3. Geçici sayısal sınırlar (kapalı, sis, blue hour, golden hour, gece).
4. Adobe bağlayıcısı denemesi.
5. Konya için uygun bitki türü listesi ve şehir görünümü.
6. Eksik referanslar: gerçek golden hour'da bina, modern malzeme yakın çekimleri, dış mekân filmi.
7. İç mekân profilleri (dış mekândan sonra).
