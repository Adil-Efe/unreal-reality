# Ölçüm ve onay politikası

Her kapıda geçerlidir. Şu soruların cevabı yalnızca burada yazar: bir iş ne zaman geçer, kaç kez düzeltilir, kullanıcıya nasıl gösterilir, "hayır" denince ne olur, geçilmiş bir kapı ne zaman yeniden açılır. Öteki dosyalar buraya gönderir.

## 1. Sonuç adları

Bütün ölçüm betikleri bu beş adı ve çıkış kodunu kullanır.

| Sonuç | Çıkış kodu | Anlamı |
|---|---|---|
| GEÇTİ | 0 | Ölçüldü, sınırın içinde |
| SINIRDA | 0 | Ölçüldü; gerçek fotoğraflarda görülen ama uç bir değer |
| KALDI | 1 | Ölçüldü, sınırın dışında |
| ÖLÇÜLEMEDİ | 2 | Dosya, komut, kurulum ya da bilgi eksik; ortada ölçüm yok |
| YARGILANMADI | 3 | Ölçüldü, ama o ışık için sınır yok ya da kararı göz verecek |

- Sayısal yargı yalnızca `profiles/sinirlar.json` dosyasından gelir; belgelerdeki öteki sayılar bağlamdır. Hangi ışığın sınırının kesin (`kalibre`: en az 20 fotoğraf), hangisinin az örnekli (`gecici`) olduğu o dosyada ve aracın çıktısında yazar.
- Araç "kare boş görünüyor" derse sonuç ÖLÇÜLEMEDİ'dir: kareyi yeniden al.
- Kapılarda geçen "GEÇTİ" ve "KALDI yok" koşulları yargılanmış ölçümü anlatır. YARGILANMADI ve ÖLÇÜLEMEDİ geçti yerine yazılmaz; aşağıdaki tabloya göre işlenir.
- Ölçüm göz kararının yerini tutmaz: geçen kare de kıyasla birlikte gösterilir.

## 2. Hangi sonuçta ne yapılır

| Sonuç | Kullanıcı başındayken | Tam otomatikte |
|---|---|---|
| GEÇTİ | Göster | İlerle |
| SINIRDA | Geçmiş sayılır; kıyasta ve raporda işaretlenir. Manipülasyon, yeniden deneme ya da ayrı soru nedeni değildir | İlerle, işaretle |
| KALDI, kesin sınır | En çok üç farklı düzeltme. Yine KALDI ise kareyi, ölçümü ve denediklerini göster, bir kez sor | Üç düzeltmeden sonra yalnızca o kalem `insan-gozu-gerekli` olur; öteki kalemler sürer |
| KALDI, az örnekli sınır | Bir düzeltme. Yine KALDI ise sınırın kaç fotoğrafa dayandığını söyleyerek uyarıyla göster. Kullanıcı uygun bulursa karta "KALDI (az örnekli), kullanıcı onayladı" yazılır, final alınır, yeniden sorulmaz | Bir düzeltme, sonra not düş ve ilerle |
| YARGILANMADI | Gerçek fotoğrafla gözle kıyasla (bölüm 6) ve ilerle; finali alınır | Aynısı. Dönüş özetinde ve pakette "göz onayı bekliyor" yazar; kullanıcı bakmadan "teslime hazır" denmez |
| ÖLÇÜLEMEDİ | Sahneyi değil dosyayı, komutu ya da kurulumu düzelt. Olmuyorsa gözle bak, "gözle: temiz" ya da "gözle: şüpheli" yaz ve ilerle | Aynısı; şüpheli çıkan KALDI gibi işlenir. Sayısal sınırı olmayan kontrol ve göz kusuru kesin sınır gibidir: üç düzeltme |

Üç düzeltmeden sonraki soru:

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Ölçüm hâlâ tutmuyor, nasıl ilerleyelim? (Kapı 1 ile 12) | Ölçüm | Düzeltmeye devam et · Alttaki kapıyı aç · Bu haliyle geç | Hayır |
| Bu kare ölçümü geçemedi, ne yapalım? (Kapı 13 ve sonrası) | Ölçüm | Unreal'de düzelt · Görüntüyü iyileştir · Olduğu gibi teslim et | Hayır |

