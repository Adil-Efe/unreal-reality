# Kapı 14: Son işlem

**Katman:** çıktı. **Soru:** bu kareye manipülasyon gerekiyor mu; gerekiyorsa en az müdahaleyle nasıl?

Kuralların tamamı `policies/son-islem.md` içindedir; bu dosya kapının adımlarını verir.

## Giriş koşulu

Kapı 13'te final kareler üretildi: her biri için ana EXR ve ana görüntü, `manipulasyon: evet` ise mimari maskesi de var. Kapı kare bazında yürür: bekleyen kare ötekileri durdurmaz, durumu kartın render kayıtlarında yazar.

## Adımlar

### 1. Ölç ve karar ver

Her final kare için:

```
python "<skill>/tools/measure_frame.py" "<kare>" --aile <aile> --ayar <ayar>
```

| Durum | Ne olur |
|---|---|
| GEÇTİ ya da SINIRDA ve kullanıcı Kapı 13'te onayladı | Manipülasyon yok, soru sorulmaz. Kare olduğu gibi Kapı 15'e gider; SINIRDA işareti kıyasta görünür |
| YARGILANMADI | Karar göz kontrolünündür (`policies/olcum-ve-onay.md` bölüm 6); adı konan bir kusur yoksa ilk satır gibi işlenir |
| KALDI, ama kartta "olduğu gibi teslim" kararı yazılı | Kare olduğu gibi Kapı 15'e gider |
| KALDI, kullanıcı yetersiz buldu ya da kendisi istedi | Adım 2 |

Tam otomatikte ilk satır onay aramadan işler; SINIRDA kare dönüş özetine işaretiyle girer.

Karttaki `manipulasyon` alanı `hayir` ise burada dur: sorun Unreal'de düzeltilir (ilgili kapı yeniden açılır) ya da kare olduğu gibi teslim edilir.

### 2. Sorunu adlandır

"Yapay duruyor" yetmez. Hangisi?

| Belirti | Olası basamak | Dönülecek kapı |
|---|---|---|
| Fazla temiz, keskin, dijital | 1: gren, mercek kusuru, hafif yumuşama | 13 (`recipes/render.md`, "Görüntüleme ayarları"), 5 |
| Ton düz ya da renk dengesi kapalı | 1: kontrast, renk dengesi | 7 |
| Doygunluk sınır dışı | 1: doygunluk | 7, 4 |
| Çim, ağaç ya da gökyüzü kötü | 2: bölgesel | 6, 7 |
| Zemin birleşimi, kenar, tek nesne kötü | 2: bölgesel | 3, 6, 11 |
| Genel gerçeklik hissi eksik, tek nedene bağlanamıyor | 3: tüm görüntü | Hangisi olduğu kıyasla aranır |

### 3. Sor

Karar kartta yazılıysa (deneme karesinden sonra alındı) yeniden sorma, uygula. Yazılı değilse sorunu ve önerilen basamağı göster, `policies/son-islem.md`, "Akış" bölümündeki soruyu sor. Tam otomatikte aynı dosyanın "Tam otomatikte" bölümü geçerlidir.

### 4. Uygula

Yüklemeden önce izni ve hesap ayarını doğrula, yüklemeyi günlüğe yaz (`policies/son-islem.md`, "Dış servise yükleme"). Daha önce basamak 1 uygulanmış olsa da basamak 2 ve 3 ana kareden başlar; renk ve ton en sonda yapılır (adım 6).

- **Basamak 1 ve 2:** Adobe bağlayıcısı. Çalışma kopyası üzerinde; ana dosyaya dokunma. İkinci basamakta seçim mimariye taşmamalı.
- **Basamak 3:** aracı tarayıcıda kendin yürüt; kullanıcıdan yalnızca giriş yapmasını iste. Ana görüntüyü yükle ve şu istemi olduğu gibi yapıştır:

```
Make this architectural rendering look like a real photograph. Keep the building exactly as it is: geometry, proportions, number and position of windows and doors, frames, railings, materials, colors and joint patterns. Keep the camera position, framing, perspective and aspect ratio identical to the input image; do not crop, zoom, rotate or extend it. Keep the direction of the light, the time of day, the weather, the color temperature and all shadows unchanged. Keep roads, curbs, sidewalks, paving patterns, neighboring buildings and the position and size of every tree unchanged. Improve only the realism of the vegetation, the sky and the ground texture. Do not add or remove anything: no new people, vehicles, objects, text or logos. If the image has a plain colored border, leave the border exactly as it is. Return one image with the same aspect ratio as the input, at the highest available resolution.
```

Türkçesi: bina, kadraj, ışık, saat, hava, gölge, yol, kaldırım, döşeme ve ağaç yerleri aynı kalır; yalnızca bitki, gökyüzü ve zemin dokusu iyileşir; hiçbir şey eklenmez ya da çıkarılmaz.

**Araç karenin oranını desteklemiyorsa** kopyaya, desteklenen en yakın orana gelecek kadar düz renkli kenar ekle; dönen görüntüden aynı kenarı aynı oranda kes. Kareyi germe, elle kırpma.

### 5. Sadakat kontrolü

**Basamak 1:** gerekmez (geometriye dokunmaz); yalnızca yeniden ölçüm.

**Basamak 2 ve 3:** binayı ana kareden geri koy ve aynı kaldığını ölç. `<işlenmiş>` aracın ham çıktısı, `<sonuç.png>` teslime gidecek `K01_P01_islenmis.png` dosyasıdır:

