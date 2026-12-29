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

`<veri>/varsayim-defteri.md`. Her yorum, serbest seçim ve düzeltme tek satırdır: ne, nerede, önceki hali, neden, hangi kaynaktan, kararı kim verdi, durumu. Tam otomatikte verilen karar da kendi türüyle yazılır; "Kararı veren" sütununa `otomatik` girer.

- Yorumlanan seçimleri **stüdyo** onaylar; müşteriye toplu olarak raporla sunulur. Her seçim için müşteriye dönülmez.
- Onaylanan satırın durumu `onaylandi` olur ve o öğe kilitli sınıfa geçer.
- Reddedilen satır silinmez; `reddedildi` olarak kalır ki aynı öneri yeniden yapılmasın.

## İyileştirme yerinde yapılmaz

Estetik gerekçeyle bir yeri değiştirmek kilitli öğeye dokunmak demektir. Yol:

1. Hedef görsel üret ("Zor görev" bölümü).
2. Onay al.
3. Yeni hali **ayrı katmanda ya da alt seviyede** kur. Eskisini silme, gizle ("Gizleme" bölümü).
4. Aynı kameralardan önce/sonra kıyası yap.
5. Onaylanan yeni hal kilitli sınıfa geçer; eski hal `UR_Arsiv` katmanında ve kontrol noktasında kalır.

Referansı olmayan projelerde onaylanan hedef görsel ve yazılı tarif referans sayılır; aynı kurallar işler.

**Kapsam kilidi:** bir bölgeyi değiştirirken yalnızca o bölgeye dokun. Başlamadan önce neye dokunacağını listele; bitince aynı kameralardan çevresini de kıyasla. Listede olmayan bir şey değiştiyse geri al.

## Gizleme

Gizlenen nesne `UR_Arsiv` katmanına alınır ve hem editörde hem oyunda ve render'da kapatılır; yalnızca editörde kapatmak yetmez. Sonra aynı kameradan bak: nesne görünmemeli, gölge düşürmemeli, ışık vermemeli; gezilebilir çıktıda çarpışma da bırakmamalı. Süren etki varsa onu ayrıca kapat.

## Zor görev

Şu durumlarda önce hedef görsel üretilip onaylatılır, sahnedeki iş ondan sonra başlar:

- Öğenin depoda karşılığı yok (özel cephe paneli, heykel, özel korkuluk).
- Yapıda ya da parselde bir bölgenin referansı yok (serbest sınıftaki öğeler buraya girmez).
- Kilitli bir öğe için iyileştirme isteniyor (yukarıdaki yol).
- Aynı konuda ikinci "hayır" geldi (`policies/olcum-ve-onay.md` bölüm 5).

1. **Girdi:** bölgenin sahneden alınmış karesi ve varsa referansı; kare yoksa kullanıcının onayladığı yazılı tarif.
2. **İzin:** kare yalnızca kartta izin verilen servise yüklenir (`policies/son-islem.md`, "Dış servise yükleme"). İzin yoksa kare yüklenmez; görsel onaylı tariften, yalnızca yazıyla üretilir, isteme proje ve müşteri adı yazılmaz.
3. **Üretim:** Google Flow; kullanıcı isterse GPT Image. Her turda üç seçenek üret, numaralı tek levhada göster (`tools/compare_sheet.py`, `--levha`). Kilitli olanı isteme yaz: kadraj, ölçü ve çevredeki malzemeler aynı kalır.
4. **Sınır:** en çok iki tur. Tutmazsa dur ve sor: "Hedef görsel tutmadı, nasıl ilerleyelim?" (Tarifi değiştirelim · Örnek görsel vereceğim · Bugünkü haliyle kalsın)
5. **Kayıt:** görseller `<veri>/referanslar/hedef/` altında durur; onaylanan, kartın Referans tablosuna yazılır ve kilitli sınıfa girer.
6. **Model:** önce Fab'da hazır model ara, yoksa Blender'da kur. İkisi de Kapı 1'in ölçü ve Kapı 4'ün doku denetiminden geçer; ücretli model fiyatıyla onaya gelir.

Tam otomatikte hedef görsel üretilir ve onay bekler; asıl sahneye uygulanmaz. Yükleme izni yoksa kalem bekler.

## İyileştirme önerisi

Bir şeyin daha iyi olabileceğini görürsen **öner, uygulama.** Raporun "öneriler" başlığına yaz. Kullanıcı isterse yukarıdaki yoldan geçer.

## Mevcut sahne

Mevcut bir Unreal sahnesinde çalışırken (B, C ve E yolları) referans dosyası (Max, çizim, plan) olmayabilir. O zaman **sahnenin denetim öncesi hali referans olur** ve karta `referans_durumu: sahne-referans` yazılır.

| Öğe | Sınıf |
|---|---|
| Yapının geometrisi, konumu, ölçüleri | Kilitli |
| Her yüzeydeki malzemenin türü ve rengi | Kilitli. Aynı malzemenin kaliteli dokusuyla değiştirmek serbesttir; başka malzemeye ya da başka renge geçmek sorulur |
| Yüzeyin pürüz, parlama, kabartma ve kontrast ayarı (E yolu) | Serbest; türev malzemede yapılır, ana renk ölçülerek korunur. Bitki yeşili ayrıca sorulur |
| Sahnedeki kameralar | Kadrajı kilitli; özgün kamera değiştirilmez, düzeltme kopya kamerada yapılır (aşağıda) |
| Peyzajın yerleşimi | Kilitli; tür ve yoğunluk yorumlanan |
| Gökyüzü sistemi ve zemin bitkisi ürünü | Korunur, ayarları serbesttir. Zorunlu ürüne (örneğin Ultra Dynamic Sky) geçiş emeği büyük, ayrı bir iştir ve her zaman sorulur; tam otomatikte bekler |
| Işık, atmosfer, eskitme, yaşam izleri, parsel dışı çevre | Serbest; ama mevcut hali silinmez, gizlenir |

