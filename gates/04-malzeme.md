# Kapı 4: Malzeme

**Katman:** yüzey. **Soru:** yüzeyler yakından bakınca gerçek mi?

Bu kapı iki parçadır: önce **doku kalitesi** (sahneye ne girebilir), sonra **giydirme** (nasıl uygulanır). Malzeme, güzel ışıkta değil **nötr muayene ışığında** yargılanır: nötr ışıkta kötü görünen malzeme golden hour'da da kötüdür, yalnızca gizlenir.

## Giriş koşulu

Kapı 2'nin onaylı envanteri var (tam otomatikte öneri hali yeter). Kapı 3 geçildi. İşe başlamadan muayene noktalarını kur, "önce" karelerini al ("Referans kıyası").

## Bölüm A: doku kalitesi

**Kural: eşiği geçmeyen doku sahneye girmez.** Denetim doku içeri alınırken yapılır.

### Kaynak sırası

1. Depodaki ürünler: önce zorunlu, sonra tercihli
2. Poliigon
3. Fab
4. Kendi üretim (`policies/sadakat.md`, "Zor görev")

İnternetten bulunmuş görsel ve müşterinin dosyasından gelen eşik altı doku kullanılmaz; bunlar yalnızca "hangi malzeme isteniyor" bilgisini verir.

### Seçim ve indirme

Ürün Kapı 2'de seçildi, yeniden sorulmaz: 2. adımdan başla. Yerine başka ürün gerekirse 1. adımdan:

1. **Ara:** aynı tür, aynı modül ölçüsü (tuğla, karo, tahta eni), en yakın renk.
2. **Ürün sayfasını oku:** çözünürlük ve dokunun kapladığı gerçek genişlik. Çözünürlük ÷ genişlik keskinlik eşiğinin altındaysa ya da genişlik yazmıyorsa sıradaki adaya geç.
3. **İndir:** tarayıcıdan; kullanıcıdan yalnızca giriş yapmasını iste. Yakın plan için en az 4K, 2 metreden geniş alan kaplayan dokularda 8K seç.
4. **Klasöre koy:** `<veri>/dokular/<envanter kodu>/`, bir klasörde tek malzeme.
5. **Denetle,** geçerse Unreal'e al ve teknik ayarını yap ("Otomatik kontrol" tablosu). Normal haritasının yönünü ürün sayfasından oku; Poliigon'da yeşil kanal Unreal'de çevrilir (Poliigon yardım sayfası; denenmedi).

### Denetim

Her doku seti için:

```
python "<skill>/tools/check_texture.py" "<doku seti klasörü>" --genislik-m <gerçek genişlik> --plan yakin|orta|uzak [--gereken <px/m>] [--harita renk="<dosya>"]
```

Genişlik metredir, ondalık noktayla (`2.5`); `--plan` envanterdeki önem sınıfıdır, `--gereken` keskinlik hesabından gelir. Betik şunları denetler: yoğunluk, harita seti ve içeriği, boyut uyumu, netlik, fizik aralığı, dikiş, biçim.

- **KALDI** çıkan doku girmez. Sırayla: aynı ürünün daha yüksek çözünürlüğü, Kapı 2'deki sıradaki aday, sıradaki kaynak. Değişen ürünü envantere yaz, kapı özetinde bildir; yeniden sorma.
- **ÖLÇÜLEMEDİ** ret değildir. Betik tanımadığı dosyayı adıyla yazar: bak, `--harita` ile elle eşle, emin değilsen sor.
- **UYARI** (dikiş, kayıplı biçim, boyut farkı, boş ya da benzemeyen harita, netlik, çok koyu ya da fazla açık renk) girebilir ama muayenede o noktaya özellikle bak. Betik düzeltme yazdıysa malzemede yap: beyazı kıs, parlaklık (gloss) haritasını ters çevir.
- **Betiğin ölçemediğine gözle bak.** Gömülü gölge ve parlama: muayene karesinde. Büyütülmüş doku: yakın sınıfta renk haritasının ortasından gerçek boyutta bir parça aç, ayrıntı gerçekten var mı bak. Dikiş uyarısı (kenarı derze denk gelen kusursuz tuğlada da çıkar): dokuyu 2 × 2 dizip birleşime bak.

### Keskinlik eşiği

Taban önem sınıfından gelir: yakın 2000, orta 1000, uzak 500 piksel/metre; eşik bunun altına inmez. Karttaki kameralar belliyse gerekeni de hesapla:

**gereken piksel/metre = çıktı genişliği × odak ÷ (sensör genişliği × uzaklık)**

- Çıktı genişliği karenin yatay pikselidir (uzun kenarı 3840 olan dikey 4:5 karede 3072). Uzaklık metredir, yüzeyin en yakın yerine.
- Sensör genişliği yatay karede 36 mm, dikey 4:5'te 24 mm, 9:16'da 20,25 mm.
- Yüzey birden çok karede görünüyorsa en yüksek sonucu `--gereken` ile ver.

