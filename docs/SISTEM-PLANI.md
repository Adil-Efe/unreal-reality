# unreal-reality: sistem planı

Durum: onaylandı (25 Aralık 2026). 26 Aralık 2026'da onaylanan değişiklikler işlendi; listesi bölüm 22'de.

Bu belge kararları ve gerekçelerini toplar. Plan ile bir kapı, akış ya da politika dosyası çelişirse uygulama dosyası geçerlidir.

## 1. Amaç ve kapsam

Müşteriden gelen mimari proje (3ds Max, AutoCAD, vaziyet planı; bazen hiçbiri) Unreal Engine'e aktarılır ve dört çıktıdan biri ya da birkaçı üretilir: durağan kare, film, sunum modu, dijital ikiz.

Tek ölçüt: sahnenin gerçek hayata en yakın görünmesi. Skill'in işi bu kaliteyi şansa ve uzun uğraşa değil, sisteme bağlamak ve her projede aynı asgari seviyeyi sağlamaktır.

Kapsam dışı (şimdilik): iç mekân. Dış mekân oturduktan sonra eklenir; o zamana kadar istenirse skill bunu söyler ve durur. `fine-uretim` skill'inden tamamen bağımsızdır; Unreal sahnesi işi yalnızca bu skill'indir.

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
| Adım adım | Kapının içinde de onay; kapı başına en çok üç |
| Kapı onaylı (varsayılan) | Her kapının sonunda onay |
| Tam otomatik | Onay beklenmez; hakem sayısal sınırlar ile yazılı göz kontrolüdür, ikisi birlikte |

**Tam otomatik kuralları**

- Kip yalnızca o iş için geçerlidir. Başlamadan önce bütün sorular, araçlar ve izinler "Ayrılmadan önce" listesiyle denenir.
- Kapılar kalkmaz. Takılan birim kapı değil kalemdir (bir malzeme, bir hava, bir kare): üç farklı düzeltmeden sonra `insan-gozu-gerekli` olur, öteki kalemler sürer. Hepsi takıldıysa ve süre varsa finaller taslak adıyla alınır.
- Seçim sırası: zorunlu ürün, tercihli ürün, aynı türden en yakın kaliteli Poliigon malzemesi. Her seçim varsayım defterine kendi türüyle, "Kararı veren: otomatik" diye yazılır; onaylanmadan ortak listeye girmez.
- Her kapıdan sonra kıyas görseli ve rapor proje klasörüne yazılır; görsel ile üç satırlık özet sohbete de gönderilir. Bildirim yalnızca iş durunca ve bitince.
- Dönüşte tüm otomatik kararlar tek listede, ayrı ayrı geri alınabilir halde sunulur.

**Tam otomatikte bile bekleyen şeyler** (geri alınabilen serbest, geri alınamayan bekler):

- Silme yapılmaz; eski hal gizlenir.
- Kilitli öğe yerinde değiştirilmez; iyileştirme ayrı katmanda alternatif olarak hazırlanır.
- Müşteriye hiçbir şey gönderilmez.
- Satın alma yapılmaz; yalnızca aboneliklerin kredisi serbesttir ve kullanımı yazılır.
- Son işlemin üçüncü basamağı (tüm görüntüyü yeniden üretme) uygulanmaz.
- Skill klasörüne yazılmaz; katalog ve depo kayıtları iç raporda öneri olarak birikir.

Tam liste `policies/tam-otomatik.md`, "Bekleyenler" bölümündedir.

## 4. Proje başı soru akışı

