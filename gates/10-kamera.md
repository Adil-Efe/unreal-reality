# Kapı 10: Kamera

**Katman:** sunum. **Soru:** bu kareyi gerçek bir mimari fotoğrafçı çeker miydi?

Kadraj iki adımda belli olur: taslaklar Kapı 1'in hemen sonunda seçilir, kilit bu kapıda verilir. Aradaki kapılar doku, çevre ve bitkiyi taslak kameraların gördüğü yere göre hazırlar.

## Giriş koşulu

Kapı 9 geçildi. Kartta `ciktilar` ve hava profilleri, kare ya da film isteniyorsa `teslim_olcusu` dolu. Durağan kare isteniyor ama Kameralar tablosunda teslim kamerası (taslak ya da sahnede hazır) yoksa önce "Taslak kareler" yürür.

Reçeteler: `recipes/kamera.md` (durağan), `recipes/hareket.md` (film, sunum modu, dijital ikiz).

## Taslak kareler

Kapı 1 geçilir geçilmez, nötr ve malzemesiz sahnede yürür; giriş koşulunu beklemez. C yolunda yeni kamera istenince de aynı adımlar geçerlidir. Yalnızca kadraj seçmek içindir: taslak kamera kilitlenmez, önce/sonra kıyasında kullanılmaz.

1. **Seti al.** Set Kapı 1'in sonunda sorulur, sorulmadıysa şimdi sor. Kullanıcı kare sayısını söylediyse set sorulmaz: o sayıya uyan reçeteleri sen öner. Aday yalnızca o setin reçeteleri için üretilir (`recipes/kamera.md`, "Hangi proje için hangileri").
2. **Güneşi hesaptan al,** sahneden değil. Cephe karttaki `ana_cephe` alanındadır; çıkan yön gerçek kuzeye göredir, sahneye `kuzey` alanıyla çevrilir. C yolunda sahnedeki ışık korunuyorsa güneş sahneden okunur.

   ```
   python "<skill>/tools/sun_position.py" --enlem 37.87 --boylam 32.49 --mevsim yaz --profil P01 --cephe 200
   ```

3. **Aday üret.** Yapının sınırlarından, ana cephenin yönünden ve her hava profilinin güneş yönünden, reçete başına en çok üç aday konum hesapla. Güneşli profillerde güneş kadraja göre yanda ya da arkada kalmalı.
4. **Önizleme al ve sırala.** Kare `teslim_olcusu` oranında, iki oran varsa yatay alınır (`recipes/render.md`, "Kare alma"). Ölçütler önem sırasıyla: kadrajı kapatan engel yok, ana cephe okunuyor, ön plan var.
5. **Seçtir.** Önizlemeleri reçete adıyla etiketle, numaralı tek levhada göster; kullanıcı numaraları yazar. Tam otomatikte proje türünün önerilen seti alınır ve her reçetede, setin istediği sayıda, sıranın başındaki adaylar seçilir.

   ```
   python "<skill>/tools/compare_sheet.py" --levha --cikti "<veri>/kiyas/01-taslak-levha.png" "<önizleme 1>" "<önizleme 2>" --etiket "R1 güneybatı" "R1 güneydoğu"
   ```

6. **Karta yaz.** Seçilen kamera `UR_Kamera` katmanına konur; Kameralar tablosunda sıradaki `K` kodunu ve `taslak` durumunu alır, `Işıklar` sütununa konumunun hesaplandığı profil yazılır.

## Yapılacaklar

### Durağan kareler

1. **Bitmiş sahnede bak.** Taslak kameralardan yeniden önizleme al. Kadraj tutmuyorsa (bitki kapatıyor, sahnenin kenarı görünüyor) yalnızca o reçete için "Taslak kareler" yinelenir.
2. **İnce ayar.** Seçilen kameralarda kadraj, odak mesafesi, alan derinliği; sahnede hazır bulunan kameranın yalnızca kopyasında (`policies/sadakat.md`, "Mevcut sahne").
3. **İki format.** `teslim_olcusu` hem yatay hem dikey oran içeriyorsa her kahraman kamera için aynı bakış ekseninden iki ayrı kadraj kurulur: yatay ve dikey. Dikey kare yataydan kırpılmaz; `recipes/kamera.md`, "Dikey kare" tarifiyle kurulur ve ayrı render alınır. Ana kare (kahraman kamera), R1 ile kurulan ya da kullanıcının işaretlediği kameradır; ikisi de yoksa çekim listesinde sorulur. Kullanıcı formatı kare kare söylediyse o geçerlidir, karşılığı kurulmaz.
4. **Çekim listesini çıkar.** Kameralar tablosundan: kare, ışık (`Işıklar` sütunu), format; altında toplam kare sayısı ve kaba süre. Öneri: her kamera tek ışıkta, karttaki her profil en az bir karede; ek ışık yalnızca seçilen ana karelerde. Gerçekçi ve sunum birlikte istendiyse kare sayısı değişmez. Süre bu projede alınmış deneme karelerinden hesaplanır (`recipes/render.md`, "Süre tahmini"); `sure_siniri` aşılıyorsa söyle.
5. **Onaylat ve kilitle.** Kamera taslaktaki kodunu korur (`K01`, `K02`...); dikey karşılığı `K01D`, kendi satırında. Onaylanan kamera kilitlenir ve karta yazılır. Kilitli kameranın konumu sonraki kapılarda değişmez. Onaylanan kadrajdan bir deneme karesi alınır ve bu kameranın "önce" karesi olarak saklanır: `kiyas/10-K01-P01-once.png`.

### Hareketli çıktılar