Örnek: 3840 piksel genişlik, 35 mm odak, 36 mm sensör, 10 m uzaklık: 3840 × 35 ÷ (36 × 10) = 373 piksel/metre; orta sınıfta eşik 1000'de kalır. 1,5 m'den 85 mm ile çekilen detay karesinde hesap 6044 verir: `--gereken 6044`.

### Mevcut sahnedeki doku

Çözünürlüğü, sıkıştırmayı, bağlı haritaları ve döşeme ölçeğini Unreal'den oku; yoğunluğu (çözünürlük ÷ bir döşemenin gerçek genişliği) aynı eşikle karşılaştır. Yalnızca renk haritasını geçici klasöre aktarıp betikle denetle; "harita seti" satırı burada sayılmaz. Okunamayan bilgi ÖLÇÜLEMEDİ yazılır.

## Bölüm B: giydirme

1. **Ana malzeme yapısını kullan.** Az sayıda ana malzeme, çok sayıda türev; her yüzeye ayrı malzeme yaratma. Dört aile vardır: opak, cam, bitki, su. Eskitme, ıslaklık ve kar ana malzemede katmandır; sahnenin tamamı üç sabit adlı ayarla yönetilir: `EskitmeSeviyesi`, `Islaklik`, `Kar` (Kapı 5 ve hava profilleri kullanır).
   - **Islaklık:** pürüzlülük düşer, gözenekli yüzey koyulaşır, birikinti yatay ve aynadır.
   - **Aktarılan malzemeden geçiş:** tür ve renk korunursa sadakat ihlali değildir. Geri alma, envanterin "Malzeme (eski)" sütunundan yapılır.
   - **Hazır ürünün (yol, çim) kendi malzemesine dokunma:** ıslaklığı ve karı ürünün kendi ayarıyla ver, ayarı yoksa rapora yaz.
   - **İlk projede kurulan yapı** şablon varlık olarak saklanır; yeri `depot/urunler.md` içindeki AM-01 satırına yazılır (tam otomatikte "Skill için öneriler" bölümüne). İşe başlarken o satıra bak: yer yazıyorsa yapıyı oradan al.
2. **Gerçek ölçüyle döşe.** Döşeme, nesnenin ölçeğine göre değil dünya ölçüsüne göre yapılır; böylece aynı tuğla her duvarda aynı boyda görünür. Bilinen modüller: tuğla yaklaşık 19 × 5 cm (derz 1 cm), karo ve kaplama boyutu envanterdeki ürün kaydından.
3. **Yön ve hizalama.** Ahşap lifi, derz ve karo çizgileri mimari çizgilerle hizalı; köşede kesintisiz döner.
4. **Tekrarı kır.** Geniş yüzeyde desen tekrarı görünüyorsa sırayla: daha geniş alan kaplayan doku, varyasyon katmanı (büyük ölçekli renk ve pürüzlülük farkı), eskitme (Kapı 5).
5. **Fizik değerleri.** Taban rengi fiziksel aralıkta: en koyu yüzey bile tam siyah, en açık yüzey bile saf beyaz değildir. Beyaz boya ve sıva için taban rengi en fazla doğrusal 0,8 (8 bit renkte 231; Path Tracer'da üstü ayrıca render'ı yavaşlatır); metaller muaftır. Metal yalnızca gerçekten metal olan yüzeylerde; ara değer kullanılmaz.
6. **Cam.** Gerçek kalınlık ve hafif renk; tam şeffaf ya da tam ayna değil. Arkasına bu kapıda sığ bir hacim ve perde düzlemi kur (`UR_Yasam`); boş, kara cam bırakma. Kapı 8 bunu aydınlatır, Kapı 9 yalnızca çeşitlendirir.
7. **Kenarlar.** Gerçekte hiçbir kenar jilet gibi keskin değildir; yakın plandaki köşelerde hafif pah ya da kenar yumuşatması.

Kilitli malzeme ve renk değişmez: yalnızca aynı malzemenin kaliteli karşılığı uygulanır. Fiziksel olarak imkânsız değer düzeltilirken tasarım niyeti korunur ve `fizik-duzeltmesi` olarak yazılır.

## Otomatik kontrol