- Kartta `manipulasyon: hayir` yazıyorsa ya da yükleme izni yoksa "Görüntüyü iyileştir" şıkkı gösterilmez.
- Bir önerin varsa o şık ilk sıraya ve "(Önerilen)" etiketiyle gelir; nedenini bir cümleyle söyle.
- Kapı 1'de "Bu haliyle geç" ve "Alttaki kapıyı aç" gösterilmez; yerlerine "Düzeltilmiş dosya göndereceğim" konur.
- **Bu haliyle geç:** kapı `kismen` olur, eksik nota yazılır ve teslimden önce hatırlatılır.
- **Görüntüyü iyileştir** ya da **Olduğu gibi teslim et** cevabı karta yazılınca final alınır; karar kaydı ölçüm koşulunun yerine geçer.

## 3. Deneme nedir

- Deneme, aynı başarısız kontrol ve aynı kalem (bir malzeme, bir hava, bir kare) için uygulanan **bir düzeltme yöntemidir.** Bir ayarın değer taraması tek denemedir; Kapı 12'deki iyileştirme sırasının bir turu da öyle.
- Her deneme öncekinden farklı olmalıdır. Aynı düzeltme yinelenmez.
- Başarısız deneme hemen iş günlüğüne `basarisiz` olarak yazılır: kaçıncı deneme, ne yapıldı, ne ölçüldü. Sayaç oradan okunur; oturum yenilense de sıfırlanmaz.
- ÖLÇÜLEMEDİ deneme sayılmaz. Çökmenin kendi sınırı vardır: `policies/cokme-korumasi.md`.

## 4. Kıyas ve soru

