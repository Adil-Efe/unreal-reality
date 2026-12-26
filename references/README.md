# Referans görseller

Üç tür referans içerir: Pinterest'teki `fineproject_tr` hesabının 20 panosundan alınan 192 görsel (hava hedefi), Wikimedia Commons'tan alınan 117 gerçek fotoğraf (gerçeklik ölçüsü) ve stüdyonun seçtiği 12 render ile 3 video çözümlemesi (kalite hedefi). Skill'in hava profilleri, kamera reçeteleri ve malzeme kararları için kıyas kaynağıdır.

## Klasör yapısı

| Klasör | Panolar | Skill'de karşılığı |
|---|---|---|
| `time-of-day/` | mid-morning, noon, afternoon, golden-hour, sunset, blue-hour, night | Hava profili: saat ekseni |
| `weather/` | sky, foggy, rainy, snowy | Hava profili: gökyüzü ve özel durum ekseni |
| `season/` | spring, summer, autumn, winter | Hava profili: mevsim ekseni |
| `city/` | konya-city | Şehir görünümü |
| `craft/` | architecture-photos, landscape, lighting, materials | Kamera, peyzaj, gece aydınlatması, malzeme |
| `studio/` | render-exterior, render-interior | Kalite hedefi: ulaşılmak istenen bitmiş iş |
| `real/` | daytime-clear, partly-cloudy, overcast, blue-hour-building, architecture-real, konya-street, materials-extra, fog-city | Gerçeklik kıyası. Sayısal sınırlar da buradan üretilir; `konya-street` ve `materials-extra` hariç, onlar yalnızca gözle kıyas içindir |

## Dosyalar

- `manifest.tsv`: Pinterest görsellerinin panosu, pin kimliği, boyutu ve kaynak adresi. `craft/materials` satırlarında `konu` sütunu malzemeyi adıyla yazar.
- `real/CREDITS.tsv`: gerçek fotoğrafların fotoğrafçısı, lisansı ve kaynak sayfası.
- `stats.json`: her görsel ve her pano için ölçülen değerler (parlaklık, kontrast aralığı, doygunluk, renk sıcaklığı). Büyük dosyadır; okunmaz, betikle sorgulanır.
- `studio/STUDYO.md`: stüdyo render'larının ve referans videoların çözümlemesi, çıkan kurallar.
- `ANALIZ.md`: panoların ne öğrettiği, nerede yanılttığı ve eksikler.

## Kullanım kuralları

1. Pinterest görselleri (`real/` dışındaki klasörler) **hava hedefidir, gerçeklik ölçüsü değildir.** Çoğu yapay zekâ üretimi ya da ağır renk işlemi görmüş görsellerdir; doygunluk ve kontrastları gerçek fotoğrafın üzerindedir. "Gerçek gibi mi?" kıyası her zaman `real/` ile yapılır.
2. Pinterest görselleri üçüncü kişilere aittir. Yalnızca iç referans olarak kullanılır; müşteriye teslim edilmez, yayımlanmaz, repo herkese açık yapılmaz.
3. `real/` altındaki fotoğraflar serbest lisanslıdır, ancak çoğu atıf ve aynı lisansla paylaşım şartı taşır (CC BY-SA). Repo dışında kullanılacaksa `CREDITS.tsv` içindeki fotoğrafçı ve lisans belirtilmelidir.
4. `studio/` altındaki render'lar yapay zekâ ile üretilmiştir: ışık, ton ve kadraj için örnektir, ölçü ve yapım ayrıntısı için değil. Videolar repoda tutulmaz, yalnızca bağlantıları ve çözümlemeleri tutulur.

## Kıyas fotoğrafı nasıl seçilir

1. Bir kare için en çok üç referans açılır: bir gerçek fotoğraf (`real/`), bir stüdyo karesi, varsa bir müşteri referansı. Kıyas görseline yalnızca gerçek fotoğraf girer, ötekiler sohbette ayrıca gösterilir.
2. Seçim sırası: aynı hava, aynı kamera türü (göz hizası, kuşbakışı, detay), aynı yapı türü.
3. Aday, görseller açılmadan seçilir: klasör adı, `real/CREDITS.tsv` içindeki özgün başlık ve `stats.json` ölçümleri; malzeme yakın çekiminde `manifest.tsv` içindeki `konu`. Sonra yalnızca en iyi iki üç aday açılır.
4. Seçilen dosya kapı raporuna yazılır ve o kamera ile o ışık için proje boyunca değişmez.
5. Gerçek fotoğraf bir rapora girerse altına fotoğrafçı ve lisans yazılır; `tools/compare_sheet.py` bunu `real/CREDITS.tsv` dosyasından kendisi yapar. Pinterest görseli hiçbir rapora girmez.

## Kütüphaneye görsel ekleme

1. Görselleri ilgili klasöre koy. Yeni görselin uzun kenarı en çok 1600 pikseldir; var olanlara dokunulmaz. Gerçek fotoğraf için `real/CREDITS.tsv` satırını, Pinterest görseli için `manifest.tsv` satırını ekle.
2. Yeni pano açıldıysa ve sınır hesabına girecekse adını `tools/calibrate_limits.py` içindeki aile listesine yaz. Skill'in kendi ürettiği kareler ve `studio/` görselleri bu listeye girmez: onlar kalite hedefidir.
3. İki betiği çalıştır:

   ```
   python "<skill>/tools/analyze_references.py"
   python "<skill>/tools/calibrate_limits.py"
   ```

   İkincisi yalnızca eski ve yeni sınırı yan yana gösterir, bir şey yazmaz.
4. Farkı kullanıcıya göster. Onaylarsa `calibrate_limits.py --yaz` çalıştır ve depoyu kaydet.
