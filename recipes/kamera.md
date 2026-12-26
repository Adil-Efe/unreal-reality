# Reçeteler: durağan kamera

Dokuz reçete. Her biri bir mimari fotoğraf türüne karşılık gelir. Kapı 10 bu reçetelerden aday üretir.

## Ortak kurallar

- Tam kare sensör (36 × 24 mm); gerçek odak uzaklıkları; 18 mm altı yok.
- Düşey çizgiler dik (R4 ve R5 hariç): kamera eğilmez, görüntü kaydırılır; yaklaşık 12 mm'den çok kaydırma gerekiyorsa kamera geri çekilir.
- Güneşli profillerde güneş kadraja göre yanda ya da arkada.
- Kamera fiziksel olarak mümkün bir yerde durur.
- Yatay ve dikey birlikte isteniyorsa her kahraman kamera ikisi için ayrı kadrajla kurulur.
- Format oranları: yatay 16:9 ya da 3:2; dikey 4:5 ya da 9:16 (karttaki `teslim_olcusu` alanına göre).

## Dikey kare

Sensör çevrilir: 4:5 için 24 × 30 mm, 9:16 için 20,25 × 36 mm. Kamera aynı bakış ekseninde geri çekilebilir; `K01D` kendi konumuyla ayrıca kilitlenir. Yapı yine de sığmıyorsa onu en iyi anlatan bölümü kadraja alınır, görüntü esnetilmez.

## Reçeteler

| Kod | Reçete | Yükseklik | Odak | Ne anlatır |
|---|---|---|---|---|
| R1 | Kahraman üç çeyrek | 1,6 m | 24 ile 35 mm | Yapının bütünü; ana teslim karesi |
| R2 | Dik cephe | Cephe ortası | 35 ile 50 mm | Cephe düzeni ve oranlar |
| R3 | Avlu, tek kaçış noktası | 1,6 m | 24 ile 28 mm | Bloklar arası mekân |
| R4 | Eğik kuşbakışı | Yapının 2 ile 4 katı (20 ile 120 m) | 24 ile 35 mm | Yerleşim ve çevreyle ilişki |
| R5 | Tam tepe | Parsele göre | 35 mm | Vaziyet; plan okunur |
| R6 | Sokak, yaya gözü | 1,6 m | 35 mm | Yapıya yaklaşan birinin gördüğü |
| R7 | Ön plan çerçeveli | 1,6 m | 35 ile 50 mm | Derinlik; bitki ya da yapı öğesi arkasından |
| R8 | Detay | Değişken | 50 ile 85 mm | Malzeme, birleşim, giriş |
| R9 | İçeriden dışarıya | 1,2 ile 1,6 m | 24 ile 35 mm | Balkon ya da pencereden manzara |

## Yerleştirme

**R1 Kahraman üç çeyrek.** Ana cephe ile bir yan cephe birlikte görünür; ana cephe kadrajın yaklaşık üçte ikisi. Kamera, yapının köşesinden köşegen yönünde, yapı yüksekliğinin 1,5 ile 2,5 katı uzakta. Güneşli profilde ana cephe güneş alır, yan cephe gölgede kalır (hacim böyle okunur); ana cephe güneş görmüyorsa kamera başka cepheye kaydırılmaz. Ön planda zemin, bitki ya da yol. Dikey sürümde gökyüzü ve ön plan payı artar.

**R2 Dik cephe.** Kamera cepheye tam dik, cephenin yatay ortasında. Yükseklik cephe ortası (görüntü kaydırmayla göz hizasından da alınabilir). Uzun odak: perspektif düzleşir, oranlar doğru okunur. Simetrik cephede tam ortada.

**R3 Avlu.** Avlunun ekseninde, tek kaçış noktası kadrajın ortasında ya da üçte birinde. İki yanda bloklar çerçeve yapar. Zemin kaplaması ön plandan derine akar.

**R4 Eğik kuşbakışı.** Aşağı bakış 25 ile 45 derece. Bu reçetede düşey çizgi kuralı esner (kamera eğilir), ama kamera yana yatmaz: yapının orta ekseni dik kalır. Çevrenin üç halkası da görünür: Kapı 3'ün en sıkı sınavı. Yükseklik yapının yüksekliğinin 2 ile 4 katı; en az 20 m, en çok 120 m.

**R5 Tam tepe.** Tam aşağı; kuzey yukarıda ya da vaziyet planıyla aynı yönde. Günün en yüksek güneşinde alınır: gölge kısa kalır, plan okunur. Işığı öğle profilidir (P14), bu karede güneşin 40° üstünde olması yeter; saati `tools/sun_position.py` verir (`--yukseklik 40 90`). O gün 40° tutmuyorsa söyle ve kapalı havayı (P07) öner; kare atlanmaz. Seçilen profil kartın Hava profilleri tablosunda yoksa satırını aç ve bildir. Vaziyet planıyla üst üste konabilir.

**R6 Sokak.** Kaldırımda, yapıya yaklaşan yön üzerinde. Yol ve kaldırım ön planda; yapı orta planda. Araç ve insan burada en çok görünür (Kapı 9).

**R7 Ön plan çerçeveli.** Kamera ile yapı arasında, merceğe yakın bir öğe: dal, yaprak, duvar kenarı, korkuluk. Ön plan hafif bulanık (sığ alan derinliği burada serbest). Ön plan kadrajın en fazla üçte birini kaplar ve yapının önemli bölümünü kapatmaz.

**R8 Detay.** Tek bir konu: giriş kapısı, cephe birleşimi, malzeme geçişi, balkon. Yakın plan olduğu için doku yoğunluğu eşiği en yüksek sınıftadır; Kapı 4'te geçmeyen yüzey burada seçilmez. Işık yandan sıyırır.

**R9 İçeriden dışarıya.** Balkondan ya da pencere önünden. İç mekân ön planda koyu çerçeve; dışarısı doğru pozlanmış. İç mekân tam siyah olmaz. İç mekân şimdilik kapsam dışı olduğundan bu reçete yalnızca balkon ve terastan kullanılır.

## Hangi proje için hangileri

| Proje | Önerilen set | Kare |
|---|---|---|
| Tek yapı | R1 (iki yönden), R2, R7, R8 | 5 |
| Çok bloklu site | R1, R3, R4, R6, R8 | 5 |
| Tam set (satış ofisi için) | R1, R2, R3, R4, R5, R6, R7, R8 (iki adet), R9 | 10 |

Kullanıcı sayıyı ve seti belirler (Kapı 1'in sonunda sorulur); bunlar başlangıç önerisidir.

## Aday reçeteler

Bir projede onaylanan ve yukarıdakilere uymayan kadraj buraya aday olarak yazılır.

| Tarih | Proje kodu | Tanım | Yükseklik | Odak | Durum |
|---|---|---|---|---|---|
