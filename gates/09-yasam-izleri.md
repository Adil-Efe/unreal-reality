# Kapı 9: Yaşam izleri

**Katman:** sunum. **Soru:** burada biri yaşıyor mu?

Araç, insan ve eşya hem ölçek duygusu verir hem sahneyi yaşayan hale getirir. Ama yanlış ölçekli ya da dizilmiş gibi duran figürler gerçekliği en hızlı bozan şeydir. **Az ve doğru, çok ve yanlıştan iyidir.**

## Giriş koşulu

Kapı 8 geçildi. Kartta `yasam_izleri` cevabı var. "Hiçbiri" seçildiyse yalnızca pencere arkaları, zorunlu sokak öğeleri ve araca ya da bitkiye bağlı izler ele alınır.

Buradaki her şey **serbest** sınıftadır ve `UR_Yasam` katmanına gider (yalnızca izler `UR_Eskitme` katmanına). Referansta mobilya ya da araç yerleşimi varsa o kilitlidir. İnsan, araç, eşya ve sokak öğesi Kapı 2'de seçilen ürünlerden gelir; orada vazgeçilen rol konmaz.

## Kurallar

### İnsan

- Boy 1,55 ile 1,90 m; çocuk varsa orantılı. Ayaklar yere basar, gölge yere değer.
- **Bir şey yapıyorlar:** yürüyor, oturuyor, konuşuyor, kapıdan giriyor. Kameraya bakan ya da boşlukta duran figür olmaz.
- Kıyafet mevsime ve saate uyar.
- Yoğunluk yere uygun: konut girişinde bir iki kişi, sosyal alanda küçük gruplar. Kalabalık yok.
- Ana öğe mimaridir: insan kadrajın odağına ya da ön plan ortasına konmaz, yüzü öne çıkmaz.
- **Kameraya 8 m'den yakında** insan yalnızca sırtı dönük ve kadrajın kenarında durur; daha uzakta yalnızca taranmış (gerçek kişiden tarama) figür kullanılır. 8 m başlangıç değeridir.
- **Gezilebilir çıktıda** (sunum modu, dijital ikiz): insanlar ya hareketlidir ya da uzak planda kalır. Yakında donmuş insan olmaz.
- **Hareketli çıktıda** canlandırma döngüsü dikiş yerinde sıçramaz.

### Araç

- Gerçek ölçü; tekerlekler yere basar, direksiyon düz ya da park açısında.
- Yola ve park yerine uygun yönde; yol ortasında ya da kaldırımda durmaz.
- Proje segmentine ve bölgeye uygun, güncel modeller; hepsi aynı marka, renk ya da aynı temizlikte değil.
- Kadrajı ya da ana cepheyi kapatmaz.
- Hafif yaşanmışlık: tam ayna gibi boya yok, camda hafif yansıma.
- Plaka ve marka amblemi okunmaz ya da kurgusaldır.

### Eşya

- **Balkon ve teras:** her balkon aynı olmaz. Bazısında masa ve sandalye, bazısında saksı, bazısı boş. Eşya balkonun ölçüsüne sığar.
- **Pencere arkası:** perde (yarı açık, farklı konumlarda), iç mekân izlenimi. Kapı 4 ve 8'de başlayan iş burada tamamlanır.
- **Sokak:** çöp kutusu ve konteyneri, bank, aydınlatma direği, tabela direği, rögar kapağı, doğalgaz kutusu; komşu yapılarda klima dış ünitesi. Gerçek sokakta bunlar vardır; `references/real/konya-street/` ile karşılaştır.
- **Giriş:** paspas, kapı numarası, zil paneli.
- Yazı içeren her öğe (tabela, numara) okunaklı ve anlamlıdır; anlamsız harf dizisi olmaz.

### Dağılım

- Simetrik ve eşit aralıklı dizme. Hafif düzensizlik: sandalye masaya tam hizalı değil, saksılar farklı boyda.
- Öğeler bir hikâye anlatır: açık bir kitap, bir bisiklet, masada iki bardak. Ama abartma; her karede bir iki ayrıntı yeter.
- Öğe sayısı kareye göre: detay karesinde çok ayrıntı, kuşbakışında yalnızca araç ve ağaç okunur.

### Araca ve bitkiye bağlı izler

En son, araçlar yerleşince eklenir: yolda, otopark girişinde ve park yerinde lastik izi ve yağ lekesi; ağaç altında koyulaşma ve yosun. Kapı 5'in kuralıyla: çıkartma (decal) olarak, yalnızca nedeni olan yerde, karttaki `eskitme` seviyesinde.

## Otomatik kontrol

| Kontrol | Geçme koşulu |
|---|---|
| Ölçek | İnsan boyu 1,55 ile 1,90 m; araç uzunluğu 3,5 ile 5,5 m (ticari araç hariç); kapı yüksekliğiyle orantılı |
| Zemine oturma | Havada ya da gömülü figür, araç, eşya yok |
| Çakışma | Hiçbir öğe duvarın, başka öğenin ya da bitkinin içinden geçmiyor |
| Tekrar | Aynı insan ya da araç modeli aynı karede iki kez görünmüyor; balkonların yarısından fazlası aynı düzende değil |
| Kadraj | Hiçbir öğe ana cepheyi ya da girişi kapatmıyor; 8 m'den yakında yüzü görünen insan yok (kıyas kameralarından ve karttaki taslak kameralardan) |
| Mevsim | Kıyafet ve eşya mevsimle tutarlı (kış karesinde güneş şemsiyesi yok) |
| Hareket | Gezilebilir çıktıda yakın planda durağan insan yok |
| Yazı | Görünen her yazı okunaklı ve anlamlı; plaka ve marka amblemi okunmuyor ya da kurgusal |
| İzler | Lastik ve yağ izi yalnızca aracın geçtiği ya da durduğu yerde, ağaç altı lekesi yalnızca ağaç altında |

## Referans kıyası

Kıyas kameralarından önce/sonra, ikisi de aynı kayıtlı ışık durumunda (karttaki ilk profil), deneme karesi olarak. Sohbette ayrıca göster: `references/real/konya-street/` (gerçek sokak yoğunluğu) ve `references/studio/render-exterior/` (eşyanın ölçülü kullanımı).

## Soru

"Sahne yaşayan bir yer gibi görünüyor mu?" (Evet · Fazla kalabalık · Fazla boş · Şurası yanlış).

## Kayıt

Eklenen öğe grupları varsayım defterine `serbest` olarak; rapor `raporlar/09-yasam-izleri-<tarih>.md`.

## Sık hatalar

- Kameraya bakan, poz veren insanlar.
- Bütün balkonlarda aynı masa ve iki sandalye.
- Ölçeği yüzde 10 büyük insan: yapı küçük görünür.
- Sahneyi doldurmak için rastgele serpilmiş araç ve figür.
