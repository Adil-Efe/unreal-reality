# Reçeteler: render

Kapı 13 bu dosyadaki şablonları kullanır.

**Bu dosyadaki sayılar başlangıç değeridir, ölçülmüş değer değildir.** Her şablon test sahnesinde denenecek, süre ve gürültü ölçülecek ve "ölçüldü" sütunu doldurulacak. Ölçülmemiş şablonla final render alınırken deneme basamağı atlanmaz ve sonuç buraya yazılır.

Ortam: Unreal'in kullanılan sürümü her projede okunup karta yazılır; ekran kartı RTX 5090. Sürüm değişince test sahnesi yeniden render alınır ve bu tablo güncellenir.

## Şablonlar

| Kod | Şablon | Yol | Kullanım |
|---|---|---|---|
| S1 | Önizleme | Seçilen yol, düşük ayar | Merdivenin 1. basamağı |
| S2 | Kahraman kare | Path Tracer | Durağan final |
| S3 | Film, Path Tracer | Path Tracer | Süre varsa |
| S4 | Film, Lumen | Lumen | Süre yoksa |
| S5 | Büyük baskı | Path Tracer | Uzun kenar 8000 piksel üstü |

Deneme (2. basamak) ayrı şablon değildir: final şablonunun aynısı, yalnızca çözünürlük küçük.

### S1 Önizleme

Amaç hız. Uzun kenar 960 piksel. Path Tracer'da düşük örnek ve gürültü giderici açık; Lumen'de ekran görüntüsü kalitesi. Bu kareyle ölçüm yapılmaz.

### S2 Kahraman kare (Path Tracer)

| Ayar | Başlangıç | Ölçüldü |
|---|---|---|
| Çözünürlük | Karttaki teslim boyutu (varsayılan uzun kenar 3840) | |
| Uzamsal örnek | Kare başına toplam 1024 ile 4096 arası | |
| Zamansal örnek | 1 | |
| Gürültü giderici | Açık; yeterli örnekten sonra | |
| Işın sekme sayısı | Dış mekân için orta; camlı ve iç mekân görünen karede yüksek | |
| Isınma karesi | Şablonda tanımlı; ilk karede bozukluk varsa artır | |
| Hareket bulanıklığı | Kapalı | |
| Ton eğrisi | EXR'de kapalı; görüntü dosyasında açık | |

Doğru örnek sayısını bulma yöntemi: test sahnesinde aynı kareyi 512, 1024, 2048 ve 4096 örnekle al; düz bir duvar ve gölge bölgesindeki gürültüyü karşılaştır. Bir üst basamakla görünür fark kalmayan en düşük değer şablona yazılır.

### S3 Film, Path Tracer

| Ayar | Başlangıç | Ölçüldü |
|---|---|---|
| Çözünürlük | 3840 × 2160 ya da 1920 × 1080 (karta göre) | |
| Uzamsal örnek | 1 | |
| Zamansal örnek | Kare başına yüksek (durağan karedeki toplam örneğin dörtte biri ile yarısı) | |
| Hareket bulanıklığı | Açık; Path Tracer'ın referans modu | |
| Gürültü giderici | Açık; kareler arası tutarlılığı titreme denemesinde kontrol et | |
| Isınma karesi | Her planın başında | |
| Çıktı | Kare kare görüntü dizisi (EXR); video dosyası sonradan birleştirilir | |

Gürültü giderici kareden kareye farklı sonuç verirse düz yüzeylerde "kaynama" görünür: titreme denemesi bunu yakalar. Çözüm sırasıyla: örnek sayısını artır, zamansal kararlı gürültü gidericiye geç.

### S4 Film, Lumen

| Ayar | Başlangıç | Ölçüldü |
|---|---|---|
| Çözünürlük | Karta göre | |
| Kenar yumuşatma | Zamansal; yeterli zamansal örnekle | |
| Uzamsal ve zamansal örnek | Test sahnesinde belirlenecek | |
| Aydınlatma ve yansıma kalitesi | En yüksek; donanım ışın izleme açık | |
| Isınma karesi | Her planın başında; Lumen'in aydınlatması oturana kadar | |
| Hareket bulanıklığı | Açık | |
| Ekran uzayı efektleri | Kenarlarda bozulma yapıyorsa kapat | |

Lumen'e özel kalite ayarlarının değerleri resmi belgelerde verilmez; bu şablon tamamen test sahnesinde belirlenecek. Ölçüt: aynı kameradan S2 ile alınan kareyle yan yana konduğunda aydınlatma, yansıma ve gölge aynı okunur.

### S5 Büyük baskı

Path Tracer ile tek parça ya da parçalı render. Parçalı Lumen render kullanılmaz (ekran uzayı efektleri ve zamansal kenar yumuşatma parçalar arasında tutmaz). Bellek sınırı test sahnesinde ölçülecek.

## Çıktı kuralları

| Dosya | Biçim | Not |
|---|---|---|
| `K01_<profil>_ana.exr` | 16 bit kayan noktalı EXR, doğrusal, ton eğrisi kapalı | Renk işleminin kaynağı; hiçbir zaman değiştirilmez |
| `K01_<profil>_ana.png` | 8 ya da 16 bit, standart ekran renk uzayı, ton eğrisi açık | Ölçüm ve doğrudan teslim |
| `K01_<profil>_maske.png` | Nesne kimliği katmanı | Kapı 14'te mimari maskesi; `REF_` katmanı tek renk |
| Film | Plan başına klasör, kare kare | `P03_<profil>/P03_0001.exr` |

Renk yönetimi: proje boyunca tek yapılandırma; EXR'den görüntüye dönüşüm her zaman aynı yolla. Dönüşüm yolu ilk projede sabitlenip buraya yazılacak.

Render klasörü: `<proje>/unreal-reality/render/<tarih>/`.

## Süre tahmini

Final render'dan önce deneme karesinin süresinden tahmin çıkar ve kullanıcıya söyle:

- Durağan: deneme süresi × (final piksel sayısı / deneme piksel sayısı).
- Film: kare başına süre × kare sayısı; ısınma karelerini ekle.

Tahmin karta yazılır; gerçekleşen süre de. Fark büyükse nedeni kataloğa.

## Titreme tabanı

Kapı 11 ve 13'teki titreme ölçütü için: test sahnesinde, hiçbir şey hareket etmezken, her şablonla art arda 8 kare alınır ve kareler arası ortalama fark ölçülür. Bu değer o şablonun gürültü tabanıdır.

| Şablon | Taban (ortalama fark) | Tarih | Sürüm |
|---|---|---|---|

## Ölçüm kayıtları

| Tarih | Sürüm | Şablon | Sahne | Çözünürlük | Süre | Sonuç |
|---|---|---|---|---|---|---|
