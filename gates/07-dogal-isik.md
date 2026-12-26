# Kapı 7: Doğal ışık ve atmosfer

**Katman:** ışık. **Soru:** sahne, seçilen saatte ve havada gerçekten böyle mi aydınlanırdı?

Bu kapıya kadar her şey nötr muayene ışığında yargılandı. Şimdi karttaki hava profilleri uygulanır. Her profil için kapı ayrı ayrı geçilir; güneşi ufkun altında olanlar (P05, P06, P08) burada kurulur, Kapı 8'de yargılanır.

## Giriş koşulu

Kapı 6 geçildi. Kartta en az bir hava profili, `konum`, `kuzey`, `ana_cephe` ve `mevsim` var.

Mevcut sahnenin ışığı güneşin yeri değişmeden iyileştiriliyorsa bu dört alan aranmaz; "Güneş doğruluğu" satırına ÖLÇÜLEMEDİ yazılır, güneş taşınmaz. Işık korunuyorsa yine `konum`, `kuzey`, `ana_cephe` ve `mevsim` aranmaz, ışığa dokunulmaz; kare, karttaki profil satırının ailesiyle ölçülür. Işık değişecek ya da yanına yeni profil kurulacaksa bugünkü hali önce `UR_Isik_mevcut` adıyla saklanır (adım 8).

## Yapılacaklar

1. **Profili oku:** `profiles/hava-profilleri.md` içindeki tanım (güneş yüksekliği aralığı, gökyüzü durumu, atmosfer, yardımcı ürün, ölçüm ailesi) ve varsa profile özgü kural.
2. **Güneşi hesapla, elle koyma.** İlk komut profilin o gün tuttuğu saatleri ve önerilen saati, ikincisi seçilen saatte güneşin yönünü ve yüksekliğini verir:

   ```
   python "<skill>/tools/sun_position.py" --enlem 37.87 --boylam 32.49 --mevsim yaz --profil P01 --cephe 200
   python "<skill>/tools/sun_position.py" --enlem 37.87 --boylam 32.49 --mevsim yaz --saat 17:30 --cephe 200
   ```

   Enlem ve boylam karttaki `konum` alanından, `--cephe` karttaki `ana_cephe` alanının derecesinden gelir; müşteri tarih verdiyse `--mevsim` yerine `--tarih 2026-07-15` yazılır. Yön gerçek kuzeye göredir: güneşi sahneye karttaki `kuzey` alanını hesaba katarak koy. Karta gerçek tarih ve saati yaz. Mevsim tarihleri ve o gün tutmayan profil (çıkış kodu 1) için `profiles/hava-profilleri.md`, "Ortak kurallar".
3. **Cephe uyumunu kontrol et.** Ana cephe bu saatte güneş alıyor mu, yandan mı alıyor, tamamen gölgede mi? Aynı çıktıdan oku, karta yaz. Stüdyo kütüphanesinin gösterdiği hedef: ışık **yandan ve alçaktan** gelir, cephede uzun gölge ve yaprak gölgesi olur. Çıktıdaki "cepheye en uygun saat" önerilen saatten farklıysa onu kullan ve söyle; saat profilin aralığı dışına çıkmaz.
   - Gölgede kalan cephe uyarısı hava seçilirken bir kez verilir (`flow/soru-akisi.md`, Tur 4), burada yinelenmez.
   - O sırada kuzey ya da ana cephe bilinmediği için verilmediyse şimdi, oradaki öneri sırasıyla bir kez ver. Saati sessizce değiştirme.
