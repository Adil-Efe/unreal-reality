# Depo: ürünler

Skill'in kullanabileceği hazır ürünler. Sınıf: **zorunlu** (her zaman kullanılır), **tercihli** (uygun olduğunda ilk seçenek), **opsiyonel** (kullanıcıya sorulur).

Terfi kuralı: onaylanmış bir projede kullanılan ürün tercihli olur; zorunlu sınıfa yalnızca stüdyo kararıyla girer.

Render yolu sütunları test sahnesinde denenip doldurulur: `uygun`, `kısmen` (notuyla) ya da `uygun değil`. Test edilmemiş ürün kullanılabilir, ama ilk kullanımda her iki yolda birer deneme karesi alınır ve sonuç buraya yazılır.

| Kod | Rol | Ürün | Kaynak | Sınıf | Path Tracer | Lumen | Kullanım notu |
|---|---|---|---|---|---|---|---|
| GK-01 | Gökyüzü | Ultra Dynamic Sky | Fab | zorunlu | test edilmedi | test edilmedi | Ana gökyüzü ve gün döngüsü sistemi. Sahnede tek ana sistem olur |
| AT-01 | Atmosfer | EasyAtmos | Fab | tercihli | test edilmedi | test edilmedi | Yalnızca tek kareli kahraman render'da; Ultra Dynamic Sky ile aynı anda ana sistem olmaz |
| HV-01 | Sis | EasyFog | Fab | tercihli | test edilmedi | test edilmedi | Sis ve puslu sabah profilleri; ana sistemin üzerine eklenir |
| HV-02 | Yağmur | EasyRain | Fab | tercihli | test edilmedi | test edilmedi | Yağmur ve ıslak zemin profilleri |
| HV-03 | Kar | EasySnow | Fab | tercihli | test edilmedi | test edilmedi | Kar profili |
| AR-01 | Arazi | Brushify | Fab | tercihli | test edilmedi | test edilmedi | Parsel dışı arazi |
| YL-01 | Yol | Road Creator Pro | Fab | tercihli | test edilmedi | test edilmedi | Yol, kaldırım, bordür |
| SU-01 | Su | Fluid Flux | Fab | tercihli | test edilmedi | test edilmedi | Havuz, süs havuzu, su öğesi |
| AS-01 | Ateş | Realistic Fire VFX | Fab | tercihli | test edilmedi | test edilmedi | Şömine, ateş çukuru |
| PZ-01 | Çim | Kentucky Bluegrass | Fab | zorunlu | test edilmedi | test edilmedi | Yer örtücü katmanı |
| PZ-02 | Yonca | White Clover v1.2 | Fab | tercihli | test edilmedi | test edilmedi | Çime karışım; tekdüzeliği kırar |
| PZ-03 | Çit | Hedges Bundle Pack | Fab | tercihli | test edilmedi | test edilmedi | Çalı katmanı |
| PZ-04 | Ağaç | Nanite Wind Tree, taranmış Olea europaea (zeytin) | Fab | tercihli | test edilmedi | test edilmedi | Konya ikliminde yetişmez; yalnızca müşteri isterse ya da uygun iklimde |
| PZ-05 | Orman | MAWI Broadleaf Forest Biome | Fab | tercihli | test edilmedi | test edilmedi | Yaprak döken ağaçlar; orta ve uzak plan |
| PZ-06 | Orman | MAWI Conifer Forest Biome | Fab | tercihli | test edilmedi | test edilmedi | İğne yapraklı ağaçlar; orta ve uzak plan |
| PZ-07 | Orman | MAWI Redwood Forest Biome | Fab | tercihli | test edilmedi | test edilmedi | Konya ikliminde kullanılmaz |
| DK-01 | Doku | Poliigon (sınırsız üyelik) | Poliigon | zorunlu | uygun | uygun | Tüm yüzey dokularında ilk kaynak; yakın plan en az 4K |

Bekleyen: stüdyonun vereceği ek zorunlu ürün listesi.
