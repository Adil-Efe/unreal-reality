# Unreal paketi: ışık, render, malzeme, bitki ve cephe araçları

Deneme sahnesinde işe yarayan ayarları her projede çalıştıran betikler (`tools/unreal/`). Kapı 4, 6, 7, 8, 10 ve 13 bunları kullanabilir; kapının ölçüsü ve onayı değişmez.

**Durum: aday.** Işık ve malzeme değerleri deneme sahnesinin 12. turundan gelir, kullanıcı o kareleri henüz onaylamadı. Betikler deneme sahnesinin dışında, boş bir projede (Unreal 5.8.4, Windows, RTX 5090) denendi; büyük ve gerçek bir projede denenmedi. Neyin denendiği son bölümdedir.

## Hazırlık

- Unreal projesinde açık olmalı: Python Editor Script Plugin, Movie Render Queue, Sequencer Scripting, Editor Scripting Utilities; Python uzaktan çalıştırma 127.0.0.1 adresinde. Gökyüzü için Ultra Dynamic Sky projede kurulu olmalı (`/Game/UltraDynamicSky`).
- Her betik karttaki `calisma_seviyesi` ile çalışır; başka seviye açıksa yazmadan durur. Müşterinin asıl seviyesi verilmez: önce kopyası açılır.
- Aynı anda tek Unreal ve tek render. İki editör açıksa bellek sistem belleğine taşar ve kare çok yavaşlar (C05); `render_frames.py` bu durumda 4K finali başlatmaz.
- Doku dosyaları depoda yoktur (lisans ve boyut); kit klasörünün yeri kullanıcıdan alınır.

## Sıra

| Adım | Komut (`<skill>/tools/unreal` içinde) | Ne yapar |
|---|---|---|
| 1 | `python ue.py --proje "<proje>" <betik.py> ad=değer` | Açık Unreal'de betik çalıştırır; `--ayri` pencere açmadan ayrı süreçte. Bilinen çökme nedenlerini göndermeden önce durdurur |
| 2 | `python ue.py --proje "<proje>" --ayri inside/import_textures.py klasor="<kit>/dokular"` | Dokuları `/Game/UR_Kit/Doku` altına alır |
| 3 | `python ue.py --proje "<proje>" --ayri inside/build_materials.py dosya="<skill>/tools/unreal/materials.json"` | 14 ana malzeme ve 82 türünü kurar; var olana dokunmaz |
| 4 | `python make_plants.py`, `python make_facade.py`, sonra `python import_models.py` | Çim, mazı, taş plak, doğrama ve perde modellerini üretir, altışarlı alır |
| 5 | `inside/place_plants.py`, `inside/place_facade.py` | Üretileni sahneye koyar |
| 6 | `python pick_cameras.py` | Kameraları önizler, benzerleri ve duvara ya da zemine bakanları eler, adayların ve elenenlerin levhasını yapar; seçimi levhaya bakarak Claude yapar |
| 7 | `python render_frames.py <cekim.json> --poz` | Her karenin pozunu ölçerek ayarlar |
| 8 | `python render_frames.py <cekim.json> --deneme` | Bakılacak küçük kareler |
| 9 | `python render_frames.py <cekim.json> --bitis 08:30` | Finaller; aynı komut yarım işi sürdürür |

Yalnızca ışık ve render istenen işte 2 ile 5 atlanır. Her betiğin başında kendi kullanımı yazar.

## Işık durumu

`light_states.json`: `UR_Isik_P01` (berrak ikindi), `UR_Isik_P05` (mavi saat), `UR_Muayene` (nötr denetim ışığı).

- Güneş saatle değil **yükseklikle** tanımlıdır; saati betik projenin konumundan ve tarihinden bulur. Akşam ışığı Konya'da 20.46'ya, İstanbul'da 21.11'e denk gelir (15 Temmuz).
- `kuzey`, kuzeyin Unreal'deki yaw açısıdır; karttan alınır, tahmin edilmez.
- Sahnedeki eski gökyüzü, güneş ve sınırsız pozlama hacimleri silinmez: `UR_ESKI` etiketi alıp gizlenir.
- `lamba_klasoru` verilirse o Outliner klasöründeki lambalar gündüz kapanır, akşam açılır. Lambanın ilk şiddeti etikete yazılır, `lamba_kati` hep o ilk değerin katıdır; klasör klasör de verilebilir: `{"UR/Lamba/Oda": 0.3, "UR/Lamba": 0.8}`. `gok_koru` verilirse sahnenin göğü ve güneşi kalır, yalnızca poz ve film ayarı kurulur.
- Sahnedeki sunum sekanslarının kamera kesmesi kapatılır; açık kalırsa render başka kameradan çıkar.