- **Film:** `recipes/hareket.md` içindeki plan sırasına göre plan listesi çıkar (plan, reçete, süre, hareket), onaylat, sonra Sequencer'da kur.
- **Sunum modu ve dijital ikiz:** yürüyüş yolları ve durak noktaları; her durak bir durağan reçeteye karşılık gelir. Duraklar da Kameralar tablosuna yazılır; yalnızca durak olanın `Işıklar` sütunu boş kalır (kare alınmaz). Düğmeleri Kapı 12'de kurulur (`gates/12-performans.md`, "Uygulamayı kur ve paketle").

## Değişmez kurallar

- **Fiziksel kamera:** tam kare sensör (36 × 24 mm; dikey karede çevrilir), gerçek odak uzaklıkları. 18 mm altı kullanılmaz.
- **Düşey çizgiler dik** (R4 ve R5 hariç). Kamera yukarı ya da aşağı eğilmez; yüksek yapı kadraja sığmıyorsa görüntü kaydırılır (sensör kaydırma) ya da kamera geri çekilir.
- **Yükseklik gerçek.** Göz hizası 1,6 m. Daha yüksek kamera için bir neden olmalı (karşı balkon, tepe, insansız hava aracı).
- **Kamera fiziksel olarak mümkün bir yerde.** Duvarın içinde, zeminin altında ya da komşu yapının içinde durmaz.
- **Alan derinliği ölçülü.** Geniş açılı mimari karede neredeyse her şey net; sığ alan derinliği yalnızca detay ve ön plan çerçeveli reçetelerde.
- **Pozlama fiziksel** ve Kapı 7'de ya da Kapı 8'de belirlenen değerle tutarlı.

## Otomatik kontrol

| Kontrol | Geçme koşulu |
|---|---|
| Düşey çizgiler | Kameranın eğim ve yana yatıklık değeri 0 (sapma 0,5 dereceden az); görüntüden ölçülmez. R4 ve R5 muaf, R4'te yalnızca yana yatıklık 0. Sahnede hazır bulunan eğik kamera kapıyı kapatmaz (`policies/sadakat.md`, "Mevcut sahne") |
| Odak uzaklığı | Reçetenin aralığında; hiçbiri 18 mm altında değil; uzun kenarın görüş açısı 90 dereceyi geçmiyor |
| Yükseklik | Reçetenin aralığında |
| Engel | Kameranın önünde merceğe çok yakın, istenmeyen nesne yok; kamera hiçbir nesnenin içinde değil |
| Ana cephe | Kahraman karelerde ana cephe kadrajın en az üçte birini kaplıyor ve okunuyor: güneşli profilde güneş ya da açık gökyüzüyle, güneşsiz profilde gökyüzü ya da yapay ışıkla |
| Güneş | Güneş merceğe doğrudan bakmıyor (bilerek istenen ters ışık hariç) |
| Sahne kenarı | Hiçbir karede sahnenin bittiği yer ya da boş ufuk görünmüyor |
| Görünürlük güncellemesi | Envanterdeki önem sınıfları gerçek kameralara göre güncellendi; sınıfı ya da gereken keskinliği (mercek, uzaklık, teslim ölçüsü) yükselen her yüzeyin dokusu Kapı 4'teki keskinlik eşiğini hâlâ geçiyor |
| Kamera eşleme | Müşterinin eski render'ı varsa aynı açıdan alınan önizleme onun üzerine bindirildi ve gözle bakıldı; puan koşulu yok |
| Gezinti | Gezilebilir çıktıda yürüyüş hızı 1,2 ile 1,5 m/sn; kamera hiçbir yüzeyin içinden geçmiyor |
| Film | Hız `recipes/hareket.md` tablosundaki aralıkta; plan süresi 3 ile 6 sn; kamera hiçbir yüzeyin içinden geçmiyor |

Görünürlük güncellemesi önemli: bu kapıda bir yüzey ilk kez yakından görülüyor olabilir. Eşiği geçmeyen doku çıkarsa Kapı 4 o yüzey için yeniden açılır.

## Referans kıyası

Seçilen karelerin önizlemelerini numaralı tek levhada göster (`tools/compare_sheet.py --levha`). Sohbette ayrıca, kadraj örneği olarak:

- `references/craft/architecture-photos/` ve `references/real/architecture-real/` (kadraj),
- `references/studio/` içinde aynı reçeteye karşılık gelen kare,
- Müşteri referansı varsa onun kadrajı.

Müşterinin eski render'ı varsa bindirme görseli:

```
python "<skill>/tools/overlay_check.py" "<eski render>" "<önizleme>" "<veri>/kiyas/10-K01-P01-bindirme.png" --yalniz-gorsel
```

## Soru

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Bu kareler projeyi doğru anlatıyor mu? | Kamera | Evet · Şunu değiştir · Şu açı eksik | Hayır |
| Çekim listesi böyle kalsın mı? | Çekim | Evet, kilitle · Ana karelere ek ışık ekle · Değiştireceklerim var | Hayır |

İkinci soru, kadrajlar onaylanınca çekim listesiyle birlikte sorulur; filmde "Plan listesi böyle kalsın mı?" olur, yalnızca gezilebilir çıktıda sorulmaz. Ortadaki şık filmde ve kartta tek hava profili varken gösterilmez. Bu kapıda kadraj sorulur; gerçeklik Kapı 13'teki deneme render'ında sorulur.

## Kayıt

Kartın Kameralar tablosu (bütün sütunlar); güncellenen önem sınıfları `envanter.md` içine; plan listesi `<veri>/plan-listesi.md`; rapor `raporlar/10-kamera-<tarih>.md`.

## Sık hatalar

- Çok geniş açı: kenarlarda yapı esner, oranlar bozulur.
- Yukarı eğilmiş kamera: yapı geriye yatıyormuş gibi görünür.
- Her karede aynı yükseklik ve aynı açı.
- Dikey kareyi yataydan kırpmak.