**Giriş kapısı (25 Aralık 2026'da eklendi).** İlk soru niyettir ve çoklu seçimlidir: Hepsi (uçtan uca), Unreal'e geçir (A), Projeyi analiz et (B), En iyi render'ı al (C). Aynı çağrıda manipülasyon sorulur; "elimde hazır kare var" cevabı yalnızca manipülasyon yoludur (D). Birden fazla yol seçilince sıra A, B, C'dir.

- **B, analiz:** özgün sahneye dokunmadan ilk on üç kapının kontrol kısmı çalışır; bulgular önem ve emeğe göre sıralanır; kullanıcı neyin uygulanacağını seçer.
- **C, render:** yalnızca kameranın gördüğü denetlenir; derinlik hızlı, dengeli ya da tam; manipülasyon yöntemi deneme karesinden sonra, gerekiyorsa sorulur.
- **E, ayar yolu (29 Aralık 2026'da eklendi):** bitmiş projede doku, model ve renk değişmeden yalnızca ışık, malzeme, lamba ve render ayarları deneme sahnesinin değerlerine getirilir. Her malzemenin kopyasına aynı ayar katmanı eklenir, renk ölçülerek korunur, tek komutla geri alınır.
- **D:** maske yoksa tüm görüntü manipülasyonuna izin verilir; sonuç gözle kontrol edilir, kararı kullanıcı verir.
- **Mevcut sahnede sadakat:** referans dosyası yoksa sahnenin denetim öncesi hali referans olur. Hazır sahnenin gökyüzü sistemi ve zemin bitkisi ürünü korunur; geçiş ayrı bir iş olarak sorulur.

Ayrıntı: `flow/giris.md` ve yol dosyaları.

Her seferinde en fazla dört soru; bir önerisi varsa önerilen şık ilk sırada ve işaretlidir; erteleme "Diğer" ile yapılır.

| Aşama | Sorular |
|---|---|
| Kimlik | Proje adı, müşteri, projenin şehri, parsel konumu, kuzey, ana cephe |
| Niyet | Çıktı (durağan kare, film, sunum modu, dijital ikiz), ayar (gerçekçi, sunum, ikisi), çalışma biçimi; render isteniyorsa kamera, ışık, render yolu, süre sınırı ve derinlik |
| Envanter | Eldeki dosyalar: 3ds Max, AutoCAD, vaziyet planı, eski render, malzeme listesi, saha fotoğrafı, hiçbiri |
| Referans | Görsel ya da video: kütüphanedekiler, müşteri verdi, eklenecekler var, yok |
| Hava | Saat, gökyüzü, mevsim, özel durum (birden fazla profil seçilebilir) |
| İçerik | Peyzaj, yaşam izleri, yapay ışık (Kapı 2'nin başında); eskitme (Kapı 5'te). Tam otomatikte hepsi başta |
| Teslim | Teslim ölçüsü ve oranları, süre sınırı, dış servis izni, rapor biçimi (yerel web sayfası, PDF); müşteri donanımı Kapı 12'de |

Envanter cevabı modelin kaynağını belirler: 3ds Max dosyası, çizim, yalnızca tarif ya da mevcut sahne. Kapılara özel sorular o kapıya gelindiğinde sorulur. Aynı projeye dönüldüğünde yalnızca özet ve "nereden devam edelim?" gelir.

Projenin şehri güneş hesabı, iklime uygun bitki seçimi ve şehir görünümü için kullanılır. Şehir görünümü yalnızca Konya için hazırdır.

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
- **Varsayım defteri:** her yorum ve uydurma, projenin `varsayim-defteri.md` dosyasında tek satır (ne, nerede, önceki hali, neden, kaynak, kararı veren, durum).
- **Yorumlanan seçimleri stüdyo onaylar;** müşteriye toplu sunulur.
- **Skill iyileştirme önerebilir ama uygulamaz.**
- **İyileştirme yerinde yapılmaz:** hedef görsel, onay, ayrı katmanda kurulum, aynı kameralardan kıyas, onaylanan hal kilitlenir.
- **Fizik düzeltmesi:** tasarım niyeti korunur, fizik düzeltilir; raporda ayrı başlık.
- **Doğrulama:** vaziyet planında köşe ölçümü, sayım (kat, pencere, blok), yapının ilk halinin dökümüyle karşılaştırma. Üstten bindirme ve eski render'la kamera eşleme yalnızca gözle bakmak içindir.

## 7. Zor görev protokolü

Depoda karşılığı olmayan ya da referansı bulunmayan bölgeler için:

1. Bölgenin görüntüsü alınır ya da betimlenir.
2. Hedef görsel üretilir: Google Flow (varsayılan) ya da GPT Image (sorulur). Skill adımı kendisi yürütür; kullanıcıdan yalnızca araca giriş yapması istenir.
3. Hedef görsel onaylanır.
4. Model gerekiyorsa önce Fab'da hazır model aranır, yoksa Blender'da kurulur. İkisi de ölçü ve doku denetiminden geçer.
5. Projeye ayrı katmanda eklenir, kapıdan geçirilir.

## 8. Kalite kapıları

### Ortak yapı

Her kapı aynı sırayla yürür: giriş koşulu, önce karesi, iş, otomatik kontrol ve hafif tarama (kalırsa skill kendi düzeltir), kıyas, soru ("İstediğiniz gerçeklik seviyesine ulaştı mı?": evet, hayır, kısmen), kayıt ve kontrol noktası. Sonuçların anlamı, deneme sayısı ve "hayır" cevabının yolu `policies/olcum-ve-onay.md` içindedir.

- Her katman kusurunu en çok gösteren koşulda yargılanır: malzeme ve eskitme nötr muayene ışığında ve yakından; peyzaj göz hizasından ve yan ışıkta; yapay ışık blue hour'da güneş kapalıyken; doğal ışık profilin kendi saatinde.
- Muayene ışığı sabittir: her projede aynı nötr gökyüzü.
- Geçilmiş katmanda değişiklik olursa yalnızca etkilenen kapılar yeniden açılır (bağımlılık tablosu `policies/olcum-ve-onay.md` bölüm 7).
- Proje başındaki cevaplara göre kapılar açılır ya da atlanır.

### Kapı listesi

| # | Kapı | Katman | Neye bakılır |
|---|---|---|---|
| 1 | Aktarım | Doğruluk | Ölçek, birim, pivot, eksik parça, köşe ölçümü, sayım; model yoksa kütlenin kurulması |
| 2 | Envanter | Doğruluk | Gelen malzeme, doku ve modellerin dökümü; ihtiyaç listesi |
| 3 | Çevre ve bağlam | Doğruluk | Komşu yapılar, yollar, arazi eğimi, ufuk, şehir görünümü |
| 4 | Malzeme (girişinde doku kalitesi) | Yüzey | Atama, döşeme ölçeği, değer aralığı, tekrar |
| 5 | Eskitme | Yüzey | Nedenli yıpranma, tekrar eden kir deseni |
| 6 | Peyzaj | Yüzey | Üç katman, tür uyumu, zemine oturma, geçiş bölgeleri |
| 7 | Doğal ışık ve atmosfer | Işık | Profil değerleri, sayısal sınırlar |
| 8 | Yapay ışıklandırma | Işık | Fiziksel birim, renk sıcaklığı, denge, pencere dağılımı |
| 9 | Yaşam izleri | Sunum | Araç, insan, eşya; ölçek ve doğallık |
| 10 | Kamera | Sunum | Düşey çizgiler, yükseklik, odak, kadraj |
| 11 | Teknik sağlık | Sunum | Çakışma, oturmama, ışık sızıntısı; film ve gezilebilir çıktıda titreme |
| 12 | Performans | Sunum | Uygulamanın kurulması ve paketlenmesi, kare hızı, yükleme; yalnızca sunum modu ve dijital ikiz |
| 13 | Render | Çıktı | Render türü, render merdiveni |
| 14 | Son işlem | Çıktı | Manipülasyon gerekli mi, binanın geri konması, sadakat |
| 15 | Teslim | Çıktı | Çözünürlük, gürültü, dosya düzeni, rapor |

Çökme koruması bir kapı değildir; tüm kapıların altında sürekli çalışır (bölüm 13).

### Kapı ayrıntıları

**Envanter.** Tara (her malzeme, doku, model), önem ver (yakın, orta, uzak, görünmüyor), eşle (çeviri tablosu), karar ver (kalır, yükseltilir, eksik, soru), ihtiyaç listesi çıkar (hava, peyzaj, çevre ürünleri), tek tabloda onaylat. Çıktısı sonraki kapıların iş emridir.

**Doku kalitesi.** Eşiği geçmeyen doku sahneye girmez. Kaynak sırası: zorunlu ürünler, Poliigon, Fab, kendi üretim. İnternetten bulunmuş görsel ve müşterinin düşük çözünürlüklü dokusu kullanılmaz; yalnızca "hangi malzeme isteniyor" bilgisini verir.

| Kontrol | Eşik |
|---|---|
| Yoğunluk | Metre başına yakın plan 2000, orta 1000, uzak 500 piksel; gereken yoğunluk kameradan hesaplanır, tablo taban değerdir (formül `gates/04-malzeme.md` içinde) |
| Harita seti | Renk, normal, pürüzlülük zorunlu; yakın planda yükseklik de |
| Gerçek ölçü | Bilinmeyen ölçülü doku girmez |
| Temizlik | Gömülü gölge, sıkıştırma izi, büyütme yok |
| Fizik aralığı | Değer gerçek malzeme aralığında |
| Teknik ayar | Renk dışı haritalar doğrusal; normal yönü Unreal'e uygun |

Tekrar görünüyorsa çözüm sırası: daha geniş alan kaplayan doku, varyasyon katmanı, eskitme.

**Eskitme.** Seviye: yeni teslim, hafif yaşanmış (varsayılan), yaşanmış. Eskitme asla eşit dağılmaz, bir nedeni izler (su izi, sıçrama kiri, el teması, köşe aşınması, derz koyulaşması, kuzey cephede yosun). Tasarım rengi değişmez.

**Peyzaj.** Tür şehre ve iklime uyar; mevsime göre yaprak durumu değişir. Yer örtücü, çalı ve ağaç: alan başına en az ikisi, projede üçü de bulunur. Belirtilmediyse peyzaj yaklaşık beş yıllıktır. Geçiş bölgeleri (çim ve kaldırım birleşimi, ağaç dibi, bordür) ayrıca bakılır. Referansta yerleşim varsa kilitli, tür belirtilmemişse yorumlanan.

**Yapay ışıklandırma.** Fiziksel birim ve gerçek armatür dağılımı. Varsayılan 2700 ile 3000 K; armatürlerde en fazla üç farklı sıcaklık; pencereler ayrı gruptur. Işık duvarı sıyırır, yol ışığı alçak ve aşağı dönük, havuzlar arasında karanlık kalır. Pencerelerin hepsi yanmaz, aynı parlaklıkta ve renkte olmaz. Asıl sınav denge: blue hour'da gökyüzü ve cephe aynı karede okunur.

**Yaşam izleri.** İnsan kullanılır. Gezilebilir çıktılarda insanlar ya hareketli olur ya da uzak planda kalır.

**Teknik sağlık.** Bul (durağan tarama ve görsel tarama: titreme testi, hareket testi, ışık sızıntısı, sabit tur), sınıfla (kritik, orta, düşük), düzelt (belirti değil neden; 1 cm altı kaydırma otomatik, üstü sorulur), doğrula, kaydet. Her kapının sonunda hafif tarama, kameradan sonra tam tarama.

**Performans.** İki hedef: stüdyo (RTX 5090, en yüksek ayar) ve müşteri (ölçeklenebilir; donanım bilinmiyorsa orta seviye kart varsayılır).

## 9. Sayısal sınırlar

Sınırlar elle yazılmaz: `tools/calibrate_limits.py`, referans kütüphanesindeki görsellerin tek tek ölçümlerinden `profiles/sinirlar.json` dosyasını üretir. Kütüphane büyüdükçe yeniden çalıştırılır. Ölçüm **müşterinin göreceği son karede** yapılır (`tools/measure_frame.py`).

Her ölçü için iki bant vardır:

| Sonuç | Anlamı | Kapıya etkisi |
|---|---|---|
| Geçti | Değer, gerçek fotoğrafların yüzde 10 ile 90 dilimi içinde | Geçer |
| Sınırda | Gerçek fotoğraflarda görülen ya da onlara çok yakın, uç bir değer | Geçer, işaretlenir |
| Kaldı | Gerçek fotoğraflarda görülen en uç değerin de yüzde 15 payla dışında | Geçmez |
| Yargılanmadı | O ışık için sınır yok | Gerçek fotoğrafla gözle kıyaslanır |
| Ölçülemedi | Dosya, komut ya da kurulum eksik | Deneme sayılmaz, eksik giderilir |

Yüzde 15 pay 26 Aralık 2026'da eklendi: paysız sınır, daha önce görmediği her dört gerçek fotoğraftan birini reddediyordu (73'te 18); payla bu 73'te 7'ye indi, aşırı doygun 18 örneğin yakalanması ise 16'dan yalnızca 15'e düştü.

26 Aralık 2026 itibarıyla bantlar (iç bant; parantez içinde dış sınır):

| Aile | Doygunluk | Kontrast (stop) | Sunumda doygunluk iç üst sınırı | Kaynak | Durum |
|---|---|---|---|---|---|
| Gündüz | 0,19 ile 0,39 (0,01 ile 0,54) | 4,2 ile 7,0 (1,7 ile 9,4) | 0,40 | 31 gerçek fotoğraf | Kalibre |
| Kapalı | 0,11 ile 0,35 (0,05 ile 0,48) | 4,0 ile 7,5 (2,7 ile 10,3) | 0,40 | 12 gerçek fotoğraf | Geçici |
| Sis | 0,04 ile 0,39 (0 ile 0,51) | 3,7 ile 6,4 (2,4 ile 7,4) | 0,44 | 14 gerçek fotoğraf | Geçici |
| Blue hour | 0,33 ile 0,59 (0,26 ile 0,67) | 4,2 ile 7,3 (2,9 ile 8,3) | 0,64 | 16 gerçek fotoğraf | Geçici |
| Golden hour, gece | yok | yok | yok | Gerçek fotoğraf eksik; yalnızca patlama ve siyah sınırı ödünç alınır | Ölçülecek |
| Kar | yok | yok | yok | Gerçek fotoğraf eksik | Ölçülecek |

Ortalama parlaklık, siyaha düşen ve patlayan alan da yargılanır; değerleri dosyadadır.

Notlar:

- **İlk önerilen dar aralıklar bırakıldı.** Pano ortancalarından türetilen ilk sınırlar (örneğin gündüz doygunluk 0,20 ile 0,40, renk sıcaklığı 6000 ile 7200 K, siyah alan en fazla %2) denendiğinde gerçek gündüz fotoğraflarının 19'undan yalnızca 4'ü geçti. Sınırlar bu yüzden görsellerin tek tek dağılımına göre yeniden üretildi.
- **Renk sıcaklığı tavsiye niteliğindedir.** Tüm karenin ortalamasından hesaplandığı için gökyüzü ve bitki oranına göre çok değişir (gerçek gündüz fotoğraflarında 5000 ile 13700 K). Aralık dışı değer uyarı verir, kapıyı kapatmaz.
- **Ölçüm göz kararının yerini tutmaz.** Bu sınırlar "gerçek fotoğrafta hiç görülmeyen" değerleri yakalar (aşırı doygunluk, patlama, ezilmiş siyah, çok karanlık ya da soluk kare). Sınırı geçen bir kare kötü olabilir; her kapıda referans kıyası ayrıca yapılır.
- "Geçici" sınırlar az sayıda örneğe dayanır; 20 görselin altındaki her aile böyle işaretlenir.
- Sunum ayarı ayrı örnekten değil, aynı gerçek fotoğraflardan gelir: yalnızca doygunluğun iç üst sınırı 0,05 artar, dış sınır değişmez. Gündüzde bu tavan senin 25 Aralık 2026 kararınla 0,40'tır.

## 10. Hava profilleri

Eksenler: saat (şafak, sabah golden hour, kuşluk, öğle, ikindi, akşam golden hour, gün batımı, akşam blue hour, gece) × gökyüzü (açık, parçalı bulutlu, kapalı, puslu, sisli) × özel durum (ıslak zemin, fırtına öncesi, kar, sonbahar) × mevsim.

Çekirdek set: berrak ikindi; parçalı bulutlu gündüz; sabah golden hour ve hafif pus; akşam golden hour; akşam blue hour; blue hour ve ıslak zemin; kapalı yumuşak; gece. İkinci dalga: gün batımı, sis, fırtına, kar.

Kurallar:

- Güneş konumu projenin yerinden ve tarihten hesaplanır (`tools/sun_position.py`); o tarihte tutmayan profil kurulmaz, söylenir.
- Cephe uyumu kontrol edilir: seçilen saatte ana cephe ışık alıyor mu?
- Dijital ikiz ve sunum modunda profiller tek bir gün eğrisinin duraklarıdır.
- Her profilin iki ayarı vardır: gerçekçi ve sunum.
- Yeni kurulan sahnede ana sistem Ultra Dynamic Sky'dır; hazır sahnenin gökyüzü sistemi korunur. Sis, yağan yağmur ve kar profillerinde ilgili Easy ürünü üzerine eklenir. EasyAtmos yalnızca tek kareli kahraman render'da kullanılır.

## 11. Malzeme deposu

Depo skill reposunda durur ve tüm projelerde ortaktır.

**Kayıt alanları:** kod, ad, kategori, sınıf (zorunlu, tercihli, opsiyonel), kaynak ve kimlik, gerçek ölçü, değer ve pürüzlülük aralığı, nerede kullanılır ve kullanılmaz, uyumlu eskitme katmanları, kıyas fotoğrafı, render yolu uyumu (Lumen, Path Tracer), geçmiş.

**Mekanizmalar:** çeviri tablosu (müşteri terimi → kaynak ve ürün kimliği), ana malzeme yapısı (az ana malzeme, çok türev; eskitme, ıslaklık, kar katmanları ana malzemede), terfi kuralı (onaylı projede kullanılan ürün tercihli adayı olur; sınıfı yalnızca senin kararınla değişir). **Zorunlu**, yeni kurulan her sahnede kullanılır demektir; denemede bozuk çıkarsa onayla, yalnızca o iş için yedeği kullanılır.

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
| Ağaç | Nanite Wind Tree, taranmış Olea europaea | Tercihli (Konya ikliminde yalnızca stüdyo ya da müşteri isterse) |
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
| Eğik kuşbakışı | Yapı yüksekliğinin 2 ile 4 katı, 20 ile 120 m | 24 ile 35 mm |
| Tam tepe | Parsele göre | 35 mm |
| Sokak, yaya gözü | 1,6 m | 35 mm |
| Ön plan çerçeveli | 1,6 m | 35 ile 50 mm |
| Detay | Değişken | 50 ile 85 mm |
| İçeriden dışarıya | 1,2 ile 1,6 m | 24 ile 35 mm |

Kurallar: tam kare sensör; 18 mm altı yok; düşey çizgiler dik (kamera eğilmez, görüntü kaydırılır; kuşbakışı ve tam tepe hariç); güneş yanda ya da arkada; kameralar `K01`, `K02` diye adlandırılır ve onaydan sonra kilitlenir; ikisi birlikte istenirse her kahraman kamera yatay ve dikey için ayrı kadrajla kurulur, dikey kare kırpılmaz. Hazır sahnede eğik kamera varsa özgün kadraj teslim edilir, düzeltilmişi seçenek olarak sunulur. Her kamera varsayılan olarak tek ışıkta alınır.

Yerleştirme: skill yapının sınırlarından ve güneş yönünden aday konumlar hesaplar, her reçete için taslak kare alır, sen seçersin. Taslaklar sahne aktarılır aktarılmaz gösterilir, kameralar Kapı 10'da kilitlenir.

**Hareket kuralları** (referans videolardan): açılış binayla yapılmaz; plan sırası geniş, orta, ayrıntı; plan süresi 3 ile 6 saniye ve tek hareket; hareket yavaştır; her planda ön plan bulunur; gezilebilir çıktıda yürüyüş gerçek insan hızındadır ve kamera yüzeylerin içinden geçmez.

## 13. Çökme koruması

- **Önleme:** ağır işlemden önce ve sonra kayıt; büyük işler parçalara bölünür; bellek kontrolü; arka plan derlemesi bitmeden yeni işe başlanmaz.
- **Kontrol noktası:** her kapı geçildiğinde sahnenin ve değişen malzeme, doku, ayar dosyalarının içerik klasörü dışında, adlandırılmış kopyası.
- **İş günlüğü:** her adım başlarken ve biterken `is-gunlugu.md` dosyasına yazılır.
- **Kurtarma:** önce oturum kesintisi ile çökme ayırt edilir. Çökmede Unreal yeniden açılır, son kayıttan açılan sahne hafif taramadan geçirilir, bozuksa son kontrol noktasına dönülür, günlükten devam edilir. Çöken adım aynı şekilde tekrarlanmaz: önce daha küçük parçalarla, sonra farklı yöntemle; üçüncü çökmede durdurulur ve bildirilir.
- **Kayıt:** tetikleyici ve çözüm hata kataloğuna girer.

## 14. Render

Ortam: Unreal'in son sürümü (her projede okunup karta yazılır), RTX 5090. Varsayılan yol Path Tracer.

| Tür | Yol | Ne için |
|---|---|---|
| Kahraman kare | Path Tracer | Durağan kareler, camlı cepheler |
| Film | Süre varsa Path Tracer, yoksa Lumen (kare sayısı ve tahmini süreyle sorulur) | Tanıtım filmi |
| Canlı | Lumen, gerçek zamanlı | Sunum modu, dijital ikiz |

**Render merdiveni:** önizleme (kadraj ve ışık onayı), deneme (son ayarlarla küçük boyut; sınırlar burada ölçülür), titreme denemesi (yalnızca film ve gezilebilir çıktı; 2 saniyelik parça), final.

Kurallar:

- Aynı sahne iki yolda da aynı görünmeli; Path Tracer karesi Lumen'in doğruluk kontrolüdür.
- Ayarlar hazır şablon olarak skill'de durur ve deneme sahnesinde ölçülerek sabitlenir; forumdan ezber alınmaz.
- Durağan Path Tracer karesinde örnekler uzamsaldır; animasyonda zamansal.
- Isınma kareleri her şablonda tanımlıdır.
- Çok büyük baskı işlerinde parçalı Lumen render yerine Path Tracer kullanılır.
- Her kare iki kopya çıkar: doğrusal EXR ve doğrudan kullanılacak görüntü; manipülasyona izin verildiyse siyah-beyaz mimari maskesi.
- Her render'ın ayarı, süresi ve sonucu proje kartına yazılır.
- Sürüm değişince deneme sahnesi yeniden render alınır.

## 15. Son işlem

Hedef: Unreal çıktısı tek başına teslim edilebilir olmalıdır. Manipülasyon yalnızca bu tutmadığında devreye girer ve tek amacı gerçekçiliği artırmaktır; tasarım değiştirilmez, öğe eklenmez.

| Basamak | Sorun | Araç | Risk |
|---|---|---|---|
| 1. Renk ve ton | Görüntü yapay ya da fazla temiz | Adobe bağlayıcısı | Yok |
| 2. Bölgesel düzeltme | Tek bölge kötü | Adobe bağlayıcısı, maskeli üretken dolgu | Düşük |
| 3. Tüm görüntü | Genel gerçeklik hissi eksik | ChatGPT, Flow, ReRender | Yüksek |

- Sorunu çözen en düşük basamak kullanılır.
- Kare sınırları geçiyorsa soru sorulmaz. Geçmiyorsa skill sorunu ve önerdiği basamağı gösterir; şıklar: önerileni uygula, başka basamak, Unreal'de düzelt, olduğu gibi teslim et.
- İkinci ve üçüncü basamakta önce kadraj kayması ölçülür, sonra bina siyah-beyaz maskeyle Unreal karesinden geri konur; renk ve ton bundan sonra ayarlanır.
- Unreal çıktısı her zaman saklanır.
- Her manipülasyon nedeniyle hata kataloğuna yazılır ve ilgili kapıya iş olarak döner.
- Başarı ölçüsü: manipülasyon gerektiren kare oranı projeden projeye düşer.

Doğrulanacak: Adobe bağlayıcısının EXR desteği, dışarıdan maske kabulü, çözünürlük sınırı ve kredi tüketimi.

## 16. Rapor

Her işin sonunda proje klasörüne yazılır. `.md` dosyası her zaman yazılır ve kaynaktır; web sayfası, görselleri içinde duran tek dosyalık yerel bir sayfadır, PDF ondan yazdırılır. Biçim proje başında sorulur; internette yayınlama yalnızca kullanıcı isterse yapılır.

Başlıklar: ne yapıldı; önce ve sonra; ölçümler ve sınırlar; varsayımlar; teknik düzeltmeler ve fizik düzeltmeleri; açık konular; öneriler.

İki sürüm: iç rapor (hepsi) ve müşteri raporu (görseller, onay bekleyen seçimler, kullanılan malzemeler, öneriler; teknik ayrıntı yok).

## 17. Kendini geliştirme

- **Proje sonu kaydı:** ne tuttu, ne tutmadı; kapılardaki "hayır" cevapları ve gerekçeleri.
- **Hata kataloğu:** belirti, neden, çözüm. Teknik kusurlar, çökmeler ve manipülasyon nedenleri buraya girer.
- **Aday profil ve reçete:** onaylanan yeni bir görünüm aday olarak kaydedilir; senin onayınla kalıcı olur.
- **Depo büyümesi:** terfi kuralıyla.
- Skill kural değişikliğini önerir, uygulamaz.

**Deneme sahnesi.** İlk gerçek müşteri işinden önce kurulur. Skill'in sayılarını ve Unreal'deki yöntemlerini ölçmek içindir; müşteri işi değildir, proje soruları sorulmaz. Ayrı ve boş bir Unreal projesinde durur, veri klasörü öteki projelerdeki gibi `tools/init_project.py` ile kurulur; kartta yalnızca yol, sürüm, şehir (Konya) ve `calisma_bicimi` doldurulur.

İçeriği: 12 × 10 m tabanlı üç katlı tek blok (taş, sıva, ahşap ve cam birer cephede), 8 × 8 m avlu, 20 m yol ve kaldırım, bir çim alan, üç katmanlı peyzaj, iki yol ve iki duvar armatürü, bir insan, bir araç; göz hizasında bir, kuşbakışı bir kıyas kamerası.

| Sıra | Ne denenir | Sonuç nereye yazılır |
|---|---|---|
| 1 | Bağlantı: sahne okuma, nesne ekleme ve geri alma, kare alma, kaydetme, sahne dökümü | `recipes/render.md`, "Kare alma" |
| 2 | Muayene ışığı: gri ve beyaz yüzeyin değeri | `gates/04-malzeme.md`, "Muayene ışığı" |
| 3 | Işık durumunu saklama ve geri çağırma | `gates/07-dogal-isik.md` |
| 4 | Zorunlu ürünler, sonra tercihliler, iki render yolunda | `depot/urunler.md` |
| 5 | Hava profilleri; önce berrak ikindi ve akşam blue hour | `profiles/hava-profilleri.md` |
| 6 | Render şablonları: süre, gürültü, deneme ile final farkı; EXR ile PNG'yi tek render'dan alma, EXR'den iki ton, maske geçişi, görüntüleme ayarları, ısınma sayısı | `recipes/render.md`, "Ölçüm kayıtları" |
| 7 | Titreme tabanı ve kare farkının nasıl ölçüleceği | `recipes/render.md`, "Titreme tabanı" |
| 8 | Kontrol noktasına dönüş, Unreal'in yeniden açılması | `policies/cokme-korumasi.md` |
| 9 | Küçük bir gezinti ve paketleme | `gates/12-performans.md` |
| 10 | Gündüz sıcak pencere için iki küçük kare (yanan ve yanmayan) | Kullanıcının kararı, sonra `gates/08-yapay-isik.md` |

İlk müşteri işine başlamak için en az 2. ve 3. sıra, gökyüzü ürünü ve iki hava profili ölçülmüş olmalıdır. Unreal sürümü, zorunlu bir ürünün sürümü ya da bir render kuralı değişince ilgili satırlar yinelenir. Burada yazılan ve işe yarayan ölçüm kodu `tools/` klasörüne eklenmek üzere önerilir.

## 18. Dosya yerleşimi

**Skill reposu** (`Adil-Efe/unreal-reality`, özel):

```
SKILL.md                 çekirdek: akış ve yönlendirme (kısa)
flow/                    giriş kapısı, soru akışı, beş yolun dosyaları
policies/                ölçüm ve onay, sadakat, tam otomatik, son işlem, çökme koruması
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

**Proje klasörü** (her Unreal projesinin yanında): proje kartı, varsayım defteri, envanter, iş günlüğü (kontrol noktalarının listesi de buradadır), müşteri referansları, kıyas görselleri, render'lar, raporlar ve teslim klasörü.

## 19. Kurulum sırası

1. Yazıldı: çekirdek, soru akışı, kart, politikalar, on beş kapı, ölçüm betikleri, tarifler, rapor şablonları.
2. Sırada: genel klasöre kurulum (bölüm 20).
3. Deneme sahnesi (bölüm 17).
4. Gerçek bir projede uçtan uca deneme; geçici sınırların yeni fotoğraflarla kesinleştirilmesi.
5. İç mekân.

## 20. Kurulum, güncelleme ve yedek

**Kurulum: genel (tek kopya).** Skill, kullanıcının genel skill klasörüne repo klonu olarak kurulur ve her projede kullanılabilir:

```
git clone https://github.com/Adil-Efe/unreal-reality.git "$HOME/.claude/skills/unreal-reality"
```

- Kurulumdan sonra yeni bir oturumda üç cümle denenir ve üçünde de bu skill'in açıldığına bakılır: "projeyi Unreal'e aktar", "Unreal'den render al", "bu render'ı gerçekçi yap".
- Gerekenler: Python 3, `numpy` ve `Pillow` (`recipes/render.md`, "Gerekenler").
- Güncelleme: önce o bilgisayardaki değişiklik kaydedilir, sonra klasörde `git pull`. Skill üzerindeki değişiklik yalnızca bu klondan gönderilir; ikinci bir çalışma kopyası tutulmaz. Çakışma çıkarsa skill kendi başına çözmez, sorar.
- Her kayıttan önce `python "<skill>/tools/self_check.py"` çalıştırılır; dosyaların birbirini tuttuğunu denetler.
- Başka bir bilgisayara kurulum aynı komuttur (GitHub hesabının repoya erişimi olmalı).

**Projeye kurulum yapılmaz.** Unreal projesinin klasörüne skill kopyalanmaz; oraya yalnızca o projenin verisi yazılır (`unreal-reality/` alt klasörü: proje kartı, varsayım defteri, iş günlüğü, müşteri referansları, raporlar). Gerekçe: her projede ayrı skill kopyası, depo ve hata kataloğunun projeler arasında ayrışmasına yol açar.

**Yedek: üç katman.**

1. GitHub (özel repo): asıl yedek; onaylanan her değişiklik gönderilir.
2. Sürüm etiketi: her onaylı aşamada etiket atılır (`plan-v1`, sonra `v0.1` ...); istenen sürüme dönülebilir.
3. Yerel paket: etiket atıldığında repo tek dosya halinde (`git bundle`) Masaüstü'ndeki `unreal-reality-yedek` klasörüne yazılır. İnternet ya da GitHub olmadan `git clone <paket>` ile geri yüklenir. Son iki paket saklanır; eskiler listelenir, silme kararı kullanıcınındır.

Proje verisi (kart, defterler, raporlar) skill reposuna girmez (kütüphaneye onayla eklenen kareler dışında); Unreal projesiyle birlikte yedeklenir. Teslimde kart, defter, günlük ve raporların yedeğinin nereye alındığı kullanıcıya sorulur. Skill tablolarında proje adı değil iç kod geçer.

## 21. Açık konular

1. **Gündüz sıcak pencere:** gerçekçi ayarda pencereler dolu ama gün ışığıyla mı görünsün? Kullanıcı iki küçük kareye bakıp karar verecek; o zamana kadar `gates/08-yapay-isik.md` içindeki kural geçerlidir.
2. Unreal'de hiçbir şey denenmedi: render ayarları, ışık durumlarını saklama, kare alma, çökmeden sonra yeniden açma, uygulama paketleme (deneme sahnesi).
3. Stüdyonun vereceği ek zorunlu ürünler; yakın plan ağaç, insan, araç, dış mekân eşyası, armatür ve ışık dosyası paketleri.
4. Az örnekli ya da örneksiz sınırlar: kapalı, sis, blue hour, golden hour, gece, kar.
5. Eksik referanslar: gerçek golden hour ve gecede bina, kar, modern malzeme yakın çekimleri, dış mekân filmi.
6. Adobe bağlayıcısı denemesi (ertelendi; denenmeden tam otomatikte kullanılmaz).
7. ChatGPT ve Google Flow hesaplarının planı ve eğitim ayarı.
8. Konya için uygun bitki türü listesi ve şehir görünümü.
9. Korkuluk ve ticari kat yüksekliği sınırlarının yönetmelikle doğrulanması.
10. `fine-uretim` skill'inin tanıtım cümlesi Unreal işini hâlâ kendine çağırıyor; düzeltmesi ayrıca onay bekliyor.
11. Kasım 2026 projesinde bulunan çim, bitki ve su çözümlerinin kataloğa işlenmesi: kullanım izni bekleniyor.
12. İç mekân profilleri (dış mekândan sonra).

## 22. 26 Aralık 2026 kararları

Genel denetimden sonra onaylanan kural değişiklikleri:

| Konu | Karar |
|---|---|
| Tam otomatikte listede olmayan malzeme | Aynı türden en yakın kaliteli Poliigon malzemesi giydirilir, dönüşte onaya gelir |
| Tam otomatikte takılan iş | Geçenler bitirilir, takılan taslak olarak sürer |
| Satın alma | Her zaman kullanıcıyı bekler; baştaki bütçe sorusu kalktı |
| Ölçümün dış sınırı | Yüzde 15 pay eklendi; az örnekli ışıkta uyarıya dönüşür |
| Sunum ayarının gündüz doygunluğu | İç tavan 0,40 |
| Ultra Dynamic Sky | Yeni sahnede zorunlu, hazır sahnedeki sistem korunur |
| Zorunlu ürün render'da bozuk çıkarsa | Önce ayarı düzeltilir, sonra sorulur; tam otomatikte yalnızca o iş için benzeri |
| Şehir sorusu | "Proje hangi şehirde?" |
| Zor bölge | Onaydan sonra önce Fab'da hazır model, yoksa Blender |
| `fine-uretim` ile sınır | Unreal sahnesi işi yalnızca bu skill'indir |

Onaylanan varsayılanlar (teslim ölçüsü, kamera başına tek ışık, mevsim tarihleri, peyzaj yaşı, filmin sessiz teslimi ve ötekiler) ilgili dosyalarında yazar.