## Render

- Kare başına ham (2048 örnek, giderici kapalı) ve temiz (768, açık) kare alınır, `combine_frames.py` birleştirir (RK12). Cam içinde temiz kare kullanılır; camları `inside/glass.py` bulur (T37). Bütün pencereleri tek modelde toplanmış cephede maske çalışmaz.
- `--poz`, güneş battıktan sonra pozu durumdakinden daha aydınlık yapmaz; gök koyu kalır (T32).
- Kare sayısı çoksa örneği düşür: gece işinde önce tek kareyle süre ölç, `kare sayısı x süre` bitiş saatine sığmıyorsa `ham_ornek` ve `temiz_ornek` değerini yarıya indir ve özete yaz.
- Çöken kare ikinci kez hafif alınır (yarı örnek, uzak küçük bitkiler elenir); yine çökerse atlanır ve `insan-gozu-gerekli` yazılır. Toplam 5 çökmede iş durur.
- Süre sınırı ilk geçişte `kare_siniri` (1200 sn), sonra aynı türden en uzun geçişin 4 katıdır (en az 600 sn).
- `asiliyi_kapat` yalnızca betiğin kendi açtığı Unreal sürecini kapatabilir.
- `durum.jsonl` içindeki `tasan_gb` 0,5'i geçiyor ve kare yavaşsa ekran kartı belleği dolmuştur (C05).
- Malzeme taşındıktan sonra günlükte `Failed to compile Material` ara (T31).
- Lumen için `"yontem": "LUMEN"`; tek geçiş alınır.

## Neyin denendiği

| Parça | Boş projede | Gerçek projede |
|---|---|---|
| Boş projeyi betikle açma | Geçti, 17 sn (ilk açılış 97 sn) | Denenmedi |
| 28 doku, 14 ana malzeme, 81 tür | Geçti; cam ilk taşımada derlenmedi, düzeltildi | Denenmedi |
| Işık durumu: saat, eski ışıkları gizleme, lamba klasörü | Geçti; üç lamba, bir eski güneş ve bir gökyüzü | Denenmedi |
| Poz ayarı | Geçti; 3 kare banda girdi, geçiş başına yaklaşık 13 sn | Denenmedi |
| Deneme kareleri ve ölçüm | Geçti; 3 kare | Denenmedi |
| Bitki ve cephe üretme, içe alma, yerleştirme | Geçti; 27 model, 4.374 örnek, 26 parça | Denenmedi |
| Kamera eleme | Geçti; 7 kamera: 1 benzer, 2 tek yüzey, 4 aday | Denenmedi; yüzlerce kamerada süre bilinmiyor |
| Çökme kurtarma | Tek Unreal ile geçti: 4 kez kapatılıp açıldı, 4'ünde de ilk gidericili kare çıktı (ikisi 4K). İkinci Unreal açıkken takılmıştı (C05, C06). Unreal elle kapatıldı, gerçek çökme denenmedi | Denenmedi |
| 4K final (ham ve temiz birleştirme) | Geçti; tek Unreal ile tam örnek (2048 ve 768): gündüz 135 sn, akşam 139 sn. Ölçüm ikisinde de SINIRDA (geçmiş sayılır): kontrast düşük | Denenmedi |
| Final zinciri, gündüz ve akşam (1280 piksel) | Geçti; ölçüm iki karede de GEÇTİ | Denenmedi |
| Lumen yöntemi, film (çok kareli) | Denenmedi | Denenmedi |
| Ayar yolu (`tune_project.py`): tarama, uygulama, geri alma | Geçti: 34 malzemeden 21'i ayarlandı, 13'ünün sınıfı belirsiz kaldı ve dokunulmadı; geri alma birebir | Müşteri projesinde denenmedi. Deneme sahnesinin 1. aşama kopyasında geçti: 80 malzeme, 628 yüzey, 12 lamba; geri alınca 543 bileşenin ataması birebir ilk haline döndü |
| `gok_koru` (sahnenin kendi göğüyle) | Kurulumu hatasız çalıştı, kare alınmadı | Denenmedi |
