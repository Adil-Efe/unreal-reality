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
| `real/` | daytime-clear, partly-cloudy, overcast, blue-hour-building, architecture-real, konya-street, materials-extra, fog-city | Gerçeklik kıyası: kalite kapılarının sayısal sınırları |

## Dosyalar

- `manifest.tsv`: Pinterest görsellerinin panosu, pin kimliği, boyutu ve kaynak adresi.
- `real/CREDITS.tsv`: gerçek fotoğrafların fotoğrafçısı, lisansı ve kaynak sayfası.
- `stats.json`: her görsel ve her pano için ölçülen değerler (parlaklık, kontrast aralığı, doygunluk, renk sıcaklığı).
- `studio/STUDYO.md`: stüdyo render'larının ve referans videoların çözümlemesi, çıkan kurallar.
- `ANALIZ.md`: panoların ne öğrettiği, nerede yanılttığı ve eksikler.

## Kullanım kuralları

1. Pinterest görselleri (`real/` dışındaki klasörler) **hava hedefidir, gerçeklik ölçüsü değildir.** Çoğu yapay zekâ üretimi ya da ağır renk işlemi görmüş görsellerdir; doygunluk ve kontrastları gerçek fotoğrafın üzerindedir. "Gerçek gibi mi?" kıyası her zaman `real/` ile yapılır.
2. Pinterest görselleri üçüncü kişilere aittir. Yalnızca iç referans olarak kullanılır; müşteriye teslim edilmez, yayımlanmaz, repo herkese açık yapılmaz.
3. `real/` altındaki fotoğraflar serbest lisanslıdır, ancak çoğu atıf ve aynı lisansla paylaşım şartı taşır (CC BY-SA). Repo dışında kullanılacaksa `CREDITS.tsv` içindeki fotoğrafçı ve lisans belirtilmelidir.
4. Yeni pano eklendiğinde `tools/analyze_references.py references <çıktı_klasörü>` yeniden çalıştırılır, `stats.json` güncellenir.
5. `studio/` altındaki render'lar yapay zekâ ile üretilmiştir: ışık, ton ve kadraj için örnektir, ölçü ve yapım ayrıntısı için değil. Videolar repoda tutulmaz, yalnızca bağlantıları ve çözümlemeleri tutulur.
