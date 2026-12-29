# Reçeteler: render

Kapı 13 bu dosyadaki şablonları kullanır.

**Bu dosyadaki sayılar başlangıç değeridir, ölçülmüş değer değildir.** Her şablon deneme sahnesinde (`docs/SISTEM-PLANI.md` bölüm 17) denenecek, süre ve gürültü ölçülecek ve "ölçüldü" sütunu doldurulacak. Ölçülmemiş şablonla final render alınırken deneme basamağı atlanmaz ve sonuç buraya yazılır.

Ortam: Unreal'in kullanılan sürümü her projede okunup karta yazılır; ekran kartı RTX 5090. Sürüm değişince deneme sahnesi yeniden render alınır ve bu tablo güncellenir.

## Gerekenler

İlk deneme karesinden önce denetle; Blender'ı film ya da EXR işi varsa. Eksik olanı adıyla söyle, kurulumu sor.

| Gereken | Ne için | Denetim |
|---|---|---|
| Python 3, numpy, Pillow | Ölçüm ve kıyas | `python -c "import numpy, PIL"`; kurulum `python -m pip install --upgrade numpy pillow` |
| Blender (`5.2` ile denendi) | EXR okuma, film birleştirme | `C:/Program Files/Blender Foundation/` altında `blender.exe` var |
| Unreal'de Movie Render Queue (adı denenmedi) ve ürün eklentileri | Render kuyruğu; gökyüzü, bitki, su | Açık; ürün deneme karesinde görünüyor |

## Kare alma

Üç kare türü vardır; başka tür adı açılmaz.

| Tür | Nasıl alınır | Kullanım |
|---|---|---|
| Önizleme | Editör görünümünden ya da S1 ile | Kadraj ve kaba bakış; ölçülmez |
| Deneme | Render kuyruğundan, seçilen yolun final şablonuyla; uzun kenar 1280, gren kapalı, ton eğrisi açık PNG | `measure_frame.py` ve muayene karesi isteyen her kapı bunu kullanır |
| Final | Aynı şablonla tam boy (`teslim_olcusu`), gren açık | Teslim |

- Yol henüz seçilmediyse Path Tracer; yalnızca gezilebilir çıktı isteniyorsa Lumen.
- **Denenmedi:** kareyi kuyruğa koyma, bittiğini anlama, EXR ile PNG'yi tek render'dan alma. Yolu bulunana kadar, dosya oluşup boyutu iki bakışta aynı kalınca kare bitmiş sayılır.

## Görüntüleme ayarları

Bütün final şablonları (S2, S3, S4, S5) bu tabloyu kullanır; film durağan karelerle aynı dönüşümden geçer. Unreal'deki ad ve ölçekler denenmedi.

| Ayar | Başlangıç | Ölçüldü | Sunum farkı |
|---|---|---|---|
| Ton dönüşümü | Unreal'in varsayılan film eğrisi | | Ölçülen doygunluk en çok 0,05 yüksek |
| Beyaz dengesi | Işık durumundan okunur; otomatik kapalı | | Gündüzde daha sıcak: ölçülen renk sıcaklığı sunum bandında |
| Pozlama | Işık durumundan okunur; otomatik kapalı | | Yok |
| Parlama | Şiddet 0,2 | | Yok |
| Köşe kararması | Şiddet 0,2 | | Yok |
| Gren | Şiddet 0,15; yalnızca finalde | | Yok |
| Keskinleştirme | Kapalı | | Yok |
| Renk sapması | Şiddet 0,1 | | Yok |
| Diyafram | f/8; R7 ve R8'de f/2,8 ile f/4. Pozlama aynı kalır | | Yok |

`ayar: ikisi` ise tek render alınır; gerçekçi ve sunum sürümleri aynı EXR'den çıkar (yolu denenmedi), her biri kendi `--ayar` değeriyle ölçülür. Pencereleri sıcak yanan sunum ikinci render demektir: yalnızca kullanıcı istediyse alınır; süre farkı Kapı 10'da söylenir, karar Kapı 13 notuna yazılır.

## Şablonlar

| Kod | Şablon | Yol | Kullanım |
|---|---|---|---|
| S1 | Önizleme | Editör görünümü ya da seçilen yol, düşük ayar | Merdivenin 1. basamağı |
| S2 | Kahraman kare | Path Tracer | Durağan final |
| S3 | Film, Path Tracer | Path Tracer | Süre varsa |
| S4 | Film, Lumen | Lumen | Süre yoksa; Lumen seçilen durağan kare de |
| S5 | Büyük baskı | Path Tracer | Uzun kenar 8000 piksel üstü |

Deneme (2. basamak) ayrı şablon değildir: final şablonunun aynısı, tek fark çözünürlük ve gren.

### S1 Önizleme

Amaç hız. Uzun kenar 960 piksel. Path Tracer'da düşük örnek ve gürültü giderici açık; Lumen'de ekran görüntüsü kalitesi. Bu kareyle ölçüm yapılmaz.

