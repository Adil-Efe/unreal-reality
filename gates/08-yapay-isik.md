# Kapı 8: Yapay ışıklandırma

**Katman:** ışık. **Soru:** ışıklar gerçek armatürler gibi mi davranıyor?

Yapay ışık **blue hour'da, güneş tamamen kapalıyken** yargılanır; kusurunu en çok orada gösterir.

## Giriş koşulu

Kapı 7 geçildi. Kartta `yapay_isik` cevabı var.

- "Kurma" seçildiyse ve hiçbir profil blue hour ya da gece değilse: yalnızca pencere içleri ve varsa gündüz yanan ışıklar kontrol edilir (hafif geçiş).
- Gündüz profillerinde bile pencerelerin arkası dolu ve bir kısmı sıcak ışıklı olmalıdır; stüdyo kütüphanesindeki gündüz karelerinin hepsinde böyle.

## Sadakat

Referansta aydınlatma planı ya da armatür konumu varsa **kilitli**. Konum var ama armatür türü yoksa **yorumlanan**. Hiçbiri yoksa **serbest**: aşağıdaki kurallara göre tasarla, önizlemeyle onaylat.

## Kurallar

1. **Fiziksel birim.** Her ışık gerçek birimle (lümen ya da kandela) ve gerçek armatürün ışık dağılım dosyasıyla tanımlanır. "Güzel durana kadar artır" yok. Başlangıç değerleri:

   | Armatür | Işık akısı | Not |
   |---|---|---|
   | Zemin ve basamak ışığı | 50 ile 200 lm | Alçak, aşağı dönük |
   | Duvar aplik | 300 ile 800 lm | Duvarı sıyırır |
   | Bahçe direği (alçak) | 300 ile 1000 lm | 1 m altı |
   | Sokak lambası | 5000 ile 15000 lm | 6 ile 10 m direk |
   | İç mekân tavan | 400 ile 1000 lm | Armatür başına |
   | Cephe yıkama | 1000 ile 3000 lm | Aşağıdan ya da yukarıdan sıyırma |

2. **Renk sıcaklığı.** Varsayılan 2700 ile 3000 K. Aynı sahnede en fazla üç farklı sıcaklık. Sokak lambası 3000 ile 4000 K olabilir. Mavi ya da renkli ışık yalnızca kullanıcı isterse.
3. **Işık duvarı sıyırır.** Yüzeye dik değil, paralele yakın gelir; doku böyle okunur.
4. **Karanlık korunur.** Işık havuzları arasında karanlık bırakılır. Her yeri aydınlatmak sahneyi düzleştirir.
5. **Kaynak görünmez, etkisi görünür.** Çıplak parlak nokta yerine aydınlanan yüzey. Görünen armatür varsa gövdesi modellidir ve parlaklığı yaydığı ışıkla tutarlıdır.
6. **Pencereler.**
   - Hepsi yanmaz: akşam karesinde yüzde 40 ile 70'i, gece yüzde 15 ile 40'ı.
   - Yananlar aynı parlaklıkta ve renkte değildir (2700 ile 4000 K arası karışım, farklı şiddet).
   - Arkasında bir şey vardır: perde, iç mekân ya da iç mekân izlenimi veren derinlik. Düz, tek renk parlayan pencere olmaz.
   - Dağılım rastgele ama doğal: merdiven boşluğu ve ortak alanlar yanık, bazı daireler tamamen karanlık.
7. **Denge.** Blue hour'da gökyüzü hâlâ aydınlık ve mavi; cephe aydınlatması onu bastırmaz. İkisi aynı karede, aynı pozlamada okunur.
8. **Çok sayıda ışık.** Çok sayıda gölgeli ışık gerekiyorsa ve Unreal sürümü destekliyorsa MegaLights kullan; Path Tracer karesiyle karşılaştırıp aynı göründüğünü doğrula.

Her şey `UR_Isik` katmanına gider.

## Otomatik kontrol

| Kontrol | Geçme koşulu |
|---|---|
| Birim | Fiziksel birim kullanmayan ya da yukarıdaki aralıkların 5 katından parlak ışık yok |
| Renk sıcaklığı | En fazla üç farklı değer; hepsi 2200 ile 4500 K arasında (kullanıcı istisnası hariç) |
| Gölge | Görünür gölge düşüren her ışığın gölgesi açık; ışık duvardan ya da zeminden sızmıyor |
| Havada ışık | Her ışığın bir armatürü ya da gizlendiği bir yer var; kaynağı belirsiz ışık yok |
| Pencere oranı | Yanan pencere oranı profilin aralığında; yananlar arasında şiddet ve renk farkı var |
| Sayısal sınırlar | Blue hour karelerinde `measure_frame.py --aile blue-hour` KALDI vermiyor; patlayan alan sınırın altında |
| Denge | Blue hour karesinde gökyüzü bölgesi tam siyah ya da patlamış değil; aydınlatılan cephe okunuyor |
| Titreme | Hareketli çıktıda ışık ve gölge kareden kareye oynamıyor (Kapı 11 ayrıntılı ölçer) |

## Referans kıyası

Blue hour'da, güneş kapalı, aynı kameralardan önce/sonra. Yanına:

- `references/real/blue-hour-building/` (gerçeklik),
- `references/studio/render-exterior/hillside-residence.webp` (kalite hedefi: basamak ve duvar dibi ışıkları, karanlık aralıklar),
- `references/craft/lighting/` (ışığın duvarı sıyırması).

## Soru

"Yapay ışıklandırma istediğiniz gerçeklik seviyesine ulaştı mı?" (Evet / Hayır, şurası / Kısmen).

## Kayıt

Armatür seçimleri ve serbest yerleşimler varsayım defterine; rapor `raporlar/08-yapay-isik`.

## Sık hatalar

- Bütün pencerelerin aynı sarıyla yanması.
- Cepheyi projektörle yıkayıp gökyüzünü siyaha düşürmek.
- Armatürsüz, havada duran ışıklar.
- Gece karesini gündüz kadar aydınlık yapmak.