4. **Ana sistemi kur.** Yeni kurulan sahnede Ultra Dynamic Sky tek ana sistemdir; gökyüzü, güneş, bulut ve gün döngüsü ondan gelir. Mevcut sahnenin kendi gökyüzü sistemi korunur, yalnızca ayarları değişir; Ultra Dynamic Sky'a geçiş ancak ayrı bir iş olarak onaylandıysa yapılır (`policies/sadakat.md`, "Mevcut sahne"). Profil tablosunda yardımcı ürün yazıyorsa ana sistemin üzerine eklenir; ana sistemin kendi yağmuru ve karı kapalı tutulur, parçacık yalnızca Easy ürününden gelir. EasyAtmos yalnızca tek kareli kahraman render için ve ana sistemle çakışmayacak şekilde. Sahnede aynı işi yapan iki sistem bırakma.
5. **Fiziksel değerler.** Güneş ve gökyüzü şiddeti fiziksel birimlerle; pozlama fiziksel kamera değerleriyle (enstantane, diyafram, duyarlılık) ayarlanır. Otomatik pozlama kapalı ya da dar aralıkta: kareden kareye parlaklık oynamaz. Beyaz dengesi profil başına bir kez ayarlanır ve sabit kalır.
6. **Atmosfer derinliği.** Uzak nesneler hafifçe soluklaşır ve mavileşir; pus profile göre. Uzak ile yakın arasında hiç fark yoksa sahne maket gibi durur.
7. **Özel durumlar.** Islak zemin ve kar, ana malzemelerdeki `Islaklik` ve `Kar` ayarlarıyla açılır (`gates/04-malzeme.md`); ayrı malzeme yaratılmaz. Hazır ürün (yol, çim, ağaç) kendi ayarıyla ıslatılır ya da karlanır, ayarı yoksa rapora yazılır. Islak zeminde su birikintileri çukur yerlerde toplanır. Mevsim bitkiyle gelir: profilin mevsimindeki peyzaj katmanı (`UR_Peyzaj` ya da `UR_Peyzaj_<mevsim>`) görünür, öteki gizlenir (Kapı 6).
8. **Işık durumunu sakla.** Profil kurulur kurulmaz, onayı beklemeden, `UR_Isik_P01` gibi bir adla (aynı profil iki mevsimde istendiyse `UR_Isik_P01_kis`; kıyas dosyalarına da aynı ek) ön ayar (değer listesi) olarak sakla: gökyüzü ve yardımcı ürün ayarları, güneşin yeri, pozlama, beyaz dengesi, `Islaklik`, `Kar`, yapay ışıkların açık ya da kapalı oluşu, görünen mevsim bitkisi. Alt seviye yalnızca lamba ve bitki nesneleri için kullanılır.
   - Adını karta, değerlerini kapı raporuna tablo olarak yaz; bunlar yazılmadan sonraki profile geçme.
   - Kullanıcının onayı durumu kilitler. Profil değiştirmek kayıtlı durumu çağırmaktır; ışık göz kararıyla yeniden kurulmaz.
   - Ön ayarın Unreal'de nasıl kaydedilip çağrılacağı denenmedi; çağırma çalışmazsa değerleri rapordaki tablodan gir.
9. **Gün eğrisi** (sunum modu ve dijital ikiz): profiller tek bir gün döngüsünün duraklarıdır. Duraklar arası geçişte güneş, gökyüzü ve pozlama birlikte ve sıçramadan değişir. Sıra ve ışıkların ne zaman yanacağı: `profiles/hava-profilleri.md`, "Gün eğrisi".

Her şey `UR_Isik` katmanına gider.

### Güneşi ufkun altında olan profiller (P05, P06, P08)

Lambaları zaten yanan mevcut sahnede Kapı 8 yürümeyecekse bu bölüm uygulanmaz: kare burada ölçülür, sorulur ve satır `gecti` olur.

Burada yalnızca güneşin yeri, gökyüzü ve atmosfer kurulur, güneş doğruluğu denetlenir ve ışık durumu saklanır. Gökyüzü karesi yalnızca bilgi için gösterilir ("lambalar Kapı 8'de yanacak"): ölçülmez, soru sorulmaz. Karttaki satır `isik-bekliyor` olur. Ölçüm, pozlamanın kilitlenmesi ve gerçeklik sorusu Kapı 8'de, lambalar yanarken yapılır.

## Otomatik kontrol

Güneşi ufkun üstünde olan her profil için, kıyas kameralarından en az üç deneme karesi al (`recipes/render.md`, "Kare alma") ve ölç:

```
python "<skill>/tools/measure_frame.py" "<veri>/kiyas/07-KK1-P01-sonra.png" --aile gunduz --ayar gercekci
```

`--aile` profil tablosundaki ölçüm ailesi, `--ayar` karttaki `ayar` değeridir. Kartta `ikisi` yazıyorsa kapı `gercekci` ile geçilir; sunum sürümü aynı karenin ikinci tonudur, `--ayar sunum` ile ölçülür ve ek kare olarak gösterilir.