```
python "<skill>/tools/overlay_check.py" "<ana>" "<işlenmiş>" "<bindirme.png>" --maske "<bina maskesi>" --geri-bindir "<sonuç.png>" [--zemin-maske "<yol ve sert zemin>"]
```

Köşeli parantez içi isteğe bağlıdır: yol ve sert zemin maskesi verilirse yalnızca orası ile binaya bitişik yeni çizgiler işaretlenir, gökyüzü ve bitki listeye girmez. Çıktının ilk satırında ana ve işlenmiş karenin adlarını oku: sıra karışırsa araç anlayamaz.

| Araç ne dedi | Ne yap |
|---|---|
| ÖLÇÜLEMEDİ: en-boy oranı farklı | Adım 4'teki kenar yöntemiyle yeniden üret |
| ÖLÇÜLEMEDİ: başka neden (örneğin maske siyah-beyaz değil ya da boş) | Aracın yazdığını düzelt; çoğu zaman maske yeniden alınır. Yoğun siste "çizgi yok" derse bina geri konamaz: sonuç "gözle kontrol"dür, kararı kullanıcı verir |
| KALDI: kadraj kaymış | Bina geri konmadı. Önce maskeye bak: beyaz alan bina olmalı. Bindirme görselinde kayma görünüyorsa yeniden üret; basamak 2'de seçim mimariye taşmıştır, seçimi daralt. Siste çizgi az olduğu için puan kayma yokken de düşer: görselde kayma yoksa komutu `--esik` ile puanın altına inerek yinele, rapora yaz |
| KALDI: piksel farkı 0 değil | Dosya bozuk yazılmış; komutu yeniden çalıştır |
| GEÇTİ | Bina ana kareyle aynı. Maske dışında kutuyla işaretlenen yerlere gözle bak: yol, kaldırım, döşeme, komşu yapı ya da ağaç kaymışsa adım 7'de göster. Gökyüzü ve bitkide kutu çıkması olağandır |
| UYARI: binaya bitişik çizgi | Bindirmedeki kutuya bak: kat, çıkma ya da baca eklenmişse yeniden üret; bulut ya da ağaçsa geç. Uyarı çıkmaması kanıt değildir: düz, penceresiz kütle kaçabilir, binaya yapışık camgöbeği çizgi ara |
| UYARI: maske ters olabilir | Beyaz alan bina değilse maskeyi ters çevirip yinele |
| "ana boyuta getirildi" notu | İşlenmiş görüntü ana kareden küçükse büyütme gerekir, yoksa çevre yumuşak kalır: söyle, ham çıktıyı izinli araçla büyüt, bu adımı ve ölçümü yinele |

Geri bindirme sınırında (maske kenarı) ışık ve ton uyumsuzluğu olabilir; kenarı gözle kontrol et. Bina yapıştırılmış gibi duruyorsa araç ışığı değiştirmiştir: yeniden üret.

### 6. Yeniden ölç

Renk ve ton işlemi gerekiyorsa bina geri konduktan sonra, şimdi yapılır. İşlenmiş kare `measure_frame.py` ile yeniden ölçülür. Manipülasyon bir sınırı bozduysa (örneğin doygunluk arttıysa) geçmez.

### 7. Göster ve sor

Kıyas görseli (önce: Unreal ana görüntü, sonra: işlenmiş), bindirme görseliyle birlikte. Çevrede kayan yer varsa iki halini gerçek boyutunda yan yana koy. "İstediğiniz gerçeklik seviyesine ulaştı mı?"

## Film

Filme yalnızca birinci basamak uygulanır: bütün plana aynı ayarla, video birleştirilmeden önce (`recipes/render.md`, "Film birleştirme"). İşlenmiş kareler plan klasörünün yanında `PL03_P01_islenmis/` içine aynı adlarla yazılır; birleştirme o klasörden yapılır. Manipülasyon oranında film plan sayısıyla sayılır.

## Dosyalar

| Dosya | Kural |
|---|---|
| `K01_P01_ana.exr`, `_ana.png` | Unreal çıktısı; hiçbir zaman değiştirilmez, silinmez |
| `K01_P01_maske.png` | Mimari maskesi |
| `K01_P01_islenmis.png` | Manipülasyon sonucu, ana karenin yanında; yeni deneme `-2`, `-3` ekini alır |
| `son-islem/K01_P01_ham.png` | Aracın ham çıktısı; çalışma kopyaları da bu klasörde durur, ikisi de teslime girmez |
| `kiyas/14-K01-P01-bindirme.png` | Sadakat kontrolü görseli. Araç var olan dosyanın üzerine yazmaz, `-2` ekler; kullanılacak yol çıktıdaki "Bindirme görseli" satırıdır |

## Kayıt

Her manipülasyon `policies/son-islem.md`, "Manipülasyon bir eksiği gösterir" bölümündeki üç yere yazılır. Kartta "Kare" sütununa onaylanan dosyanın adı (Kapı 15 onu alır), "Maske" sütununa maskenin kaynağı (Unreal, görüntüden çıkarıldı, yok), "Puan" sütununa kadraj puanı ve maske içi fark girer; örnek "0,94; fark 0".

Rapor `raporlar/14-son-islem-<tarih>.md`: kaç kare manipülasyonsuz geçti, kaçına hangi basamak uygulandı. **Manipülasyon oranı** (işlenen kare / toplam kare) her projede hesaplanır ve önceki projelerle karşılaştırılır; hedef düşmesidir.

## Doğrulanacaklar

Adobe bağlayıcısı ilk kullanımda sınanır; neye bakılacağı `policies/son-islem.md`, "Doğrulanacaklar" bölümündedir.