| Kontrol | Geçme koşulu |
|---|---|
| Atama | Malzemesiz ya da varsayılan malzemeli yüzey yok |
| Envanter uyumu | Sahnedeki her malzeme `envanter.md` listesinde ve durumu uygulanmış |
| Doku kalitesi | Sahnedeki her doku seti Bölüm A denetimini geçmiş (kayıt envanterde) |
| Yoğunluk | Yakın ve orta sınıftaki yüzeylerde ekrandaki doku yoğunluğu keskinlik eşiğinin üstünde |
| Teknik ayar | Normal haritasının yönü kaynağına uygun (ters yöndeyse yeşil kanal çevrilmiş); pürüzlülük, metal, çevre gölgesi ve yükseklik haritalarında renk uzayı düzeltmesi kapalı |
| Döşeme ölçeği | Aynı malzeme tüm yüzeylerde aynı gerçek boyda |
| Değer aralığı | Hiçbir malzemenin taban rengi tam siyah ya da doğrusal 0,8 (8 bit renkte 231) üstü değil (metaller, camlar ve ışık yayan yüzeyler hariç) |
| Kilitli renk | Adı konmuş renkler referansla aynı (fizik düzeltmesi dışında) |

Adayı bulunamayıp bekleyen malzemenin yüzeyleri ilk iki satırda sayılmaz, kapı özetinde listelenir.

## Muayene ışığı

Nötr ışık her projede aynıdır: `UR_Muayene`. Işık durumları gibi ön ayar olarak saklanır, çağrılır (Kapı 7).

| Öğe | Tanım |
|---|---|
| Gökyüzü ışığı | Tek, düz, beyaz; şiddeti sabit |
| Kapalı olanlar | Güneş, sis, bulut, renk düzeltmesi |
| Pozlama | Elle, sabit |
| Gri kart | Her karede, yüzeyle aynı ışıkta |
| Kamera | Yüzeye dik; yakın çekim 1,5 m, orta çekim 10 m |
| Yandan ışık | Beyaz, yüzeyi sıyırır, açısı sabit; yalnızca yandan ışıklı karede açık |

Şiddet, pozlama ve açı denenmedi: ilk kullanımda seç (gri kart orta gri çıksın, beyaz yüzey patlamasın), kullanıcı onaylayınca bu tabloya yaz, sonra değiştirme. Mevcut sahnede denetim sırasında bu ışık yalnızca `UR_Denetim_<tarih>` kopyasında kurulur; düzeltmede özgün seviyede çağrılır, sonra eski ışığa dönülür (`policies/sadakat.md`, "Mevcut sahne").

## Referans kıyası

**Muayene noktaları:** her ana malzemenin önüne bir yakın, bir orta çekim kamerası kur; `UR_Kamera` katmanında envanter koduyla sakla, yerini değiştirme. İşten önce ve sonra, muayene ışığında aynı üç deneme karesini al (`recipes/render.md`, "Kare alma"):

| Kare | Nasıl yargılanır |
|---|---|
| Yakın çekim (`-yakin-`) | Ölçülmez; `references/real/materials-extra/` içindeki aynı tür malzemeyle gözle kıyaslanır |
| Yandan ışıklı yakın çekim (`-yandan-`) | Gözle: derzler çukur mu? Kabarık duruyorsa normal haritasının yönü terstir |
| Orta çekim (`-orta-`) | Yalnızca bu kare ölçülür: doygunluk dış üst sınırın, patlayan alan kendi sınırının üstünde değil. Kontrast ve alt sınırlar yargılanmaz |

```
python "<skill>/tools/measure_frame.py" "<veri>/kiyas/04-<envanter kodu>-orta-sonra.png" --aile kapali --olcu ust
```

Malzemenin göründüğü kıyas kameralarından da önce/sonra al (ölçülmez). `references/craft/materials/` örneklerini ve varsa müşteri referansını sohbette ayrıca göster.

## Soru

Malzeme başına değil, grup halinde göster (cephe, zemin, doğrama, çatı). "Malzemeler istediğiniz gerçeklik seviyesine ulaştı mı?" (Evet · Hayır, şurası · Kısmen, devam et ama not al).

## Kayıt

- Kullanılan her doku envanter satırına: kaynak ve ürün kimliği, çözünürlük, gerçek ölçü, denetim sonucu.
- Onaylanan eşleşme `depot/ceviri-tablosu.md` dosyasına yazılır, bir daha sorulmaz; onaylanmayan yazılmaz.
- "eksik" durumundan seçilen her malzeme varsayım defterinde `yorum` olarak; onaylanınca kilitlenir.
- Onaylanan ürün depoda "kullanıldı, onaylandı" diye `proje_kodu` ile işaretlenir (terfi kuralı).
- Reddedilen doku ve nedeni envanterin Denetim sütununa.
- Rapor: `raporlar/04-malzeme-<tarih>.md`; kaç doku girdi, kaçı reddedildi, neyle değiştirildi.

## Sık hatalar

- Döşeme ölçeğini göz kararı ayarlamak: tuğla ya da karo gerçek boyundan büyük görünür, yapı maket gibi durur.
- Saf beyaz sıva: parlak ışıkta patlar, ayrıntı kaybolur.
- Her yüzeyde aynı pürüzlülük: gerçek yüzeylerde parlaklık yer yer değişir.
- Malzemeyi son ışıkta değerlendirmek: sorun ışıkta aranır, oysa malzemededir.
