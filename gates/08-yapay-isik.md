# Kapı 8: Yapay ışıklandırma

**Katman:** ışık. **Soru:** ışıklar gerçek armatürler gibi mi davranıyor?

Yapay ışık **blue hour'da, güneş tamamen kapalıyken** yargılanır; kusurunu en çok orada gösterir. Kartta blue hour ya da gece yoksa karttaki en karanlık profilde yargılanır.

## Giriş koşulu

Kapı 7 geçildi (P05, P06 ve P08 satırları `isik-bekliyor` olabilir). Kartta `yapay_isik` cevabı var.

- "Kurma" seçildiyse ve hiçbir profil blue hour ya da gece değilse: yalnızca pencere içleri ve varsa gündüz yanan ışıklar kontrol edilir (hafif geçiş). Kartta "Kurma" ile blue hour ya da gece birlikte duruyorsa (profil sonradan eklendiyse) hangisinin geçerli olduğunu bir kez sor.
- Gündüz profillerinde bile pencerelerin arkası dolu ve bir kısmı sıcak ışıklı olmalıdır; stüdyo kütüphanesindeki gündüz karelerinin hepsinde böyle.

## Sadakat

Referansta aydınlatma planı ya da armatür konumu varsa **kilitli**. Konum var ama armatür türü yoksa **yorumlanan**. Hiçbiri yoksa **serbest**: aşağıdaki kurallara göre tasarla, önizlemeyle onaylat.

## Kurallar

1. **Fiziksel birim.** Her ışık gerçek birimle (lümen ya da kandela) ve gerçek armatürün ışık dağılım dosyasıyla tanımlanır. Armatür ve dosyası Kapı 2'de seçilen üründen gelir; dosya yoksa genel dağılım kullanılır ve varsayım defterine yazılır. "Güzel durana kadar artır" yok. Başlangıç değerleri:

   | Armatür | Işık akısı | Not |
   |---|---|---|
   | Zemin ve basamak ışığı | 50 ile 200 lm | Alçak, aşağı dönük |
   | Duvar aplik | 300 ile 800 lm | Duvarı sıyırır |
   | Bahçe direği (alçak) | 300 ile 1000 lm | 1 m altı |
   | Sokak lambası | 5000 ile 15000 lm | 6 ile 10 m direk |
   | İç mekân tavan | 400 ile 1000 lm | Armatür başına |
   | Cephe yıkama | 1000 ile 3000 lm | Aşağıdan ya da yukarıdan sıyırma |

2. **Renk sıcaklığı.** Varsayılan 2700 ile 3000 K. Aynı sahnede armatürlerde en fazla üç farklı sıcaklık; pencereler ayrı gruptur, bu sayıma girmez (madde 6). Sokak lambası 3000 ile 4000 K olabilir. Mavi ya da renkli ışık yalnızca kullanıcı isterse.
3. **Işık duvarı sıyırır.** Yüzeye dik değil, paralele yakın gelir; doku böyle okunur.
4. **Karanlık korunur.** Işık havuzları arasında karanlık bırakılır. Her yeri aydınlatmak sahneyi düzleştirir.
5. **Kaynak görünmez, etkisi görünür.** Çıplak parlak nokta yerine aydınlanan yüzey. Görünen armatür varsa gövdesi modellidir ve parlaklığı yaydığı ışıkla tutarlıdır.
6. **Pencereler.**
   - Hepsi yanmaz: akşam karesinde yüzde 40 ile 70'i, gece yüzde 15 ile 40'ı. Gün batımından sonraki ilk üç saat akşam, sonrası gece sayılır.
   - Yananlar aynı parlaklıkta ve renkte değildir (2700 ile 4000 K arası karışım, farklı şiddet).
   - Arkasında bir şey vardır: perde, iç mekân ya da iç mekân izlenimi veren derinlik. Düz, tek renk parlayan pencere olmaz.
   - Işık, Kapı 4'te cam arkasına kurulan sığ hacmin içinden gelir; camın kendisi ışık yaymaz.
   - Dağılım rastgele ama doğal: merdiven boşluğu ve ortak alanlar yanık, bazı daireler tamamen karanlık.