1. **"Önce" karesi işe başlamadan alınır.** Kıyas kameralarından (`KK1` ile `KK5`; Kapı 1'in sonunda kurulur, yerleri proje boyunca değişmez). Her kapı yalnızca işinin göründüğü kameraları kullanır, en çok dört. Kapı 10'da kilitlenen teslim kameralarında "önce", kilitlenirken alınan deneme karesidir.
2. **Her kamera için tek görsel:** Önce, Sonra, Gerçek fotoğraf. Gerçek fotoğraf yalnızca `references/real/` içinden gelir, o kamera ve o ışık için proje boyunca değişmez, kaynağı araç tarafından altına yazılır.

   ```
   python "<skill>/tools/compare_sheet.py" --cikti "<veri>/kiyas/07-KK1-P01-kiyas.png" --once "<veri>/kiyas/07-KK1-P01-once.png" --sonra "<veri>/kiyas/07-KK1-P01-sonra.png" --gercek "<skill>/references/real/<pano>/<dosya>" --baslik "Kapı 7 · KK1 · P01" --aile gunduz
   ```

3. **Ölçüm satırı Kapı 7'den itibaren yazılır** (`--aile`). Kapı 1 ile 6'nın kıyası ölçümsüz önizlemedir. Tek istisna: Kapı 4 ve 5'te biraz geriden alınan orta çekim, `--olcu ust` ile yalnızca aşırı doygunluk ve patlama için ölçülür. Tuğla, ahşap, kiremit, çim ve canlı boya doğal olarak doygundur: orada yalnızca doygunluk KALDI çıkarsa önce aynı malzemenin gerçek fotoğrafıyla kıyasla; renk doğruysa değiştirme, uyarısıyla göster.
4. **Görsel önce sohbete gönderilir, soru ondan sonra sorulur.** Bir soruda en çok dört kıyas görseli; fazlası numaralı tek levhada (`--levha`).
5. Kapı 2 ve 15'te kıyasın yerini tablo, Kapı 10'da kadraj önizlemeleri tutar.
6. Stüdyo karesi, müşteri referansı ve Pinterest görseli kıyas görseline girmez; gerekiyorsa sohbette ayrıca gösterilir.

## 5. "Hayır" cevabı

1. Neresi ve ne yanlış diye sor. Kıyas görselinde seçilebilen yerleri şık yap.
2. Şikâyeti ait olduğu kapıya bağla ("çim yapay" Kapı 6, "taş plastik gibi" Kapı 4). Yalnızca orayı düzelt, aynı kameralardan yeniden göster.
3. Aynı konuda **ikinci hayırda yöntemi değiştir:** zor görev yoluna geç, önce hedef görseli onaylat (`policies/sadakat.md`, "Zor görev").
4. **Üçüncü hayırda** seçenek sun: alttaki kapıyı yeniden aç, bu haliyle geç ve not al ya da burada dur.
5. Cevabı ve gerekçesini kartın "hayır ve kısmen" tablosuna yaz.

"Kısmen" cevabı kapıyı `kismen` yapar, iş sürer; teslimden önce bütün kısmen notları yeniden gösterilir. Kapı 1'de bu şık yoktur: ölçü hatası sonraki bütün işi bozar.

## 6. Yazılı göz kontrolü

Tam otomatikte her kapının son karesinde, öteki biçimlerde sonuç YARGILANMADI olduğunda yapılır. Sayısal GEÇTİ tek başına yetmez: tam otomatikte kullanıcının göz kararının yerini sınırlar ve bu kontrol **birlikte** alır.

Kareyi gerçek boyutunda, parçalara bölerek aç; küçültülmüş hali lekeyi ve parlak noktayı gizler. Yanına `references/real/` içinden aynı hava ve aynı kamera türünde iki fotoğraf koy. Golden hour, gece ve kar için orada fotoğraf yoktur: yüzey ve ölçeği `real/` içindeki gündüz ya da blue hour fotoğrafıyla, ışığı `references/studio/` karesiyle tart ve bunu yaz. Altı soruyu tek tek yazılı yanıtla:

1. Doku tekrarı seçiliyor mu?
2. Jilet gibi keskin, pahsız kenar var mı?
3. Her nesne yere değiyor ve temas gölgesi veriyor mu?
4. Camın arkası dolu, yansıması çevreyle uyumlu mu?
5. Ölçek inandırıcı mı (insan, kapı, araç, derz)?
6. Bitkiler birbirinin kopyası mı?

Adı konabilen bir kusur varsa kare geçmez ve KALDI gibi işlenir. Rapora ölçüm gibi değil, "gözle: temiz" ya da "gözle: şüpheli (nerede, ne)" diye yazılır.

## 7. Geçilmiş kapı ne zaman yeniden açılır

Geçilmiş bir katmanda değişiklik olursa yalnızca ondan etkilenenler `yeniden-acildi` olur:

| Değişen | Yeniden bakılan |
|---|---|
| 1 Geometri | O parçanın 2, 4, 5, 8, 9, 10 ve 11'i |
| 3 Çevre | 6, 7, 10, 11 |
| 4 Malzeme | O yüzeyin 5, 7, 8 ve 11'i |
| 5 Eskitme | 7, 11 |
| 6 Peyzaj | 7, 9, 10, 11 |
| 7 Doğal ışık | 8, 10 |
| 8 Yapay ışık | O ışığın kareleri, 11 |
| 9 Yaşam izleri | 10, 11 |
| 10 Kamera | 2'deki önem sınıfı, 4, 11 |
| Render yöntemi | 2, 7 ve 11'in yönteme bağlı satırları |
| Mevsim | 6, 7, 10 |

- **Gezilebilir çıktı varsa** sahnede görünen her değişiklik Kapı 12'yi de yeniden açar: uygulama yeniden paketlenir, ölçülür, Not sütunundaki yol güncellenir. Art arda değişikliklerde bu bir kez, hepsi bitince yapılır.
- **Yeniden bakmak**, otomatik kontroller ile aynı kameradan kıyastır. Görünür fark yoksa eski onay geçerlidir, yeniden sorulmaz.
- Kapı **aynı nedenle ikinci kez** açılacaksa dur ve sor; tam otomatikte `insan-gozu-gerekli` yaz. Kaçıncı açılış olduğu kartın Not sütununda durur.
- Değişiklikten etkilenen final kareler render kayıtlarında `eskidi` olur ve yeniden alınır.
- **Müşteri değişikliğinde** yeni dosya eskisiyle karşılaştırılır, fark listesi onaylatılır, yalnızca değişen `REF_` parçaları yeniden aktarılır.