### S2 Kahraman kare (Path Tracer)

| Ayar | Başlangıç | Ölçüldü |
|---|---|---|
| Çözünürlük | Karttaki `teslim_olcusu` (varsayılan uzun kenar 3840) | |
| Uzamsal örnek | Kare başına toplam 1024 ile 4096 arası | |
| Zamansal örnek | 1 | |
| Gürültü giderici | Açık; yeterli örnekten sonra | |
| Işın sekme sayısı | Dış mekân için orta; camlı ve iç mekân görünen karede yüksek | |
| Isınma karesi | 32; ilk karede bozukluk varsa iki katına çıkar | |
| Hareket bulanıklığı | Kapalı | |
| Ton eğrisi | EXR'de kapalı; görüntü dosyasında açık | |

Doğru örnek sayısını bulma yöntemi: deneme sahnesinde aynı kareyi 512, 1024, 2048 ve 4096 örnekle al; düz bir duvar ve gölge bölgesindeki gürültüyü karşılaştır. Bir üst basamakla görünür fark kalmayan en düşük değer şablona yazılır.

### S3 Film, Path Tracer

| Ayar | Başlangıç | Ölçüldü |
|---|---|---|
| Çözünürlük | 3840 × 2160 ya da 1920 × 1080 (karta göre) | |
| Uzamsal örnek | 1 | |
| Zamansal örnek | Kare başına yüksek (durağan karedeki toplam örneğin dörtte biri ile yarısı) | |
| Hareket bulanıklığı | Açık; Path Tracer'ın referans modu | |
| Gürültü giderici | Açık; kareler arası tutarlılığı titreme denemesinde kontrol et | |
| Isınma karesi | 32; her planın başında | |
| Çıktı | Her kare EXR ve ton eğrili PNG olarak yazılır; ölçüm, eksik kare denetimi ve video PNG dizisinden yapılır | |

Gürültü giderici kareden kareye farklı sonuç verirse düz yüzeylerde "kaynama" görünür: titreme denemesi bunu yakalar. Çözüm sırasıyla: örnek sayısını artır, zamansal kararlı gürültü gidericiye geç.

### S4 Film, Lumen

| Ayar | Başlangıç | Ölçüldü |
|---|---|---|
| Çözünürlük | Karta göre | |
| Kenar yumuşatma | Zamansal; yeterli zamansal örnekle | |
| Uzamsal ve zamansal örnek | Deneme sahnesinde belirlenecek | |
| Aydınlatma ve yansıma kalitesi | En yüksek; donanım ışın izleme açık | |
| Isınma karesi | Her planın başında; Lumen'in aydınlatması oturana kadar | |
| Hareket bulanıklığı | Açık | |
| Ekran uzayı efektleri | Kenarlarda bozulma yapıyorsa kapat | |
| Çıktı | S3 ile aynı | |

Lumen'e özel kalite ayarlarının değerleri resmi belgelerde verilmez; bu şablon tamamen deneme sahnesinde belirlenecek. Ölçüt: aynı kameradan S2 ile alınan kareyle yan yana konduğunda aydınlatma, yansıma ve gölge aynı okunur.

### S5 Büyük baskı

Path Tracer ile tek parça ya da parçalı render. Parçalı Lumen render kullanılmaz (ekran uzayı efektleri ve zamansal kenar yumuşatma parçalar arasında tutmaz). Bellek sınırı deneme sahnesinde ölçülecek.

## Çıktı kuralları

| Dosya | Biçim | Not |
|---|---|---|
| `K01_<profil>_ana.exr` | 16 bit kayan noktalı EXR, doğrusal, ton eğrisi kapalı | Renk işleminin kaynağı; hiçbir zaman değiştirilmez |
| `K01_<profil>_ana.png` | 8 ya da 16 bit, standart ekran renk uzayı, ton eğrisi açık | Ölçüm ve doğrudan teslim |
| `K01_<profil>_maske.png` | 8 bit siyah-beyaz PNG | Mimari maskesi: yapı gövdesi, cephe, doğrama ve korkuluk beyaz, geri kalanı siyah. Aynı kameradan kısa ikinci geçişle alınır (yolu denenmedi); yalnızca `manipulasyon: evet` ise zorunlu |
| `PL03_<profil>/PL03_0001.exr`, `.png` | Plan başına klasör, kare kare | Film |

- `<profil>` iç dosyalarda profil kodudur (`P04`); müşteri dosyasında okunur kısa addır (`aksam-golden-hour`).
- Dikey karenin kodu `K01D` olur. `ayar: ikisi` ise görüntü adına `_gercekci` ya da `_sunum` eklenir (`K01_P01_ana_sunum.png`); tek ayarda ek yoktur.
- Sahnede bulunan kameraya sıradaki `K` kodu verilir; özgün adı Reçete sütununa yazılır (`sahnede: CineCam_3`), sahnede yeniden adlandırılmaz; Kapı 10'a kadar durumu `taslak` olur.
- Render klasörü `<veri>/render/<tarih>-<sıra>/` olur. Var olan çıktının üzerine yazılmaz: yeniden alınan kare sıradaki klasöre aynı adla gider (yarım kalan filmin son karesi hariç).

