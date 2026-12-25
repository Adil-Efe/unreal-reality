# Kapı 7: Doğal ışık ve atmosfer

**Katman:** ışık. **Soru:** sahne, seçilen saatte ve havada gerçekten böyle mi aydınlanırdı?

Bu kapıya kadar her şey nötr muayene ışığında yargılandı. Şimdi karttaki hava profilleri uygulanır. Her profil için kapı ayrı ayrı geçilir.

## Giriş koşulu

Kapı 6 geçildi. Kartta en az bir hava profili, konum, kuzey ve mevsim var.

## Yapılacaklar

1. **Profili oku:** `profiles/hava-profilleri.md` içindeki tanım (güneş yüksekliği aralığı, gökyüzü durumu, atmosfer, yardımcı ürün, ölçüm ailesi).
2. **Güneşi hesapla, elle koyma.** Konum, tarih (mevsimden) ve saatten güneşin yönünü ve yüksekliğini hesapla. Karta gerçek tarih ve saati yaz.
3. **Cephe uyumunu kontrol et.** Ana cephe bu saatte güneş alıyor mu, yandan mı alıyor, tamamen gölgede mi? Stüdyo kütüphanesinin gösterdiği hedef: ışık **yandan ve alçaktan** gelir, cephede uzun gölge ve yaprak gölgesi olur. Ana cephe gölgedeyse kullanıcıya en yakın uygun saati öner; saati sessizce değiştirme.
4. **Ana sistemi kur.** Ultra Dynamic Sky tek ana sistemdir; gökyüzü, güneş, bulut ve gün döngüsü ondan gelir. Sis, yağmur ve kar profillerinde ilgili Easy ürünü üzerine eklenir. EasyAtmos yalnızca tek kareli kahraman render için ve ana sistemle çakışmayacak şekilde. Sahnede aynı işi yapan iki sistem bırakma.
5. **Fiziksel değerler.** Güneş ve gökyüzü şiddeti fiziksel birimlerle; pozlama fiziksel kamera değerleriyle (enstantane, diyafram, duyarlılık) ayarlanır. Otomatik pozlama kapalı ya da dar aralıkta: kareden kareye parlaklık oynamaz.
6. **Atmosfer derinliği.** Uzak nesneler hafifçe soluklaşır ve mavileşir; pus profile göre. Uzak ile yakın arasında hiç fark yoksa sahne maket gibi durur.
7. **Özel durumlar.** Islak zemin, kar ve sonbahar ana malzemelerdeki katmanlarla açılır (Kapı 4 ve 5'te kurulan parametreler); ayrı malzeme yaratılmaz. Islak zeminde su birikintileri çukur yerlerde toplanır.
8. **Gün eğrisi** (sunum modu ve dijital ikiz): profiller tek bir gün döngüsünün duraklarıdır. Duraklar arası geçişte güneş, gökyüzü ve pozlama birlikte ve sıçramadan değişir.

Her şey `UR_Isik` katmanına gider.

## Otomatik kontrol

Her profil için, aday kameralardan en az üç kare al ve ölç:

```
python tools/measure_frame.py <kare> --aile <profilin ailesi> --ayar <karttaki ayar>
```

| Kontrol | Geçme koşulu |
|---|---|
| Sayısal sınırlar | Hiçbir karede KALDI yok. SINIRDA çıkan kareler kıyasta ayrıca işaretlenir |
| Patlama | Gökyüzü, güneş alan beyaz yüzeyler ve yansımalar ayrıntısını koruyor |
| Ezilmiş siyah | Gölgelerde ayrıntı seçiliyor |
| Güneş doğruluğu | Sahnedeki güneş yönü hesaplanan değerle aynı |
| Gölge | Gölgeler yere değiyor (nesne ile gölgesi arasında boşluk yok); uzaklaştıkça yumuşuyor |
| Tek ana sistem | Gökyüzü ve güneşi yöneten tek sistem var |
| Pozlama tutarlılığı | Aynı profilde farklı kameralar arasında ortalama parlaklık makul aralıkta; iç ve dış birlikte görünen karede ikisi de okunuyor |
| Render yolu uyumu | Profildeki sis, bulut ve hava efektleri seçilen render yolunda beklendiği gibi görünüyor (Path Tracer'da hacimsel bulut ve sis kısmen desteklenir; deneme karesiyle doğrula) |

Renk sıcaklığı ölçümü tavsiye niteliğindedir: UYARI verirse kıyasta gözle değerlendir.

## Referans kıyası

Aynı kameradan önce (muayene ışığı) ve sonra (profil). Yanına sırasıyla:

1. **Gerçeklik:** `references/real/` içinde profile karşılık gelen klasör (gündüz: `daytime-clear`, `partly-cloudy`; kapalı: `overcast`; sis: `fog-city`; blue hour: `blue-hour-building`).
2. **Kalite hedefi:** `references/studio/render-exterior/` içinde aynı saat ve havadaki kare.
3. **Hava hedefi:** ilgili Pinterest panosu. Bunlar aşırı doygundur; duyguyu gösterir, değeri değil.
4. Müşteri referansı varsa o.

Golden hour ve gece için gerçek fotoğraf eksik: kıyas stüdyo kütüphanesi ve müşteri referansıyla yapılır, sayısal sınır yalnızca patlama ve siyah için işler. Bunu kullanıcıya söyle.

## Soru

Her profil için: "Bu ışık ve hava istediğiniz gerçeklik seviyesine ulaştı mı?" (Evet / Hayır, şurası / Kısmen).

## Kayıt

- Kartın hava profilleri tablosu: gerçek tarih ve saat, cephe uyumu, durum.
- Atmosfer ve gökyüzü seçimleri varsayım defterine `serbest` olarak.
- Onaylanan profil ayarları, proje sonunda aday profil olarak önerilir.
- Rapor: `raporlar/07-dogal-isik`, profil başına ölçüm tablosuyla.

## Sık hatalar

- Güneşi "güzel durduğu" yere elle koymak: gölgeler o konum ve tarihte imkânsız bir yöne düşer.
- Öğle ışığı: cephe düzleşir. Stüdyo kütüphanesindeki hiçbir kare öğlede değil.
- Sorunu doygunluğu ve kontrastı artırarak çözmek: Pinterest görünümü çıkar, gerçek fotoğraf değil.
- Gökyüzünü patlatmak ya da gölgeleri tamamen aydınlatmak.
- Hava sistemlerini üst üste açmak.
