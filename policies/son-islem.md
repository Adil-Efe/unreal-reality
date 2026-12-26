# Son işlem politikası

Render'dan sonra, teslimden önce uygulanır (Kapı 14).

## Hedef

**Unreal'den çıkan kare tek başına teslim edilebilir olmalıdır.** Manipülasyon yalnızca bu tutmadığında devreye giren kurtarma adımıdır ve tek amacı görüntüyü gerçeğe yaklaştırmaktır. Tasarım değiştirilmez, öğe eklenmez ya da çıkarılmaz.

## Akış

1. Final kareyi ölç (`profiles/` içindeki sınırlar). Ölçüm **müşterinin göreceği karede** yapılır.
2. **GEÇTİ ya da SINIRDA ise** soru sorma; kare olduğu gibi teslime gider.
3. Manipülasyonun üç nedeni olabilir: kare düzeltmelere rağmen KALDI (`policies/olcum-ve-onay.md` bölüm 2), kullanıcı kareyi yetersiz buldu ya da kullanıcı kendisi istedi. Sorunu adlandır (`gates/14-son-islem.md`, "Sorunu adlandır"), en düşük uygun basamağı öner ve aşağıdaki soruyu sor.
4. **Karar bir kez alınır:** deneme karesinden sonra sorulur, kartın render kayıtlarında karenin "Ölçüm sonucu" hücresine yazılır (örnek "KALDI, olduğu gibi teslim" ya da "KALDI, basamak 1"), finalde uygulanır. Aynı sorun için finalde yeniden sorulmaz.
5. Sonucu önce/sonra olarak göster; "İstediğiniz gerçeklik seviyesine ulaştı mı?" diye sor.

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Bu kareye ne uygulayalım? | Yöntem | Yalnızca renk ve ton (Önerilen) · Başka basamak · Unreal'de düzelt · Olduğu gibi teslim et | Hayır |
| Hangi basamağı uygulayalım? | Basamak | Yalnızca renk ve ton · Bölgesel düzeltme · Tüm görüntü | Hayır |
| Hangi araçla? | Araç | ChatGPT · Google Flow · ReRender · Üçünü dene, karşılaştır | Hayır |

- **Yöntem:** ilk şık, önerdiğin basamağın adıdır; tablodaki örnektir.
- **Basamak:** "Başka basamak" dendiyse sorulur. Üç düzeltmeden sonraki soruya "Görüntüyü iyileştir" cevabı geldiyse Yöntem atlanır, doğrudan bu sorulur; önerdiğin basamak ilk sıraya geçer.
- **Araç:** yalnızca tüm görüntüde sorulur; şıklar izin verilen servislerden kurulur. Üçü denendiyse her birinin puanı ve kullanıcının seçtiği araç `catalog/hata-katalogu.md` dosyasına yazılır; yeterli kayıt olana kadar hiçbiri "(Önerilen)" etiketi almaz.
- Aynı sorunu taşıyan kareler gruplanır, grup için bir kez sorulur.
- Karttaki `manipulasyon` alanı şıkları daraltır: `hayir` ise yalnızca "Unreal'de düzelt" ve "Olduğu gibi teslim et" kalır; `yalnizca-renk-ton` ise yalnızca birinci basamak önerilir, Basamak sorulmaz. Kullanıcı fikrini değiştirirse önce alanı güncelle.

## Dış servise yükleme

Kartın `dis_servis_izni` alanı bütün yüklemeler için geçerlidir: son işlem, hedef görsel, hazır kare. Adobe da dış servistir. Yukarıdaki soruların şıkları da buna göre kurulur.

| Alan | Ne yüklenir |
|---|---|
| `hepsi` | Üç basamağın araçları ve hedef görsel araçları |
| `adobe` | Yalnızca Adobe: birinci ve ikinci basamak |
| `hayir` | Hiçbir şey; kare Unreal'de düzeltilir ya da olduğu gibi teslim edilir |
| boş | Hiçbir şey; o anda sor (`flow/soru-akisi.md`, "Tur 6"), tam otomatikte beklet |

- Bir servise ilk yüklemeden önce kullanıcıdan, o hesapta içeriğin model eğitiminde kullanılmasına izin veren ayarı kapatmasını iste; ayarı kullanıcı değiştirir.
- Her yükleme iş günlüğüne tek satır yazılır: dosya, servis, saat, kullanılan kredi.
- Abonelik içindeki kredi serbesttir. Ek ödeme satın almadır: fiyatıyla sor, tam otomatikte beklet.

## Üç basamak

Kural: **sorunu çözen en düşük basamak kullanılır.**

| Basamak | Sorun | Araç | Sadakat riski |
|---|---|---|---|
| 1. Renk ve ton | Görüntü yapay, düz ya da fazla temiz | Adobe bağlayıcısı (ayar, ton, efekt) | Yok |
| 2. Bölgesel düzeltme | Tek bir bölge kötü: çim, gökyüzü, bir ağaç, zemin birleşimi | Adobe bağlayıcısı (tarifle seçim ve üretken dolgu) | Düşük |
| 3. Tüm görüntü | Genel gerçeklik hissi eksik | ChatGPT, Google Flow ya da ReRender (izin verilenlerden, kullanıcıya sorulur) | Yüksek |