Renk yönetimi: proje boyunca tek yapılandırma; EXR'den görüntüye dönüşüm her zaman aynı yolla. Dönüşüm yolu ilk projede sabitlenip buraya yazılacak.

## Film birleştirme

Kapı 14'ten sonra PNG dizisi Blender ile videoya çevrilir. Betik küçük dizide denendi.

1. Betiği `<veri>/film_birlestir.py` olarak kaydet; planları listedeki sırayla (sert kesme), kare hızını karttaki `film` alanından ver. Birden çok sürüm varsa deseni daralt: `*_sunum.png`.
2. `Standard` renk dönüşümünü değiştirme: Blender'ın varsayılanı (`AgX`) beyazı 255 yerine 197 yapar.
3. Filmi o işin teslim klasöründeki `film/` içine yaz (`gates/15-teslim.md`, "Paket"); süresini plan listesiyle, bir karesini PNG'siyle karşılaştır.

```
"<blender.exe>" -b --factory-startup --python-exit-code 1 -P "<veri>/film_birlestir.py" -- "<film.mp4>" 25 "<klasör>/PL01_P01/*.png" "<klasör>/PL02_P01/*.png"
```

```python
import bpy, glob, os, sys
film, hiz, *planlar = sys.argv[sys.argv.index("--") + 1:]
assert not os.path.exists(film), "film var"
s, son = bpy.context.scene, 0
r, serit = s.render, s.sequence_editor_create().strips
for desen in planlar:
    kare = sorted(glob.glob(desen))
    p = serit.new_image(desen, kare[0], 1, son + 1)
    for k in kare[1:]:
        p.elements.append(os.path.basename(k))
    son += len(kare)
r.resolution_x, r.resolution_y = bpy.data.images.load(kare[0]).size
r.fps, s.frame_end = int(hiz), son
s.view_settings.view_transform = "Standard"
r.image_settings.media_type = "VIDEO"
r.ffmpeg.format, r.ffmpeg.codec, r.ffmpeg.constant_rate_factor = "MPEG4", "H264", "HIGH"
r.filepath = film
bpy.ops.render.render(animation=True)
```

Film sessizdir (`recipes/hareket.md`). Müzik verildiyse son iki satırdan önce: `serit.new_sound("muzik", "<tam yol>", 2, 1); r.ffmpeg.audio_codec = "AAC"`. Yol yanlışsa film hatasız ama sessiz çıkar.

## Süre tahmini

Final render'dan önce deneme karesinin süresinden tahmin çıkar ve kullanıcıya söyle:

- Durağan: deneme süresi × (final piksel sayısı / deneme piksel sayısı).
- Film: kare başına süre × kare sayısı; ısınma karelerini ekle.
- Disk: deneme karesinin EXR ve PNG boyutu × aynı piksel oranı × kare sayısı (ölçüt: `policies/cokme-korumasi.md`).

Tahmin karta yazılır; gerçekleşen süre de. Fark büyükse nedeni kataloğa.

## Titreme tabanı

Kapı 11 ve 13'teki titreme ölçütü için: deneme sahnesinde, hiçbir şey hareket etmezken, her şablonla deneme boyunda ve gren kapalı art arda 8 kare alınır. Kareler arası fark 40 piksellik karolara bölünür; taban, en kötü karonun ortalama farkıdır.

Eksik, siyah ya da bozuk kareyi, parlaklık sıçramasını ve bu farkı bulan betik deneme sahnesinde yazılıp `tools/` için önerilir. O zamana kadar fark haritasına gözle, ötekilere Python koduyla bakılır.

| Şablon | Taban (en kötü karonun ortalama farkı) | Tarih | Sürüm |
|---|---|---|---|

## Ölçüm kayıtları

| Tarih | Sürüm | Şablon | Sahne | Çözünürlük | Süre | Sonuç |
|---|---|---|---|---|---|---|
| 26.12.2026 | 5.8.4 | Path Tracer, 2048 örnek, giderici kapalı | Dış mekân, akşam | 3840x2160 | 135 sn | Ham kare; RK12 birleştirmesinin doku kaynağı |
| 26.12.2026 | 5.8.4 | Path Tracer, 768 örnek, giderici açık | Dış mekân, akşam | 3840x2160 | 58 sn | Temiz kare; düz yüzeyler |
| 26.12.2026 | 5.8.4 | Path Tracer, 768 örnek, giderici açık | Dış mekân, gündüz | 3840x2160 | 42 sn | Temiz kare |
