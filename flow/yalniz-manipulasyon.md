# D yolu: yalnızca manipülasyon

Elde hazır bir kare var (Unreal'den, başka bir render motorundan ya da eski bir işten). Unreal açılmaz; son işlem kapısı tek başına çalışır.

Amaç aynıdır: kareyi **gerçekliğe yaklaştırmak.** Tasarımı değiştirmek, öğe eklemek ya da çıkarmak bu yolun işi değildir.

## 1. Kareyi al

- Dosya yolunu iste. Birden fazla kare olabilir.
- Proje klasörü yoksa karelerin bulunduğu klasörün yanında `unreal-reality/` veri klasörü kurulur (`tools/init_project.py`).
- Özgün dosyaya dokunulmaz: `<proje>/unreal-reality/son-islem/ozgun/` altına kopyalanır; tüm iş kopya üzerinde yapılır.

Sor (düz mesajla): proje adı; varsa bu karenin Unreal çıktıları (EXR, nesne kimliği maskesi).

## 2. Sor

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Görünüm hangi ayarda olsun? | Ayar | Gerçekçi (Önerilen) · Sunum | Hayır |
| Kare hangi ışık koşulunda? | Işık | Gündüz · Altın saat · Blue hour ya da gece · Kapalı ya da sisli | Hayır |
| Referans var mı? | Referans | Kütüphanedekileri kullan (Önerilen) · Müşteri verdi · Yok | Hayır |
| Bu karede neye dokunulmasın? | Kilit | Mimari ve çevre: her şey yerinde kalsın (Önerilen) · Yalnızca mimari · Yalnızca kadraj | Hayır |

Işık koşulunu kareden kendin kestirebiliyorsan sorma; "Bu kare gündüz görünüyor, öyle ölçüyorum" diye teyit et.

## 3. Ölç ve adlandır

```
python tools/measure_frame.py <kare> --aile <aile> --ayar <ayar>
```

Kareyi `references/real/` içindeki en yakın örnekle yan yana koy. Sorunu adlandır (`gates/14-son-islem.md`, "Sorunu adlandır" tablosu) ve hangi basamağın çözeceğini söyle.

Ölçüm GEÇTİ ise ve belirgin bir sorun adlandıramıyorsan bunu söyle: "Bu kare sınırların içinde; manipülasyon gerekmiyor olabilir." Kararı kullanıcı verir.

## 4. Maske durumu

Sadakat kontrolünün gücü eldeki dosyalara bağlıdır. Durumu kullanıcıya açıkça söyle:

| Elde olan | Basamak 1 | Basamak 2 | Basamak 3 |
|---|---|---|---|
| Kare, EXR ve nesne kimliği maskesi | Tam | Tam: maskeli bindirme kontrolü | Tam: geri bindirme ve bindirme kontrolü |
| Yalnızca kare | Tam | Mimari maskesi görüntüden çıkarılır (seçim aracıyla); kullanıcıya gösterilip onaylatılır | **Geri bindirme yapılamaz.** Yalnızca bindirme kontrolü: çizgilerin kayıp kaymadığı ölçülür, ama mimarinin piksel piksel korunduğu garanti edilemez |

Yalnızca kare varken üçüncü basamağa **izin verilir,** şu koşullarla:

- Kullanıcıya uygulamadan önce bir kez söylenir: mimari yeniden üretilecek; ayrıntılar (pencere bölmeleri, derz, korkuluk) değişebilir.
- Bindirme kontrolü maskesiz, tüm kareye uygulanır; eşik 0,85. Geçmeyen sonuç teslim edilmez.
- Görüntüden çıkarılan mimari maskesi kullanıcı tarafından onaylandıysa geri bindirme onunla denenir; kenar uyumu gözle kontrol edilir.
- Rapora ve karta açıkça yazılır: **"geri bindirme yapılamadı"** ya da "geri bindirme görüntüden çıkarılan maskeyle yapıldı".
- Sonuç, özgün kareyle yan yana ve bindirme görseliyle birlikte gösterilir; kullanıcı pencere sayısı, cephe oranı ve malzeme desenini kendi gözüyle de kontrol eder.

## 5. Yöntem sorusu

`flow/render-yolu.md` içindeki manipülasyon sorusu aynen: önerilen basamak ilk sırada; "tüm görüntü" seçilirse araç sorulur.

## 6. Uygula, kontrol et, göster

`gates/14-son-islem.md` içindeki 4 ile 7. adımlar. Her denemeden sonra yeniden ölçüm; manipülasyon bir sınırı bozduysa geçmez.

Birden fazla deneme yapılırsa her biri saklanır: `<kare>_islenmis_v1.png`, `_v2.png`. Kullanıcı seçer.

## 7. Teslim

Kapı 15'in dosya ve ölçüm kontrolleri (eksiksizlik, çözünürlük, doğru sürüm, yabancı içerik). Çıktı çözünürlüğü özgün kareden düşük olamaz; araç daha küçük görüntü döndürdüyse söyle ve büyütme gerekip gerekmediğini sor.

## Sınırlar

- Tam otomatikte üçüncü basamak uygulanmaz (`policies/tam-otomatik.md`); kare `insan-gozu-gerekli` olur.
- Görsel dış servise yüklenmeden önce kullanıcının bu kare için izni olduğu teyit edilir; ücretli işlemde bütçe kontrol edilir.
- Kare Unreal'den geliyorsa ve sorun Unreal'de çözülebilecek türdense (eşik altı doku, yanlış güneş yönü) söyle: manipülasyon bu kareyi kurtarır, ama bir sonraki karede sorun yine çıkar.

## Kayıt

Kartta `yollar: D`; manipülasyon kayıtları tablosu (kare, basamak, araç, neden, maske durumu, bindirme puanı). Kare Unreal'den geliyorsa neden hata kataloğuna da yazılır. Rapor `raporlar/14-son-islem`.
