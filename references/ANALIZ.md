# Referans analizi

İlk analiz: 2026-12-25, 20 pano, 192 görsel.

Sayılar `tools/analyze_references.py` ile ölçüldü, nitel notlar görsellere bakılarak yazıldı. Renk sıcaklığı görselin ortalama renginden hesaplanan kaba bir göstergedir: ışık kaynağının değil, görselin genel tonunun sıcaklığını verir.

## Genel bulgular (Pinterest panoları)

1. **Görsellerin çoğu gerçek fotoğraf değil.** Büyük kısmı yapay zekâ üretimi ya da ağır işlenmiş (bazılarında "ArchiVinci AI", "4K" gibi filigranlar var). Hava ve duygu hedefi olarak değerliler, ama "gerçek hayatla kıyas" ölçüsü olarak kullanılamazlar: doygunluk ve kontrast gerçeğin üzerinde.
2. **Saat panoları birbirinden ayrışmıyor.** Mid Morning, Noon, Afternoon, Golden Hour ve Sunset panolarının neredeyse tamamı ufka yakın turuncu güneş gösteriyor. Ölçüm de bunu doğruluyor: Noon panosu 4550 K, Afternoon 3100 K; gerçek öğle ışığı 5500 ile 6500 K arasındadır. Yüksek güneşli gerçek bir gündüz referansı yok.
3. **Hava panolarında bina yok.** Manzara, deniz, orman ve iç mekân ağırlıklı. Bir cephenin o ışıkta nasıl göründüğünü gösteren görseller yalnızca `craft/` altında.
4. **Tamamı dikey format** (ortalama en-boy 0,56 ile 0,67). Kadraj dersleri dikey ve sosyal medya çıktısı için geçerli; yatay render kadrajı için ayrı referans gerekir.
5. **En güçlü panolar:** Lighting, Materials, Architecture Photos, Rainy ve Konya City.

## Ölçüm özeti: Pinterest panoları (ortancalar)

| Pano | Görsel | Ortalama parlaklık | Kontrast aralığı (stop) | Doygunluk | Renk sıcaklığı (K) |
|---|---|---|---|---|---|
| mid-morning | 6 | 0,26 | 5,7 | 0,55 | 3960 |
| noon | 6 | 0,26 | 6,6 | 0,36 | 4550 |
| afternoon | 7 | 0,17 | 5,5 | 0,47 | 3090 |
| golden-hour | 6 | 0,20 | 5,9 | 0,71 | 2310 |
| sunset | 6 | 0,13 | 6,1 | 0,59 | 2800 |
| blue-hour | 5 | 0,09 | 7,0 | 0,74 | çok soğuk (ölçek dışı) |
| night | 7 | 0,06 | 5,7 | 0,55 | 3930 |
| sky | 8 | 0,17 | 4,1 | 0,41 | 4330 |
| foggy | 3 | 0,15 | 4,9 | 0,24 | 6970 |
| rainy | 7 | 0,08 | 6,9 | 0,40 | 5190 |
| snowy | 5 | 0,16 | 4,7 | 0,27 | 6760 |
| spring | 8 | 0,24 | 5,7 | 0,45 | 4700 |
| summer | 6 | 0,22 | 5,9 | 0,45 | 4260 |
| autumn | 6 | 0,15 | 6,7 | 0,57 | 3720 |
| winter | 7 | 0,27 | 5,5 | 0,27 | 6880 |
| konya-city | 4 | 0,25 | 4,4 | 0,22 | 6590 |
| architecture-photos | 27 | 0,24 | 6,2 | 0,34 | 5630 |
| landscape | 12 | 0,18 | 6,0 | 0,39 | 5160 |
| lighting | 19 | 0,09 | 6,5 | 0,51 | 3420 |
| materials | 37 | 0,22 | 5,5 | 0,29 | 5420 |

