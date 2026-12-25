# Kapı 4: Malzeme

**Katman:** yüzey. **Soru:** yüzeyler yakından bakınca gerçek mi?

Bu kapı iki parçadır: önce **doku kalitesi** (sahneye ne girebilir), sonra **giydirme** (nasıl uygulanır). Malzeme, güzel ışıkta değil **nötr muayene ışığında** yargılanır: nötr ışıkta kötü görünen malzeme golden hour'da da kötüdür, yalnızca gizlenir.

## Giriş koşulu

Kapı 2'nin onaylı envanteri var. Kapı 3 geçildi.

## Bölüm A: doku kalitesi

**Kural: eşiği geçmeyen doku sahneye girmez.** Denetim doku içeri alınırken yapılır.

### Kaynak sırası

1. Depodaki zorunlu ürünler
2. Poliigon
3. Fab
4. Kendi üretim (zor görev protokolü)

İnternetten bulunmuş görsel ve müşterinin dosyasından gelen eşik altı doku kullanılmaz; bunlar yalnızca "hangi malzeme isteniyor" bilgisini verir.

### Denetim

Her doku seti için:

```
python tools/check_texture.py "<doku seti klasörü>" --genislik-m <gerçek genişlik> --plan <yakin|orta|uzak>
```

Plan değeri envanterdeki önem sınıfından gelir. Betik şunları denetler: yoğunluk, harita seti, gerçek ölçü, netlik (büyütülmüş doku), fizik aralığı, dikiş, biçim.

- **KALDI** çıkan doku girmez. Aynı malzemenin daha yüksek çözünürlüklü ya da daha geniş alan kaplayan sürümünü ara; yoksa sıradaki kaynağa geç.
- **UYARI** (dikiş, kayıplı biçim) girebilir ama muayenede o noktaya özellikle bak.
- Betiğin ölçemediği: renk haritasına gömülü gölge ve parlama. Muayene karesinde gözle kontrol et.

Poliigon ve Fab'dan indirirken yakın plan için en az 4K, 2 metreden geniş alan kaplayan dokularda 8K seç.

## Bölüm B: giydirme

1. **Ana malzeme yapısını kullan.** Az sayıda ana malzeme, çok sayıda türev. Eskitme, ıslaklık ve kar katmanları ana malzemede parametre olarak durur (Kapı 5 ve hava profilleri bunları kullanır). Her yüzeye ayrı malzeme yaratma.
2. **Gerçek ölçüyle döşe.** Döşeme, nesnenin ölçeğine göre değil dünya ölçüsüne göre yapılır; böylece aynı tuğla her duvarda aynı boyda görünür. Bilinen modüller: tuğla yaklaşık 19 × 5 cm (derz 1 cm), karo ve kaplama boyutu envanterdeki ürün kaydından.
3. **Yön ve hizalama.** Ahşap lifi, derz ve karo çizgileri mimari çizgilerle hizalı; köşede kesintisiz döner.
4. **Tekrarı kır.** Geniş yüzeyde desen tekrarı görünüyorsa sırayla: daha geniş alan kaplayan doku, varyasyon katmanı (büyük ölçekli renk ve pürüzlülük farkı), eskitme (Kapı 5).
5. **Fizik değerleri.** Taban rengi fiziksel aralıkta: en koyu yüzey bile tam siyah, en açık yüzey bile saf beyaz değildir. Beyaz boya ve sıva için taban rengi en fazla 0,8 (Path Tracer'da üstü ayrıca render'ı yavaşlatır). Metal yalnızca gerçekten metal olan yüzeylerde; ara değer kullanılmaz.
6. **Cam.** Gerçek kalınlık ve hafif renk; tam şeffaf ya da tam ayna değil. Arkasında iç mekân ya da perde bulunur (Kapı 9'da tamamlanır); boş, kara cam bırakılmaz.
7. **Kenarlar.** Gerçekte hiçbir kenar jilet gibi keskin değildir; yakın plandaki köşelerde hafif pah ya da kenar yumuşatması.

Kilitli malzeme ve renk değişmez: yalnızca aynı malzemenin kaliteli karşılığı uygulanır. Fiziksel olarak imkânsız değer düzeltilirken tasarım niyeti korunur ve `fizik-duzeltmesi` olarak yazılır.

## Otomatik kontrol

| Kontrol | Geçme koşulu |
|---|---|
| Atama | Malzemesiz ya da varsayılan malzemeli yüzey yok |
| Envanter uyumu | Sahnedeki her malzeme `envanter.md` listesinde ve durumu uygulanmış |
| Doku kalitesi | Sahnedeki her doku seti Bölüm A denetimini geçmiş (kayıt envanterde) |
| Yoğunluk | Yakın ve orta sınıftaki yüzeylerde ekrandaki doku yoğunluğu eşiğin üstünde |
| Döşeme ölçeği | Aynı malzeme tüm yüzeylerde aynı gerçek boyda |
| Değer aralığı | Hiçbir malzemenin taban rengi tam siyah ya da 0,8 üstü değil (camlar ve ışık yayan yüzeyler hariç) |
| Kilitli renk | Adı konmuş renkler referansla aynı (fizik düzeltmesi dışında) |

## Referans kıyası

**Muayene ışığı** kur: kapalı, nötr gökyüzü, sert gölge yok, renk tonu yok. Her projede aynı ayar.

Her ana malzeme için bir yakın çekim (1 ile 2 m) ve bir orta çekim (10 m) al. Yanına koy:

- `references/craft/materials/` ve `references/real/materials-extra/` içinden aynı malzeme türü,
- Müşteri referansı varsa o.

Muayene karelerini `tools/measure_frame.py --aile kapali` ile ölç; doygunluk dış bandın üstündeyse malzeme renkleri fazla canlıdır.

## Soru

Malzeme başına değil, grup halinde göster (cephe, zemin, doğrama, çatı). "Malzemeler istediğiniz gerçeklik seviyesine ulaştı mı?" (Evet / Hayır, şurası / Kısmen).

## Kayıt

- Kullanılan her doku: kaynak, kimlik, çözünürlük, gerçek ölçü envantere.
- "eksik" durumundan seçilen her malzeme varsayım defterinde `yorum` olarak; onaylanınca kilitlenir.
- Onaylanan ürün depoda "bu projede kullanıldı, onaylandı" olarak işaretlenir (terfi kuralı).
- Reddedilen doku ve nedeni hata kataloğuna.
- Rapor: `raporlar/04-malzeme`; kaç doku girdi, kaçı reddedildi, neyle değiştirildi.

## Sık hatalar

- Döşeme ölçeğini göz kararı ayarlamak: tuğla ya da karo gerçek boyundan büyük görünür, yapı maket gibi durur.
- Saf beyaz sıva: parlak ışıkta patlar, ayrıntı kaybolur.
- Her yüzeyde aynı pürüzlülük: gerçek yüzeylerde parlaklık yer yer değişir.
- Malzemeyi son ışıkta değerlendirmek: sorun ışıkta aranır, oysa malzemededir.