7. **Denge.** Blue hour'da gökyüzü hâlâ aydınlık ve mavi; cephe aydınlatması onu bastırmaz. İkisi aynı karede, aynı pozlamada okunur.
8. **Çok sayıda ışık.** Çok sayıda gölgeli ışık gerekiyorsa ve Unreal sürümü destekliyorsa MegaLights kullan (denenmedi); Path Tracer karesiyle karşılaştırıp aynı göründüğünü doğrula.
9. **Ateş.** Şömine ya da ateş çukuru varsa bu kapıda, Kapı 2'de seçilen ürünle kurulur; ışığı da fiziksel birimle verilir.
10. **Işık durumu.** Lamba ve pencere değerleri Kapı 7'de saklanan duruma işlenir (`UR_Isik_P05`), yeni durum açılmaz.
    - `isik-bekliyor` profilde pozlama lambalar yanarken ayarlanır ve onayla kilitlenir.
    - Kapı 7'de onaylanmış profilde gökyüzüne ve pozlamaya dokunulmaz, yalnızca lamba ve pencere ışığı eklenir.
    - Gezilebilir çıktıda ışıkların ne zaman yanacağı: `profiles/hava-profilleri.md`, "Gün eğrisi".

Her şey `UR_Isik` katmanına gider.

## Otomatik kontrol

`isik-bekliyor` her profil için (yoksa karttaki en karanlık profil için), lambalar yanarken, kıyas kameralarından en az üç deneme karesi al ve profilin kendi ailesiyle ölç; `ikisi` ayarı Kapı 7'deki gibi işlenir:

```
python "<skill>/tools/measure_frame.py" "<veri>/kiyas/08-KK1-P05-sonra.png" --aile blue-hour --ayar gercekci
```

| Kontrol | Geçme koşulu |
|---|---|
| Birim | Fiziksel birim kullanmayan ya da yukarıdaki aralıkların 5 katından parlak ışık yok |
| Renk sıcaklığı | Armatürlerde en fazla üç farklı değer, hepsi 2200 ile 4500 K arasında (ateş ve kullanıcı istisnası hariç); pencereler sayıma girmez, 2700 ile 4000 K arasında |
| Gölge | Görünür gölge düşüren her ışığın gölgesi açık; ışık duvardan ya da zeminden sızmıyor |
| Havada ışık | Her ışığın bir armatürü ya da gizlendiği bir yer var; kaynağı belirsiz ışık yok |
| Pencere oranı | Yanan pencere oranı karenin saatine uyan aralıkta (madde 6); yananlar arasında şiddet ve renk farkı var |
| Sayısal sınırlar | Hiçbir karede KALDI yok |
| Denge | Blue hour karesinde gökyüzü bölgesi tam siyah ya da patlamış değil; aydınlatılan cephe okunuyor |
| Titreme | Hareketli çıktıda ışık ve gölge kareden kareye oynamıyor (Kapı 11 ayrıntılı ölçer) |
| Işık durumu | Güncellenen durum kayıtlı, geri çağrılınca aynı görünüm geliyor; kameralar arası pozlama farkı Kapı 7'deki sınırda |

## Referans kıyası

Ölçülen her profilde, aynı kıyas kameralarından önce (lambalar kapalı) ve sonra (yanık). Kaynaklar (gece için gerçek fotoğraf eksik, Kapı 7'deki not geçerli):

- `references/real/blue-hour-building/` (gerçeklik),
- `references/studio/render-exterior/hillside-residence.webp` (kalite hedefi: basamak ve duvar dibi ışıkları, karanlık aralıklar),
- `references/craft/lighting/` (ışığın duvarı sıyırması).

## Soru

- `isik-bekliyor` her profil için, lambalar yanarken: "Bu ışık ve hava, yanan lambalarla birlikte, istediğiniz gerçeklik seviyesine ulaştı mı?"
- Böyle profil yoksa bir kez: "Yapay ışıklandırma istediğiniz gerçeklik seviyesine ulaştı mı?"

Şıklar: Evet · Hayır, şurası · Kısmen, devam et ama not al.

## Kayıt

- Onaylanan profilin kart satırı `gecti` olur, ışık durumu kilitlenir; güncel değerler rapora yazılır, kontrol noktası alınır.
- Armatür seçimleri ve serbest yerleşimler varsayım defterine.
- Rapor: `raporlar/08-yapay-isik-<tarih>.md`.

## Sık hatalar

- Bütün pencerelerin aynı sarıyla yanması.
- Cepheyi projektörle yıkayıp gökyüzünü siyaha düşürmek.
- Armatürsüz, havada duran ışıklar.
- Gece karesini gündüz kadar aydınlık yapmak.