| Kontrol | Geçme koşulu |
|---|---|
| Sayısal sınırlar | Hiçbir karede KALDI yok |
| Patlama | Gökyüzü, güneş alan beyaz yüzeyler ve yansımalar ayrıntısını koruyor. Ölçümde kanal patlaması UYARI verirse güneş alan cepheye ve küçük lambalara gerçek boyutta bak: cephenin dokusu seçiliyor olmalı |
| Ezilmiş siyah | Gölgelerde ayrıntı seçiliyor |
| Güneş doğruluğu | Sahnedeki güneşin yönü ve yüksekliği `sun_position.py` çıktısıyla aynı (fark 1 dereceden az) |
| Gölge | Gölgeler yere değiyor (nesne ile gölgesi arasında boşluk yok); uzaklaştıkça yumuşuyor |
| Tek ana sistem | Gökyüzü ve güneşi yöneten tek sistem var |
| Pozlama tutarlılığı | Aynı profilde kameralar arası pozlama farkı en çok 1 stop (başlangıç değeri, ölçülmedi); iç ve dış birlikte görünen karede ikisi de okunuyor |
| Render yolu uyumu | Profildeki sis, bulut ve hava efektleri seçilen render yolunda beklendiği gibi görünüyor (Path Tracer'da hacimsel bulut ve sis kısmen desteklenir; deneme karesiyle doğrula) |
| Işık durumu | Her profilin durumu kayıtlı; başka bir duruma (tek profil varsa `UR_Muayene`) geçilip geri çağrılınca aynı görünüm geliyor |

Renk sıcaklığı ölçümü tavsiye niteliğindedir: UYARI verirse kıyasta gözle değerlendir.

## Referans kıyası

Aynı kıyas kamerasından önce (muayene ışığı) ve sonra (profil). Kaynaklar sırasıyla (hangisinin kıyas görseline gireceği `policies/olcum-ve-onay.md` bölüm 4'te):

1. **Gerçeklik:** `references/real/` içinde profile karşılık gelen klasör (gündüz: `daytime-clear`, `partly-cloudy`; kapalı: `overcast`; sis: `fog-city`; blue hour: `blue-hour-building`).
2. **Kalite hedefi:** `references/studio/render-exterior/` içinde aynı saat ve havadaki kare.
3. **Hava hedefi:** ilk ikisi yoksa ilgili Pinterest panosu. Bunlar aşırı doygundur; duyguyu gösterir, değeri değil.
4. Müşteri referansı varsa o.

Golden hour ve gece için gerçek fotoğraf eksik: kıyas stüdyo kütüphanesi ve müşteri referansıyla yapılır, sayısal sınır yalnızca patlama ve siyah için işler; gecede siyah ölçülmez. Bunu kullanıcıya söyle. Karda hiç sınır yoktur. Bu üç ışıkta patlama ya da siyah sınırı aşılmadıysa sonuç YARGILANMADI olur (`policies/olcum-ve-onay.md` bölüm 2).

## Soru

Güneşi ufkun üstünde olan her profil için: "Bu ışık ve hava istediğiniz gerçeklik seviyesine ulaştı mı?" (Evet · Hayır, şurası · Kısmen, devam et ama not al).

Kapı, bu profiller onaylanınca ve ötekiler `isik-bekliyor` yazılınca `gecti` olur.

## Kayıt

- Kartın hava profilleri tablosu: mevsim, gerçek tarih ve saat, cephe uyumu, ışık durumunun adı, durum. Onaylanan her profilden sonra kontrol noktası alınır.
- Atmosfer ve gökyüzü seçimleri varsayım defterine `serbest` olarak.
- Onaylanan profil ayarları, proje sonunda aday profil olarak önerilir.
- Rapor: `raporlar/07-dogal-isik-<tarih>.md`, profil başına ölçüm tablosu ve ışık durumunun değerleriyle.

## Sık hatalar

- Güneşi "güzel durduğu" yere elle koymak: gölgeler o konum ve tarihte imkânsız bir yöne düşer.
- Öğle ışığı: cephe düzleşir. Stüdyo kütüphanesindeki hiçbir kare öğlede değil.
- Sorunu doygunluğu ve kontrastı artırarak çözmek: Pinterest görünümü çıkar, gerçek fotoğraf değil.
- Gökyüzünü patlatmak ya da gölgeleri tamamen aydınlatmak.
- Hava sistemlerini üst üste açmak.