Okuma notu: gerçek fotoğrafa en yakın panolar (Konya City, Materials, Architecture Photos) 0,22 ile 0,34 doygunlukta. Golden Hour ve Blue Hour 0,70 üzerinde; bu değer Unreal'de hedef alınırsa görüntü yapay durur.

## Pinterest pano notları

### Saat ekseni

- **mid-morning:** Aslında gün doğumu. Öğreten şey: ağaç arasından süzülen ışık huzmeleri ve hafif sabah pusu. Kuşluk saatinin berrak ışığını göstermiyor.
- **noon:** Öğle değil; alçak güneşli akşamüstü. Tek gerçek gündüz görseli `noon-06` (açık gökyüzü, çayır). Öğle profili için kullanılamaz.
- **afternoon:** Gün batımı. Değerli tek ders: `afternoon-02` ve `afternoon-06`'daki duvara düşen yaprak gölgeleri. Bu "gölge deseni" cepheyi canlandırmak için profillere alınmalı.
- **golden-hour:** Çok doygun, tek renkli turuncu. `golden-hour-03` (bulut arasından huzme, altın çayır) en gerçekçi olanı. Ders: güneş kadrajda ise ön plan siluete düşer; binayı göstermek için güneş yanda ya da arkada olmalı.
- **sunset:** Gökyüzü hedefi olarak iyi: ufukta turuncu, yukarıda mor ve lacivert geçiş, alttan aydınlanan bulut.
- **blue-hour:** Derin, tek renkli mavi. `blue-hour-01` (sokak lambaları ve mavi gökyüzü) mimari için tek kullanışlı örnek. Işıkları yanan bina örneği yok.
- **night:** En kullanışlı saat panosu. Dersler: ıslak zeminde ışık yansıması (`night-02`), sıcak lamba ile soğuk gökyüzü karşıtlığı, gökyüzü hiçbir zaman tam siyah değil.

### Gökyüzü ve hava

- **sky:** Sekiz görselin beşi gün batımı. Gündüz için kullanılabilir olanlar: `sky-05` (parçalı kümülüs, açık mavi), `sky-02` (yoğun bulut), `sky-07` (bulut arkasında güneş). Kapalı gökyüzü yok.
- **foggy:** Yalnızca üç görsel, hepsi orman. Ders: sis uzaklıkla katman katman yoğunlaşır, doygunluk düşer (0,24), renk soğur.
- **rainy:** Güçlü pano. Dersler: ıslak zemin koyulaşır ve ayna gibi yansıtır, su birikintileri düzensizdir, derz araları daha koyu kalır. `rainy-01` ve `rainy-02` ıslak parke taşı için doğrudan malzeme referansı.
- **snowy:** Dersler: kar gölgede mavi, lamba altında turuncu görünür; gökyüzü pembe-mor; kontrast düşük (4,7 stop).

### Mevsim

- **spring:** Çiçek açmış ağaç, taze açık yeşil, yerde dökülmüş yaprak. Çok doygun.
- **summer:** Koyu ve dolgun yeşil, sert ağaç gölgesi, kaldırımda benekli ışık.
- **autumn:** Turuncu ve kızıl yaprak, yerde yaprak örtüsü, ıslak zemin. Yerdeki yaprak dağılımı "yaşanmışlık" için iyi örnek.
- **winter:** Snowy ile büyük ölçüde aynı; ek ders pencerelerden sızan sıcak ışık.

### Şehir

- **konya-city:** Dört gerçek hava fotoğrafı. Konya'nın karakteri: düz arazi, sık ve orta yükseklikte konut dokusu, kiremit kırmızısı çatılar, soluk bej ve gri cepheler, ufukta pus, arkada dağ silueti. Düşük doygunluk (0,22), soğuk ton. Yer seviyesinden görüntü yok.

### Zanaat