**Birinci basamak** çoğu "yapay duruyor" şikâyetini çözer: hafif gren, mercek kusuru, parlak alanlarda yumuşama, gölgelerde hafif renk, kontrast ve renk dengesi. Geometriye dokunmaz. Filme yalnızca bu basamak uygulanır.

**İkinci basamak** yalnızca seçili alanı değiştirir. Seçim mimariye taşmamalıdır; taşıyorsa seçimi daralt.

**Üçüncü basamak** görüntünün tamamını yeniden üretir ve mimariyi fark edilmeden değiştirebilir.

## Binayı geri koyma

İkinci ve üçüncü basamağın çıktısı doğrudan teslim edilmez: bina her zaman ana kareden geri konur. Yapay zekâ yalnızca çevreyi, bitkiyi, gökyüzünü ve atmosferi iyileştirmiş olur. Komut ve adımlar `gates/14-son-islem.md` içindedir.

- **Mimari maskesi:** 8 bit siyah-beyaz PNG; yapı gövdesi, cephe, doğrama ve korkuluk beyaz, geri kalan her şey (ağaç, çim, araç, komşu yapı) siyah. Kısa bir ikinci render geçişiyle alınır (`recipes/render.md`); yalnızca `manipulasyon: evet` ise zorunludur.
- **Kesin denetim tektir:** geri koymadan sonra maske içinde ana kareyle piksel farkı 0 olmalıdır.
- **Çizgi puanı** yalnızca kadraj kaymasını yakalar; geçmesi "bina aynı" diye yazılmaz.
- **Maske dışı** (yol, kaldırım, döşeme, komşu yapı, ağaç yerleri): araç şüpheli yerleri işaretler; gözle bakılır, kayma varsa kullanıcıya gösterilir.
- **Onaylı maske yoksa** (hazır kare) binanın değişmediği ölçülemez: sonuç "gözle kontrol"dür, kararı kullanıcı verir (`flow/yalniz-manipulasyon.md`, "Maske durumu").

## Tam otomatikte

- Birinci ve ikinci basamak yalnızca düzeltmelere rağmen kesin sınırda KALDI olan karede, sorulmadan uygulanır; az örnekli sınırda kalan kare notuyla ilerler. Koşul: kartın `manipulasyon` ve `dis_servis_izni` alanları izin veriyor ve Adobe bağlayıcısı kullanıcı başındayken en az bir kez denendi.
- Koşul tutuyorsa finali al, basamağı uygula, yeniden ölç. Yine KALDI ise kare `insan-gozu-gerekli` olur; Unreal karesi saklanır, dönüş özetine girer.
- Koşul tutmuyorsa hiçbir basamak uygulanmaz; kare olduğu gibi kalır ve dönüş özetine yazılır. Süre kalıp finali `taslak` olarak alınırsa da üzerinde düzeltme yapılmaz.
- Üçüncü basamak uygulanmaz; kare `insan-gozu-gerekli` olarak işaretlenir.

## Değişmez kurallar

- **Unreal çıktısı ana kopyadır.** Her zaman saklanır; işlenmiş görüntü onun üzerine yazılmaz. Dosya adları: `K01_P01_ana.exr`, `K01_P01_ana.png`, `K01_P01_islenmis.png` (`P01` hava profilinin kodudur).
- **Sayısal sınırlar son görüntüye uygulanır.** Manipülasyondan sonra kare yeniden ölçülür; sınır dışına çıktıysa (örneğin doygunluk arttıysa) geçmez.

## Manipülasyon bir eksiği gösterir

Uygulanan her manipülasyon üç yere yazılır:

1. Kartın "manipülasyon kayıtları" tablosuna: kare, basamak, araç, neden, işin döndüğü kapı, maske, puan.
2. `catalog/hata-katalogu.md` dosyasına: Unreal tarafında neyin eksik kaldığı. Proje adı değil `proje_kodu` yazılır.
3. İlgili kapıya iş olarak: örneğin "çim yapay duruyordu" notu peyzaj kapısının çim reçetesine döner.

Aynı neden üç projede tekrar ederse ilgili kapının reçetesi için kural değişikliği öner.

**Başarı ölçüsü:** manipülasyon gerektiren karelerin oranı projeden projeye düşmelidir. Her proje raporunda bu oran ve önceki projelerle kıyası yer alır (`catalog/hata-katalogu.md`, "Manipülasyon oranı").

## Doğrulanacaklar

Adobe bağlayıcısı henüz denenmedi. İlk kullanımda şunları ölç ve bu dosyayı güncellemeyi öner:

- Doğrusal EXR kabul ediyor mu? Etmiyorsa birinci basamak 16 bit görüntü üzerinde yapılır.
- Dışarıdan maske kabul ediyor mu? Etmiyorsa ikinci basamağın seçimi bağlayıcının kendi aracıyla yapılır; bina her durumda yerelde geri konur.
- Çözünürlük sınırı ve kredi tüketimi nedir?
