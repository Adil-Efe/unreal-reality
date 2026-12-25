# Kapı 3: Çevre ve bağlam

**Katman:** doğruluk. **Soru:** yapı gerçek bir yerde mi duruyor?

Bina kusursuz olsa bile boş bir düzlükte duruyorsa göz bunu hemen yakalar. Ufuk, komşu yapılar ve arazi eğimi gerçeklik algısının büyük kısmını taşır. Parsel dışındaki her şey **serbest** sınıftadır; vaziyet planında çizili yollar ve komşu parseller **kilitli**dir.

## Giriş koşulu

Kapı 2 geçildi; ihtiyaç listesinde arazi, yol ve uzak plan kalemleri belli.

## Çevrenin üç halkası

| Halka | Mesafe | İçerik | Ayrıntı seviyesi |
|---|---|---|---|
| Yakın | Parsel sınırından 50 m | Kaldırım, yol, bordür, komşu parsel duvarları, sokak mobilyası, direkler | Tam ayrıntı; teslim kameralarında görünür |
| Orta | 50 ile 300 m | Komşu yapılar, ağaçlar, yollar | Doğru kütle ve yükseklik, sade malzeme |
| Uzak | 300 m ve ötesi | Şehir silüeti, tepeler, ufuk | Kütle ya da arka plan; ufuk çizgisi doğru yükseklikte |

Hangi halkaların gerektiğini çıktı türü belirler: yalnızca yer seviyesinden render isteniyorsa orta halka kameraların gördüğü yönlerde yeterlidir; kuşbakışı kare, sunum modu ya da dijital ikiz varsa üç halka da her yönde gerekir.

## Yapılacaklar

1. **Kaynağı belirle.** Sırayla: vaziyet planındaki çevre çizimi, müşterinin saha fotoğrafları, konumun uydu ve sokak görüntüsü (konum kartta varsa). Hiçbiri yoksa kullanıcıya sor: gerçek çevre mi kurulsun, nötr bir çevre mi?
2. **Araziyi kur.** Gerçek eğim biliniyorsa onu, bilinmiyorsa düz ama **tam düz olmayan** bir zemin (su akışı için hafif eğim). Araç: Brushify.
3. **Yolları kur.** Gerçek genişliklerle: şerit 3,0 ile 3,5 m, kaldırım en az 1,5 m, bordür yüksekliği 12 ile 15 cm. Araç: Road Creator Pro. Yol ile parsel arasındaki kot farkını referanstan al.
4. **Komşu yapıları kur.** Doğru kat sayısı ve yaklaşık cephe oranıyla sade kütleler. Komşu yapı projeden daha dikkat çekici olmamalı.
5. **Şehir görünümü** (kartta şehir varsa ve uzak halka gerekiyorsa): şehrin yapı karakterine uygun silüet. Konya için kıyas kaynağı `references/city/konya-city/` ve `references/real/konya-street/`.
6. **Ufku kur.** Ufuk çizgisi boş kalmaz: tepe, ağaç hattı ya da yapı silüeti. Sahnenin bittiği kenar hiçbir kameradan görünmez.

Her şey `UR_Cevre` katmanına gider.

## Otomatik kontrol

| Kontrol | Geçme koşulu |
|---|---|
| Sahne kenarı | Aday kamera konumlarından (göz hizası, dört yön) ve varsa kuşbakışından alınan karelerde sahnenin bittiği kenar ya da boş ufuk görünmüyor |
| Ölçek | Yol, kaldırım ve bordür ölçüleri yukarıdaki aralıklarda; komşu yapıların kat yüksekliği 2,7 ile 3,6 m |
| Zemin birleşimi | Parsel ile çevre arasında boşluk, basamak ya da çakışma yok |
| Vaziyet uyumu | Planda çizili yollar ve komşu sınırlar üstten bindirmede örtüşüyor (`tools/overlay_check.py`) |
| Kilitliye dokunmama | `REF_` katmanındaki hiçbir nesne değişmedi |
| Tekrar | Aynı komşu yapı modeli yan yana aynı yönde kullanılmadı |

## Referans kıyası

Göz hizasından dört yön ve bir kuşbakışı kare (malzemesiz ya da nötr), yanında:

- Saha fotoğrafı ya da konum görüntüsü varsa o,
- Yoksa `references/real/konya-street/` içinden benzer yoğunlukta bir sokak.

## Soru

"Çevre, yapının gerçekte duracağı yere benziyor mu?" (Evet / Hayır, şurası / Kısmen).

## Kayıt

- Çevredeki her öğe varsayım defterine `serbest` olarak; kaynağıyla birlikte (plan, saha fotoğrafı, uydu görüntüsü, nötr).
- Kartta kapı durumu ve kontrol noktası.
- Rapor: `raporlar/03-cevre`.

## Sık hatalar

- Tam düz, sonsuz zemin: gerçekte hiçbir arazi böyle değildir.
- Parselin hemen dışında biten kaldırım ve yol.
- Çevre yapılarının projeden daha ayrıntılı ya da daha renkli olması.
- Kuşbakışı karede ufukta boşluk ya da tekdüze renk.
