# Kapı 9: Yaşam izleri

**Katman:** sunum. **Soru:** burada biri yaşıyor mu?

Araç, insan ve eşya hem ölçek duygusu verir hem sahneyi yaşayan hale getirir. Ama yanlış ölçekli ya da dizilmiş gibi duran figürler gerçekliği en hızlı bozan şeydir. **Az ve doğru, çok ve yanlıştan iyidir.**

## Giriş koşulu

Kapı 8 geçildi. Kartta `yasam_izleri` cevabı var. "Hiçbiri" seçildiyse yalnızca pencere arkaları ve zorunlu sokak öğeleri kontrol edilir.

Buradaki her şey **serbest** sınıftadır ve `UR_Yasam` katmanına gider. Referansta mobilya ya da araç yerleşimi varsa o kilitlidir.

## Kurallar

### İnsan

- Boy 1,55 ile 1,90 m; çocuk varsa orantılı. Ayaklar yere basar, gölge yere değer.
- **Bir şey yapıyorlar:** yürüyor, oturuyor, konuşuyor, kapıdan giriyor. Kameraya bakan ya da boşlukta duran figür olmaz.
- Kıyafet mevsime ve saate uyar.
- Yoğunluk yere uygun: konut girişinde bir iki kişi, sosyal alanda küçük gruplar. Kalabalık yok.
- Ana öğe mimaridir: insan kadrajın odağına ya da ön plan ortasına konmaz, yüzü öne çıkmaz.
- **Gezilebilir çıktıda** (sunum modu, dijital ikiz): insanlar ya hareketlidir ya da uzak planda kalır. Yakında donmuş insan olmaz.
- **Hareketli çıktıda** canlandırma döngüsü dikiş yerinde sıçramaz.

### Araç

- Gerçek ölçü; tekerlekler yere basar, direksiyon düz ya da park açısında.
- Yola ve park yerine uygun yönde; yol ortasında ya da kaldırımda durmaz.
- Proje segmentine ve bölgeye uygun, güncel modeller; hepsi aynı marka, renk ya da aynı temizlikte değil.
- Kadrajı ya da ana cepheyi kapatmaz.
- Hafif yaşanmışlık: tam ayna gibi boya yok, camda hafif yansıma.
- Plaka ve marka amblemi okunaklı gerçek bir kişiye ya da markaya işaret etmez.

### Eşya

- **Balkon ve teras:** her balkon aynı olmaz. Bazısında masa ve sandalye, bazısında saksı, bazısı boş. Eşya balkonun ölçüsüne sığar.
- **Pencere arkası:** perde (yarı açık, farklı konumlarda), iç mekân izlenimi. Kapı 4 ve 8'de başlayan iş burada tamamlanır.
- **Sokak:** çöp kutusu, bank, aydınlatma direği, tabela direği, rögar kapağı, yangın musluğu. Gerçek sokakta bunlar vardır; `references/real/konya-street/` ile karşılaştır.
- **Giriş:** paspas, posta kutusu, kapı numarası, zil paneli.
- Yazı içeren her öğe (tabela, numara) okunaklı ve anlamlıdır; anlamsız harf dizisi olmaz.

### Dağılım

- Simetrik ve eşit aralıklı dizme. Hafif düzensizlik: sandalye masaya tam hizalı değil, saksılar farklı boyda.
- Öğeler bir hikâye anlatır: açık bir kitap, bir bisiklet, masada iki bardak. Ama abartma; her karede bir iki ayrıntı yeter.
- Öğe sayısı kareye göre: detay karesinde çok ayrıntı, kuşbakışında yalnızca araç ve ağaç okunur.

## Otomatik kontrol

| Kontrol | Geçme koşulu |
|---|---|
| Ölçek | İnsan boyu 1,55 ile 1,90 m; araç uzunluğu 3,5 ile 5,5 m (ticari araç hariç); kapı yüksekliğiyle orantılı |
| Zemine oturma | Havada ya da gömülü figür, araç, eşya yok |
| Çakışma | Hiçbir öğe duvarın, başka öğenin ya da bitkinin içinden geçmiyor |
| Tekrar | Aynı insan ya da araç modeli aynı karede iki kez görünmüyor; balkonların yarısından fazlası aynı düzende değil |
| Kadraj | Hiçbir öğe ana cepheyi ya da girişi kapatmıyor (aday kameralardan) |
| Mevsim | Kıyafet ve eşya mevsimle tutarlı (kış karesinde güneş şemsiyesi yok) |
| Hareket | Gezilebilir çıktıda yakın planda durağan insan yok |
| Yazı | Görünen her yazı okunaklı ve anlamlı |

## Referans kıyası

Aday kameralardan önce/sonra. Yanına `references/real/konya-street/` (gerçek sokak yoğunluğu) ve `references/studio/render-exterior/` (eşyanın ölçülü kullanımı).

## Soru

"Sahne yaşayan bir yer gibi görünüyor mu?" (Evet / Fazla kalabalık / Fazla boş / Şurası yanlış).

## Kayıt

Eklenen öğe grupları varsayım defterine `serbest` olarak; rapor `raporlar/09-yasam-izleri`.

## Sık hatalar

- Kameraya bakan, poz veren insanlar.
- Bütün balkonlarda aynı masa ve iki sandalye.
- Ölçeği yüzde 10 büyük insan: yapı küçük görünür.
- Sahneyi doldurmak için rastgele serpilmiş araç ve figür.