- **architecture-photos (27):** Kamera reçetelerinin ana kaynağı. Tekrarlayan kalıplar: iki bina arasından tek kaçış noktalı avlu bakışı, binanın köşeden üç çeyrek görünümü, yüksekten eğik kuşbakışı, ağaç dalıyla çerçevelenmiş ön plan, alttan yukarı detay çekimi. Işık çoğunlukla alçak ve yandan. Düşey çizgiler çoğunda dik tutulmuş.
- **landscape (12):** Kıvrımlı yürüyüş yolu, sıra selvi, katmanlı bitki (yer örtücü, çalı, ağaç), yol kenarında alçak aydınlatma. Bitki türleri Akdeniz ağırlıklı; Konya iklimi için ayrıca doğrulanmalı.
- **lighting (19):** En tutarlı pano. Kurallar: armatürler sıcak (2700 ile 3000 K), gökyüzü hâlâ mavi (blue hour); ışık duvarı sıyırarak dokuyu ortaya çıkarır; yol aydınlatması alçak ve aşağı dönük; ağaçlar alttan aydınlatılır; ışık havuzları arasında karanlık bırakılır, her yer aydınlatılmaz.
- **materials (37):** Ahşap (yıpranmış, çizik, soyulmuş boya), asfalt (çatlak, yama, soluk çizgi), doğal taş duvar ve döşeme (derzde yosun, düzensiz renk), traverten, brüt beton (kalıp izi, gözenek), cam cephe (gökyüzü ve ağaç yansıması). Ders: gerçek malzemede renk hiçbir zaman düz değildir; kenar, derz ve su akan yerler farklılaşır.

## Gerçek fotoğraf referansları (`real/`)

Eklenme: 2026-12-25. Wikimedia Commons'tan 117 gerçek fotoğraf, tamamı serbest lisanslı. Fotoğrafçı, lisans ve kaynak sayfası `real/CREDITS.tsv` içinde. Çoğu yatay format (en-boy 1,5) ve uzun kenarı 2560 piksel (14 tanesi 1920).

Bu klasör **gerçeklik ölçüsüdür**: Unreal çıktısı "gerçek gibi mi?" sorusu için bununla kıyaslanır. Pinterest panoları ise hava hedefi olarak kalır.

| Klasör | Kod | Görsel | Ortalama parlaklık | Kontrast aralığı (stop) | Doygunluk | Renk sıcaklığı (K) |
|---|---|---|---|---|---|---|
| daytime-clear | GD | 19 | 0,25 | 5,6 | 0,31 | 6820 |
| partly-cloudy | PB | 7 | 0,29 | 5,1 | 0,27 | 7180 |
| overcast | KH | 12 | 0,28 | 5,3 | 0,20 | 6560 |
| blue-hour-building | BH | 16 | 0,15 | 5,8 | 0,46 | 7770 |
| architecture-real | MF | 5 | 0,23 | 4,9 | 0,32 | 6560 |
| konya-street | KS | 23 | 0,25 | 6,0 | 0,22 | 6700 |
| materials-extra | MZ | 21 | 0,30 | 4,6 | 0,25 | 5440 |
| fog-city | SS | 14 | 0,28 | 4,9 | 0,14 | 6460 |

### İlk gözlemler

Pano ortancalarından çıkan ilk aralıklardır, yalnızca bağlamdır. Kareler `profiles/sinirlar.json` içindeki sınırlarla yargılanır; o sınırlar görsellerin tek tek dağılımından üretilir ve daha geniştir.

