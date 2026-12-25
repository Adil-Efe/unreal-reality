# Kapı 10: Kamera

**Katman:** sunum. **Soru:** bu kareyi gerçek bir mimari fotoğrafçı çeker miydi?

## Giriş koşulu

Kapı 9 geçildi. Kartta çıktı türü, format ve hava profilleri var.

Reçeteler: `recipes/kamera.md` (durağan), `recipes/hareket.md` (film, sunum modu, dijital ikiz).

## Yapılacaklar

### Durağan kareler

1. **Aday üret.** Yapının sınırlarından, ana cephenin yönünden ve her hava profilinin güneş yönünden, her reçete için aday konum hesapla. Güneş kadraja göre yanda ya da arkada kalmalı.
2. **Önizleme al.** Her aday için düşük çözünürlüklü kare; reçete adıyla etiketle.
3. **Seçtir.** Önizlemeleri tek sayfada göster; kullanıcı seçer. Tam otomatikte reçete başına en yüksek puanlı aday seçilir (puan: düşey çizgiler dik, ana cephe ışıkta, kadrajı kapatan öğe yok, ön plan var).
4. **İnce ayar.** Seçilen kameralarda kadraj, odak mesafesi, alan derinliği.
5. **İki format.** Kartta "ikisi de" yazıyorsa her kahraman kamera için aynı konumdan iki ayrı kadraj kurulur: yatay ve dikey. Dikey kare yataydan kırpılmaz; kompozisyon yeniden kurulur ve ayrı render alınır.
6. **Adlandır ve kilitle.** `K01`, `K02`...; dikey karşılığı `K01D`. Onaylanan kamera kilitlenir ve karta yazılır. Kilitli kameranın konumu sonraki kapılarda değişmez.

### Hareketli çıktılar

- **Film:** `recipes/hareket.md` içindeki plan sırasına göre plan listesi çıkar (plan, reçete, süre, hareket), onaylat, sonra Sequencer'da kur.
- **Sunum modu ve dijital ikiz:** yürüyüş yolları ve durak noktaları; her durak bir durağan reçeteye karşılık gelir.

## Değişmez kurallar

- **Fiziksel kamera:** tam kare sensör (36 × 24 mm), gerçek odak uzaklıkları. 18 mm altı kullanılmaz.
- **Düşey çizgiler dik.** Kamera yukarı ya da aşağı eğilmez; yüksek yapı kadraja sığmıyorsa görüntü kaydırılır (sensör kaydırma) ya da kamera geri çekilir.
- **Yükseklik gerçek.** Göz hizası 1,6 m. Daha yüksek kamera için bir neden olmalı (karşı balkon, tepe, insansız hava aracı).
- **Kamera fiziksel olarak mümkün bir yerde.** Duvarın içinde, zeminin altında ya da komşu yapının içinde durmaz.
- **Alan derinliği ölçülü.** Geniş açılı mimari karede neredeyse her şey net; sığ alan derinliği yalnızca detay ve ön plan çerçeveli reçetelerde.
- **Pozlama fiziksel** ve Kapı 7'de belirlenen değerle tutarlı.

## Otomatik kontrol

| Kontrol | Geçme koşulu |
|---|---|
| Düşey çizgiler | Yapının düşey kenarları karede dik (sapma 0,5 dereceden az) |
| Odak uzaklığı | Reçetenin aralığında; hiçbiri 18 mm altında değil |
| Yükseklik | Reçetenin aralığında |
| Engel | Kameranın önünde merceğe çok yakın, istenmeyen nesne yok; kamera hiçbir nesnenin içinde değil |
| Ana cephe | Kahraman karelerde ana cephe kadrajın en az üçte birini kaplıyor ve ışık alıyor |
| Güneş | Güneş merceğe doğrudan bakmıyor (bilerek istenen ters ışık hariç) |
| Sahne kenarı | Hiçbir karede sahnenin bittiği yer ya da boş ufuk görünmüyor |
| Görünürlük güncellemesi | Envanterdeki önem sınıfları gerçek kameralara göre güncellendi; sınıfı "yakın"a yükselen yüzeylerin dokusu Kapı 4 eşiğini hâlâ geçiyor |
| Kamera eşleme | Müşterinin eski render'ı varsa aynı açıdan alınan kare `tools/overlay_check.py` ile karşılaştırıldı |
| Hareket | Yürüyüş hızı 1,2 ile 1,5 m/sn; kamera hiçbir yüzeyin içinden geçmiyor; plan süresi 3 ile 6 sn |

Son kontrol önemli: bu kapıda bir yüzey ilk kez yakından görülüyor olabilir. Eşiği geçmeyen doku çıkarsa Kapı 4 o yüzey için yeniden açılır.

## Referans kıyası

Seçilen karelerin küçük önizlemeleri tek sayfada. Yanına:

- `references/craft/architecture-photos/` ve `references/real/architecture-real/` (kadraj),
- `references/studio/` içinde aynı reçeteye karşılık gelen kare,
- Müşteri referansı varsa onun kadrajı.

## Soru

"Bu kareler projeyi doğru anlatıyor mu?" (Evet / Şunu değiştir / Şu açı eksik). Bu kapıda kadraj sorulur; gerçeklik Kapı 13'teki deneme render'ında sorulur.

## Kayıt

Kartın kameralar tablosu (kod, reçete, format, odak, yükseklik, durum); plan listesi `<proje>/unreal-reality/plan-listesi.md`; rapor `raporlar/10-kamera`.

## Sık hatalar

- Çok geniş açı: kenarlarda yapı esner, oranlar bozulur.
- Yukarı eğilmiş kamera: yapı geriye yatıyormuş gibi görünür.
- Her karede aynı yükseklik ve aynı açı.
- Dikey kareyi yataydan kırpmak.
