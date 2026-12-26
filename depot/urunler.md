# Depo: ürünler

Skill'in kullanabileceği hazır ürünler. Sınıf:

- **zorunlu:** yeni kurulan her sahnede kullanılır; denemede bozuk çıkarsa onayla, yalnızca o iş için yedeği. Hazır sahnedeki ürün korunur (`policies/sadakat.md`, "Mevcut sahne").
- **tercihli:** uygun olduğunda ilk seçenek.
- **opsiyonel:** kullanıcıya sorulur.

Terfi kuralı: onaylanmış bir projede kullanılan ürün tercihli **adayı** olur ve kullanım notuna `proje_kodu` ile "kullanıldı, onaylandı" yazılır; sınıfı yalnızca stüdyo onayıyla değişir.

Render yolu sütunları deneme sahnesinde denenip doldurulur: `uygun`, `kısmen` (notuyla) ya da `uygun değil`. Test edilmemiş ürün kullanılabilir, ama sahne kurulmadan önce her iki yolda birer deneme karesi alınır ve sonuç buraya yazılır (Kapı 2).

"Uygulama içinde dağıtım": ürün, müşteriye verilen gezilebilir uygulamanın içinde dağıtılabilir mi? `evet`, `hayır` ya da `bakılmadı`. Lisans metni okunmadan `bakılmadı` değişmez.

"stüdyo seçecek" yazan rol, ihtiyaç doğan ilk projede Kapı 2'de sorulur; seçilen ürün ve kaynağı satırına yazılır, bir daha sorulmaz. Sınıfı stüdyo onaylayana kadar `-` kalır.

| Kod | Rol | Ürün | Kaynak | Sınıf | Path Tracer | Lumen | Uygulama içinde dağıtım | Kullanım notu |
|---|---|---|---|---|---|---|---|---|
| GK-01 | Gökyüzü | Ultra Dynamic Sky | Fab | zorunlu | test edilmedi | test edilmedi | bakılmadı | Ana gökyüzü ve gün döngüsü sistemi. Sahnede tek ana sistem olur |
| AT-01 | Atmosfer | EasyAtmos | Fab | tercihli | test edilmedi | test edilmedi | bakılmadı | Yalnızca kullanıcı isterse, tek kareli kahraman render'da; Ultra Dynamic Sky ile aynı anda ana sistem olmaz |
| HV-01 | Sis | EasyFog | Fab | tercihli | test edilmedi | test edilmedi | bakılmadı | Sis ve puslu sabah profilleri; ana sistemin üzerine eklenir |
| HV-02 | Yağmur | EasyRain | Fab | tercihli | test edilmedi | test edilmedi | bakılmadı | Yalnızca yağmur yağan kare istenirse; ıslak zemin malzemeden gelir (Kapı 4) |
| HV-03 | Kar | EasySnow | Fab | tercihli | test edilmedi | test edilmedi | bakılmadı | Kar profili |
| AR-01 | Arazi | Brushify | Fab | tercihli | test edilmedi | test edilmedi | bakılmadı | Parsel dışı arazi |
| YL-01 | Yol | Road Creator Pro | Fab | tercihli | test edilmedi | test edilmedi | bakılmadı | Yol, kaldırım, bordür |
| SU-01 | Su | Fluid Flux | Fab | tercihli | test edilmedi | test edilmedi | bakılmadı | Havuz, süs havuzu, su öğesi; Kapı 6'da kurulur |
| AS-01 | Ateş | Realistic Fire VFX | Fab | tercihli | test edilmedi | test edilmedi | bakılmadı | Şömine, ateş çukuru; Kapı 8'de kurulur |
| PZ-01 | Çim | Kentucky Bluegrass | Fab | zorunlu | test edilmedi | test edilmedi | bakılmadı | Yer örtücü katmanı |
| PZ-02 | Yonca | White Clover v1.2 | Fab | tercihli | test edilmedi | test edilmedi | bakılmadı | Çime karışım; tekdüzeliği kırar |
| PZ-03 | Çit | Hedges Bundle Pack | Fab | tercihli | test edilmedi | test edilmedi | bakılmadı | Çalı katmanı |
| PZ-04 | Ağaç | Nanite Wind Tree, taranmış Olea europaea (zeytin) | Fab | tercihli | test edilmedi | test edilmedi | bakılmadı | Konya ikliminde yetişmez; yalnızca stüdyo ya da müşteri isterse ya da projenin iklimi uygunsa |
| PZ-05 | Orman | MAWI Broadleaf Forest Biome | Fab | tercihli | test edilmedi | test edilmedi | bakılmadı | Yaprak döken ağaçlar; orta ve uzak plan |
| PZ-06 | Orman | MAWI Conifer Forest Biome | Fab | tercihli | test edilmedi | test edilmedi | bakılmadı | İğne yapraklı ağaçlar; orta ve uzak plan |
| PZ-07 | Orman | MAWI Redwood Forest Biome | Fab | tercihli | test edilmedi | test edilmedi | bakılmadı | Konya ikliminde kullanılmaz; yalnızca stüdyo ya da müşteri isterse ya da projenin iklimi uygunsa |
| PZ-08 | Yakın plan ağaç | stüdyo seçecek | - | - | - | - | - | Kapı 6; ön plana girecek kadar ayrıntılı, projenin iklimine uygun |
| IN-01 | İnsan | stüdyo seçecek | - | - | - | - | - | Kapı 9; durağan ve hareketli |
| TA-01 | Araç | stüdyo seçecek | - | - | - | - | - | Kapı 9 |
| ES-01 | Dış mekân eşyası | stüdyo seçecek | - | - | - | - | - | Kapı 9; balkon, teras, bahçe |
| SK-01 | Sokak öğesi | stüdyo seçecek | - | - | - | - | - | Kapı 3 ve 9; yerel öğeler |
| IS-01 | Armatür ve ışık dosyası | stüdyo seçecek | - | - | - | - | - | Kapı 8 |
| PA-01 | Pencere arkası | stüdyo seçecek | - | - | - | - | - | Kapı 4; perde ve sığ iç hacim |
| DK-01 | Doku | Poliigon (sınırsız üyelik) | Poliigon | zorunlu | uygun | uygun | bakılmadı | Tüm yüzey dokularında ilk kaynak; yakın plan en az 4K. Normal haritasının yeşil kanalı Unreal'de çevrilir (Poliigon'un yardım sayfası; denenmedi) |
| AM-01 | Ana malzeme yapısı | henüz kurulmadı | Kendi üretim | - | - | - | - | Kapı 4; ilk projede kurulan şablonun yeri buraya yazılır |

Bekleyen: stüdyonun vereceği ek zorunlu ürün listesi ve "stüdyo seçecek" rollerinin ürünleri.