- **Doygunluk:** gerçek gündüz karelerinde 0,20 ile 0,32 arası. Kapalı havada 0,20, siste 0,14. Blue hour'da bile 0,46. Pinterest'teki Golden Hour (0,71) ve Blue Hour (0,74) değerleri gerçeğin yaklaşık iki katı.
- **Renk sıcaklığı:** gerçek gündüz kareleri 6500 ile 7200 K arasında, yani nötr ile hafif soğuk. Pinterest'in "Noon" panosu 4550 K idi.
- **Kontrast aralığı:** gerçek karelerde 4,6 ile 6,0 stop. Gölgeler tam siyaha düşmüyor (siyah kırpılması yüzde 2'nin altında), parlak alanlar patlamıyor.
- **Ortalama parlaklık:** gündüz 0,23 ile 0,30; blue hour 0,15.

### Klasör notları

- **daytime-clear:** Bina üzerinde gerçek gün ışığı. Dersler: gölge içi tam siyah değil, gökyüzünden gelen mavi dolgu ışığı var; beyaz cephe güneşte bile patlamıyor; ağaç gölgesi kaldırımda benekli. `gd-17` ile `gd-19` eğik kuşbakışı örnekleri.
- **partly-cloudy:** Bulut gölgesi sahnenin bir kısmını karartıyor; gökyüzü doygun değil, ufka doğru açılıyor.
- **overcast:** Gölge neredeyse yok, kontrast yapıdan ve malzemeden geliyor. `kh-04` ıslak meydan, `kh-02` kapalı havada apartman grubu. Malzeme rengini en dürüst gösteren ışık bu.
- **blue-hour-building:** Bu klasörün en önemli dersi **denge**: pencere ve cephe ışığı ile gökyüzü aynı karede okunabiliyor, ikisi de patlamıyor. Işıklar sıcak (yaklaşık 2700 ile 3000 K), gökyüzü derin mavi. `bh-07` ve `bh-08` modern cephe için en iyi örnekler; `bh-10` ile `bh-14` sıradan konut bloklarının alacakaranlıktaki gerçek hali.
- **architecture-real:** Az sayıda ama yatay ve düşey çizgileri düzeltilmiş çekimler. Kamera reçetelerinde yatay kadraj için kullanılacak.
- **konya-street:** Amatör çekimler, ama doğru şeyi gösteriyor: 4 ile 10 katlı apartman dokusu, bej, somon ve açık gri cephe renkleri, kiremit çatı, kilit parke taşı kaldırım, site giriş kapıları ve bahçe duvarları, geniş ve ağaçlı caddeler, kuru ve tozlu zemin, soluk mavi gökyüzü. Doygunluk düşük (0,22).
- **materials-extra:** Sıva ve boya yıpranması (dökülme, kabarma, çatlak, altından çıkan tuğla), ferforje korkuluk, eski ahşap doğrama. Modern malzemeler burada eksik.
- **fog-city:** Sis içinde bina: uzak yapılar silüete dönüyor, doygunluk çok düşük (0,14), zemin ıslak ve yansıtıcı, lambaların çevresinde hale oluşuyor.

## Stüdyo kütüphanesi (`studio/`)

Kalite hedefi olarak seçilen 12 render ve 3 videonun çözümlemesi `studio/STUDYO.md` dosyasındadır. Özet: dış mekân render'larında doygunluk 0,33 (gerçek gündüz fotoğraflarının üst sınırı), renk sıcaklığı 5900 K (gerçek fotoğraftan yaklaşık 600 ile 1000 K daha sıcak), patlama yok. Bu klasör "sunum" ayarının görünüm hedefidir; sayısal sınırı değildir.

## Eksikler

İlk analizdeki eksiklerin çoğu `real/` klasörüyle kapandı. Hâlâ açık olanlar:

1. **Modern malzeme yakın çekimleri:** alüminyum doğrama, seramik ve kompozit cephe kaplaması, kiremit, çim ve toprak.
2. **Gerçek modern konut projesi çekimleri:** `architecture-real` yalnızca 5 görsel; profesyonel mimari fotoğrafçı işi daha fazla kare gerekiyor.
3. **Parçalı bulutlu gündüz:** 7 görsel, artırılmalı.
4. **Gerçek golden hour'da bina:** Pinterest'teki golden hour görselleri aşırı doygun; gerçek alçak güneşte cephe örneği yok. `studio/render-exterior` içindeki iki golden hour karesi hedef görünümü gösteriyor ama gerçek fotoğraf değil.
5. **Konya'da profesyonel yer seviyesi çekimleri** ve yerel bitki örtüsü.
