# D yolu: yalnızca manipülasyon

Elde hazır bir kare var (Unreal'den, başka bir render motorundan ya da eski bir işten). Unreal açılmaz; son işlem kapısı tek başına çalışır.

Amaç aynıdır: kareyi **gerçekliğe yaklaştırmak.** Tasarımı değiştirmek, öğe eklemek ya da çıkarmak bu yolun işi değildir.

## 1. Kareyi al, klasörü ve kartı aç

1. Düz mesajla iste: karelerin dosya yolu (birden fazla kare olabilir), proje adı; varsa karenin Unreal çıktıları (EXR, mimari maskesi).
2. Karelerin bulunduğu klasörde proje adıyla bir klasör aç. Bu işte `<proje>` odur; veri klasörünü ona kur:

   ```
   python "<skill>/tools/init_project.py" "<proje>"
   ```

   - Aracın `.uproject` yok uyarısı bu yolda olağandır.
   - Aynı adda klasör ve kart varsa o işe devam et, yoksa yeni iştir.
   - Kareler bir Unreal projesinin klasöründeyse yeni klasör açma: `<proje>` o Unreal projesidir ve kartın `unreal_projesi` alanı olduğu gibi kalır.
3. Kartı doldur: `proje_adi`, `proje_kodu` (sen öner), `unreal_projesi: -`, `yollar: D`, `calisma_bicimi: kapi-onayli`, `manipulasyon: evet`. Kapı 1 ile 13 `atlandi` yazılır; notu "hazır kare işi".
4. Kart zaten varsa (örneğin D öteki işlerin ardından yürüyorsa) yenisi açılmaz: `yollar` alanına D eklenir, `manipulasyon: evet` yazılır, Kapı 1 ile 13'e dokunulmaz, 14 ile 15 `bekliyor` olur, cevabı olan soru yeniden sorulmaz; yalnızca yeni karenin ışığı teyit edilir. Önceki iş teslim edildiyse önce `flow/giris.md`, "Aynı projede yeni iş" uygulanır.
5. Her kareyi Kameralar tablosuna `K01`, `K02`... koduyla yaz: Reçete `hazir kare: <dosya adı>`, Format özgün boyut, Işıklar o karenin ailesine uyan profil. `teslim_olcusu: ozgun boyut`. Kararı verilen kare render kayıtlarına klasörü ve `onaylandi` durumuyla girer.
6. Özgün dosyaya dokunulmaz: `<veri>/son-islem/ozgun/` altına kopyalanır; tüm iş kopya üzerinde yapılır.

## 2. Sor

Tek ekranda:

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Görünüm hangi ayarda olsun? | Ayar | Gerçekçi (Önerilen) · Sunum | Hayır |
| Kare hangi ışıkta? | Işık | Gündüz (Önerilen) · Kapalı · Altın saat · Blue hour | Hayır |
| Referans var mı? | Referans | Kütüphanedekiler (Önerilen) · Müşteri verdi · Benim ekleyeceklerim var · Yok | Evet |
| Bu projenin görüntüleri dış servislere yüklenebilir mi? | Yükleme | Evet · Yalnızca Adobe · Hayır | Hayır |

- **Işık:** tablodaki şıklar örnektir. İlk şık kareden kestirdiğin ölçüm ailesidir, ötekiler ona en çok benzeyen üçü: gündüz, kapalı, sis, altın saat, blue hour, gece, kar. Kareler farklı ışıktaysa kestirimlerini listele, bir kez teyit et.
- Altın saat, gece ve karda doygunluk sınırı yoktur: sonuç YARGILANMADI çıkar, kararı göz verir. Bunu baştan söyle.
- **Yükleme:** açıklaması ve karta yazılışı `flow/soru-akisi.md`, "Tur 6" içindedir. "Hayır" denirse iş, ölçüm ve sorun raporuyla biter; kare olduğu gibi kalır.

## 3. Ölç ve adlandır

```
python "<skill>/tools/measure_frame.py" "<kare>" --aile <aile> --ayar <ayar>
```

Kareyi `references/real/` içindeki en yakın örnekle yan yana koy. Sorunu adlandır (`gates/14-son-islem.md`, "Sorunu adlandır" tablosu) ve hangi basamağın çözeceğini söyle.

Ölçüm GEÇTİ ya da SINIRDA ise ve belirgin bir sorun adlandıramıyorsan bunu söyle: "Bu kare sınırların içinde; manipülasyon gerekmiyor olabilir." Kararı kullanıcı verir.

## 4. Maske durumu

Sadakat kontrolünün gücü eldeki dosyalara bağlıdır. Unreal maskesi yoksa ikinci ya da üçüncü basamaktan önce kareden bir mimari maskesi çıkar (Adobe bağlayıcısının seçim aracıyla, denenmedi; neyin beyaz olacağı `policies/son-islem.md`, "Binayı geri koyma"), kullanıcıya göster ve onaylat. Durumu açıkça söyle:

| Elde olan | İkinci ve üçüncü basamakta | Karta ve rapora |
|---|---|---|
| Unreal'den çıkan maske | Bina özgün kareden geri konur, aynı kaldığı ölçülür (Kapı 14, adım 5) | Puan ve fark |
| Görüntüden çıkarılıp onaylanan maske | Aynısı; kenar uyumu gözle de kontrol edilir | "görüntüden çıkarılan maskeyle" |
| Onaylı maske yok | **Geri bindirme yapılamaz,** ama tüm görüntüye izin verilir. Sonuç "gözle kontrol"dür, kararı kullanıcı verir | "geri bindirme yapılamadı; binanın değişmediği ölçülemedi" |

Birinci basamak geometriye dokunmaz, maske gerektirmez.

Onaylı maske yokken:

- Kullanıcıya uygulamadan önce bir kez söylenir: mimari yeniden üretilecek; ayrıntılar (pencere bölmeleri, derz, korkuluk) değişebilir.
- Kapı 14'ün 5. adımı yerine şu komut çalışır. Sonucu YARGILANMADI olur: puan kareyi ne geçirir ne reddeder, şüpheli yerler kutuyla işaretlenir. En-boy oranı farklıysa (ÖLÇÜLEMEDİ) ya da bina gözle kaymışsa Kapı 14 adım 5 tablosundaki gibi yeniden üret.

  ```
  python "<skill>/tools/overlay_check.py" "<özgün>" "<işlenmiş>" "<bindirme.png>"
  ```

- İşaretlenen her yer özgün ve işlenmiş haliyle, gerçek boyutunda yan yana gösterilir; kullanıcı pencere sayısı, cephe oranı ve malzeme desenini kendi gözüyle de kontrol eder.

## 5. Yöntem sorusu

`policies/son-islem.md`, "Akış" bölümündeki sorular aynen. Kare Unreal'den gelmediyse Yöntem sorusunun son iki şıkkı yerine tek şık konur: "Olduğu gibi bırak". "Unreal'de düzelt" seçilirse projenin yerini iste ve C yolunu ekle; proje elde yoksa o şıkkı gösterme.

## 6. Uygula, kontrol et, göster

`gates/14-son-islem.md` içindeki 4 ile 7. adımlar; oradaki "ana görüntü" burada özgün karedir. Her denemeden sonra yeniden ölçüm; manipülasyon bir sınırı bozduysa geçmez.

Dosyalar: aracın ham çıktısı `<veri>/son-islem/<kare>_ham.png`, sonuç `<veri>/son-islem/<kare>_islenmis.png`, bindirme görseli `<veri>/kiyas/14-<kare>-bindirme.png`. Birden fazla deneme yapılırsa her biri saklanır (`-2`, `-3`); kullanıcı seçer.

## 7. Teslim

Kapı 15'in dosya ve ölçüm kontrolleri (eksiksizlik, çözünürlük, son ölçüm, doğru sürüm, sadakat, haklar, yabancı içerik, renk). Çıktı çözünürlüğü özgün kareden düşük olamaz; araç daha küçük görüntü döndürdüyse söyle ve büyüt (Kapı 14, adım 5). Paket yalnızca `gorseller/` klasörüdür; müşteri raporu istenirse hazırlanır, sen kısa iç raporu yaz.

İş, Kapı 15'in proje sonu kaydıyla kapanır; skill klasöründe kaydedilmemiş değişiklik varsa listelenir, onayla kaydedilip gönderilir (SKILL.md, "Skill'in bakımı").

## Sınırlar

- Tam otomatikte üçüncü basamak uygulanmaz (`policies/tam-otomatik.md`); kare `insan-gozu-gerekli` olur. Görüntüden çıkarılan maske onaylanamadığı için ikinci basamak da bekler.
- Yükleme izni, hesap ayarı ve günlük kaydı: `policies/son-islem.md`, "Dış servise yükleme".
- Kare Unreal'den geliyorsa ve sorun Unreal'de çözülebilecek türdense (eşik altı doku, yanlış güneş yönü) söyle: manipülasyon bu kareyi kurtarır, ama bir sonraki karede sorun yine çıkar.

## Kayıt

Kartın manipülasyon kayıtları tablosu Kapı 14'teki gibi doldurulur. Kare Unreal'den geliyorsa neden hata kataloğuna da yazılır. Rapor `raporlar/14-son-islem-<tarih>.md`.