Kurallar:

- Hangi yol seçilirse seçilsin, işe başlarken sahnede kaydedilmemiş değişiklik var mı bak. Varsa bir kez sor: "Sahnenizde kaydedilmemiş değişiklik var, ne yapalım?" (Kaydedip başlayalım · Bekleyelim, önce ben bakacağım). Tam otomatikte kaydetme, özgün sahneye dokunma, özete yaz.
- Ardından kontrol noktası alınır: `KN-00-denetim-oncesi-<tarih>-<saat>`. "Sahnenin o günkü hali" budur; yapının ilk hali de aynı anda kaydedilir ("Doğrulama", madde 4).
- Denetimde muayene ışığı ve denemeler yalnızca `UR_Denetim_<tarih>` adlı geçici seviye kopyasında yapılır. Onaylanan düzeltmeler başlayınca, `UR_Isik_mevcut` saklandıktan sonra, muayene ışığı özgün seviyede ön ayar olarak çağrılabilir; kareden sonra eski ışığa dönülür.
- Sahnedeki mevcut nesnelerin taşınması gerekmez: yapı gövdesi, cephe, doğrama ve korkuluk `REF_Mimari`, gerisi `REF_Diger` sayılır. Mimari nesnelerin listesi işin başında bir kez onaylatılır (`flow/analiz.md`, "1. Oku"). Skill'in eklediği her şey yine `UR_` katmanlarına gider.
- **Kamera düzeltmesi** (düşey çizgi, pozlama) `UR_Kamera` altındaki kopyada yapılır ve sorulur; "Hızlı" derinlikte o seçim onaydır (`flow/render-yolu.md`, "2. Derinlik"). Eğik kamerada iki kare de alınır: özgün kadraj teslim edilir, düzeltilmişi yanında seçenek olarak sunulur (tam otomatikte dönüş özetinde). Düzeltilmiş kopya kendi satırında `E` ekli kod alır (`K02E`); pakete hangisinin gireceği Kapı 13'teki deneme karesinde sorulur. Düşey çizgi kontrolü bu kamerada kapıyı kapatmaz.
- Her değişiklik yapılacaklar listesinde onaylanmış bir satıra dayanır; "Hızlı" derinlikte listenin yerini o seçim tutar. Listede olmayan iş yapılmaz. Tam otomatikte kritik olan ve kilitliye dokunmayan satırlar onaylı sayılır.
- Sahnede açıkça hatalı olan şey (ölçek hatası, ters yüzey) "kilitli" diye korunmaz: bulgu olarak raporlanır, düzeltme sorulur.
- Referans dosyası sonradan gelirse `referans_durumu: dosya-var` olur ve Kapı 1'in sadakat kontrolleri çalıştırılır.

## Gerçekçilik ile sadakat çatışırsa

**Tasarım niyeti korunur, fizik düzeltilir.** Referans fiziksel olarak mümkün olmayan bir şey içeriyorsa (saf beyaz cephe, ayna gibi cam, gölgesiz bitki) niyeti koru, değeri gerçek aralığa çek. Beyaz cephe beyaz kalır ama değeri gerçek boyanın aralığına iner.

Bu düzeltmeler varsayım sayılmaz, onay beklemez; varsayım defterine `fizik-duzeltmesi` olarak yazılır ve raporda ayrı başlıkta bildirilir.

## Teknik düzeltme sınırı

Kusur gidermek için (çakışan yüzey, havada kalan nesne) kilitli bir öğeyi kaydırman gerekirse:

- **1 cm'nin altı:** otomatik yap, `teknik-duzeltme` olarak yaz.
- **1 cm ve üstü:** tasarımı değiştirir sayılır; sor.

Kayma, yapının ilk haline göre **toplam** ölçülür (`<veri>/ref-dokum.json`): art arda küçük kaydırmalar 1 cm'yi bulursa sorulur.

## Doğrulama

"Doğru duruyor" demek yetmez; dört somut kontrol yapılır (Kapı 1'de ve kilitli bir öğeye dokunan her işten sonra):

1. **Köşe ölçümü:** planda yeri bilinen en az dört yapı köşesini sahnedeki yerleriyle ölç; komut ve tolerans Kapı 1'dedir (`gates/01-aktarim.md`). Tolerans dışında köşe varsa geçmez. Planın üstten bindirme görseli yalnızca gözle bakmak içindir, puanı karar vermez.
2. **Sayım:** kat, pencere, kapı ve blok sayılarını referansla karşılaştır.
3. **Kamera eşleme:** müşterinin elinde eski bir render varsa aynı açıdan kare al, yan yana koy ve gözle karşılaştır.
4. **Yapının ilk hali:** `REF_` nesnelerinin adı, konumu, dönüşü, ölçeği ve sınır kutusu `<veri>/ref-dokum.json` dosyasında durur; Kapı 1'de, mevcut sahnede ilk kontrol noktasıyla birlikte yazılır. Bu nesnelere toplu işlem yapan her adımdan sonra ve Kapı 15'te sahneyle karşılaştır. Her farkın varsayım defterinde karşılığı olmalı (malzeme değişikliğinin `envanter.md` içinde); yoksa geri al ve bildir.

## Render sonrası

Sadakat son görüntüde de geçerlidir: manipülasyondan sonra yapı Unreal karesinden geri konur ve aynı kaldığı ölçülür (`policies/son-islem.md`, "Binayı geri koyma").
