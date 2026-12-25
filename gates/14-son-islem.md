# Kapı 14: Son işlem

**Katman:** çıktı. **Soru:** bu kareye manipülasyon gerekiyor mu; gerekiyorsa en az müdahaleyle nasıl?

Kuralların tamamı `policies/son-islem.md` içindedir; bu dosya kapının adımlarını verir.

## Giriş koşulu

Kapı 13'te final kareler üretildi: her biri için ana EXR, ana görüntü ve maske var.

## Adımlar

### 1. Ölç ve karar ver

Her final kare için:

```
python tools/measure_frame.py <kare> --aile <aile> --ayar <ayar>
```

| Durum | Ne olur |
|---|---|
| GEÇTİ ve kullanıcı Kapı 13'te onayladı | Manipülasyon yok. Kare olduğu gibi Kapı 15'e gider. Soru sorulmaz |
| SINIRDA | Kareyi kıyasla göster; kullanıcı karar verir |
| KALDI ya da kullanıcı yetersiz buldu | Adım 2 |

Karttaki `manipulasyon` alanı `hayir` ise burada dur: sorun Unreal'de düzeltilir (ilgili kapı yeniden açılır) ya da kare olduğu gibi teslim edilir.

### 2. Sorunu adlandır

"Yapay duruyor" yetmez. Hangisi?

| Belirti | Olası basamak | Dönülecek kapı |
|---|---|---|
| Fazla temiz, keskin, dijital | 1: gren, mercek kusuru, hafif yumuşama | 13 (render şablonu), 5 |
| Ton düz ya da renk dengesi kapalı | 1: kontrast, renk dengesi | 7 |
| Doygunluk sınır dışı | 1: doygunluk | 7, 4 |
| Çim, ağaç ya da gökyüzü kötü | 2: bölgesel | 6, 7 |
| Zemin birleşimi, kenar, tek nesne kötü | 2: bölgesel | 3, 6, 11 |
| Genel gerçeklik hissi eksik, tek nedene bağlanamıyor | 3: tüm görüntü | Hangisi olduğu kıyasla aranır |

### 3. Sor

Sorunu ve önerilen basamağı göster. Şıklar: önerilen basamağı uygula (Önerilen) / başka basamak / Unreal'de düzelt / olduğu gibi teslim et. Üçüncü basamak seçilirse araç sorulur: ChatGPT, Google Flow, ReRender.

Tam otomatikte: birinci ve ikinci basamak sorulmadan uygulanır; üçüncü basamak uygulanmaz, kare `insan-gozu-gerekli` olur.

### 4. Uygula

- **Basamak 1 ve 2:** Adobe bağlayıcısı. Çalışma kopyası üzerinde; ana dosyaya dokunma. İkinci basamakta seçim mimariye taşmamalı.
- **Basamak 3:** aracı tarayıcıda kendin yürüt; kullanıcıdan yalnızca giriş yapmasını iste. İstemde açıkça belirt: geometri, pencere sayısı, cephe oranları, malzeme deseni ve kadraj değişmeyecek; yalnızca ışık, yüzey gerçekliği ve atmosfer iyileşecek.
- Görseli dış servise yüklemeden önce kartta manipülasyon izni olduğunu doğrula; ücretli işlemde bütçeyi kontrol et.

### 5. Sadakat kontrolü

**Basamak 1:** gerekmez (geometriye dokunmaz); yalnızca yeniden ölçüm.

**Basamak 2:**

```
python tools/overlay_check.py <ana görüntü> <işlenmiş> kiyas/<kare>-bindirme.png --maske <mimari maskesi>
```

Mimari maskesi içinde puan 0,85'in altındaysa seçim mimariye taşmıştır: geri al, maskeyi daralt.

**Basamak 3:** iki adım zorunlu.

1. **Geri bindirme:** işlenmiş görüntüyü ana görüntünün üzerine koy; mimari maskesinin içini ana görüntüden geri getir. Sonuçta mimari piksel piksel Unreal'den gelir.
2. **Bindirme kontrolü:** geri bindirilmiş görüntünün tamamını ana görüntüyle karşılaştır (maskesiz). Puan 0,85'in altındaysa çevrede de çizgiler kaymıştır (kaldırım, yol, komşu yapı): kare geçmez.

Geri bindirme sınırında (maske kenarı) ışık ve ton uyumsuzluğu olabilir; kenarı gözle kontrol et.

### 6. Yeniden ölç

İşlenmiş kare `measure_frame.py` ile yeniden ölçülür. Manipülasyon bir sınırı bozduysa (örneğin doygunluk arttıysa) geçmez.

### 7. Göster ve sor

Önce (Unreal ana görüntü) ve sonra (işlenmiş) yan yana, bindirme görseliyle birlikte. "İstediğiniz gerçeklik seviyesine ulaştı mı?"

## Dosyalar

| Dosya | Kural |
|---|---|
| `K01_<profil>_ana.exr`, `_ana.png` | Unreal çıktısı; hiçbir zaman değiştirilmez, silinmez |
| `K01_<profil>_islenmis.png` | Manipülasyon sonucu |
| `kiyas/K01_<profil>-bindirme.png` | Sadakat kontrolü görseli |

## Kayıt

Her manipülasyon üç yere yazılır:

1. Kartın manipülasyon kayıtları tablosu: kare, basamak, araç, neden, dönülecek kapı.
2. `catalog/hata-katalogu.md`: Unreal tarafında eksik kalan şey.
3. İlgili kapıya iş: bir sonraki projede aynı eksik baştan kapatılır.

Rapor `raporlar/14-son-islem`: kaç kare manipülasyonsuz geçti, kaçına hangi basamak uygulandı. **Manipülasyon oranı** (işlenen kare / toplam kare) her projede hesaplanır ve önceki projelerle karşılaştırılır; hedef düşmesidir.

## Doğrulanacaklar

Adobe bağlayıcısı ilk kullanımda sınanır: EXR kabulü, dışarıdan maske kabulü, çözünürlük sınırı, kredi tüketimi. Sonuç `policies/son-islem.md` dosyasına işlenmek üzere önerilir. Bağlayıcı dışarıdan maske kabul etmiyorsa geri bindirme yerelde yapılır.
