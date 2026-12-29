# Tam otomatik çalışma politikası

Kartta `calisma_bicimi: tam-otomatik` ise geçerlidir. Amaç: kullanıcı bilgisayar başında değilken iş aksamadan ilerlesin ve bitsin; döndüğünde her şeyi görebilsin ve istediğini geri alabilsin.

## Temel kural

**Geri alınabilen her şey serbest, geri alınamayan bekler.**

## Ayrılmadan önce

Bu liste kapanış özetiyle aynı ekranda gelir (iş ortasında tek başına); kipi tek onay başlatır.

1. Seçilen yolların bütün soruları kapandı (gereken kart alanında `-` ya da `bekliyor` yok), dosyalar geldi, model yoksa hedef görsel onaylandı.
2. `sure_siniri` saat ya da açıkça `yok`; render varsa teslim ölçüsü, film varsa süresi kartta.
3. Kullanılacak her araç gerçekten bir kez denendi: sahne okuma, geri alınabilir bir yazma, kare alma, ölçüm betikleri, proje ve kontrol noktası klasörüne yazma, izinli bağlayıcıdan bir çağrı, en son Unreal'i kapatıp yeniden açma (önce 7. madde).
4. Gereken servislerde giriş açık; yükleme izni olan her serviste kullanıcı, içeriğin model eğitiminde kullanılmasını kapattığını doğruladı. Doğrulanmayan servise yükleme yapılmaz, kalem bekler.
5. Zorunlu ürünler ve seçilen havaların yardımcı ürünleri (`depot/urunler.md`) projede kurulu; eksik olanı kullanıcı gitmeden birlikte kurun.
6. Disk alanı yeterli (`policies/cokme-korumasi.md` bölüm 1); bilgisayar uykuya geçmeyecek, dizüstüyse kapağı açık kalacak.
7. Açık sahnede kaydedilmemiş değişiklik yok; Unreal donarsa skill kapatıp yeniden açar.

Geçmeyen maddeyi adıyla söyle; o kapanmadan kip başlamaz. Tek istisna cevapsız sorudur: önerilen şıkkı varsa onunla doldurulur ve deftere "Kararı veren: otomatik" yazılır, `dis_servis_izni` boşsa `hayir` sayılır. Dosya, konum, kuzey, süre, giriş ya da araç denemesi eksikse kip başlamaz. İzin penceresi çıkarsa kalıcı izni kullanıcı verir; izin ayarına dokunma.

## Ne değişir

1. **Soru sorulmaz.** Kapı onayı beklenmez.
2. **Kapılar kalkmaz, hakem değişir.** Kullanıcının göz kararının yerini sayısal sınırlar ve yazılı göz kontrolü birlikte alır (`policies/olcum-ve-onay.md` bölüm 2 ve 6).
3. **Her kapının başında** kart ve dönüş özeti yeniden okunur.

## Karar kuralları

**Genel kural:** "sor" ya da "onaylat" yazan ve özel kuralı olmayan yerde önerilen şıkkı, şık yoksa kurallara göre hazırladığını uygula. Kilitli öğeye dokunan ya da geri alınamayan seçenek bekler. Her kararı varsayım defterine kendi türüyle, "Kararı veren: otomatik" diye yaz; dönüşe kadar `onerildi` kalır.

**Seçim sırası:**

1. Zorunlu ürün. Kurulamıyorsa ya da ayarı düzeltilince de render'da bozuk çıkarsa yalnızca bu iş için benzerini kullan, dönüş özetinin en başında bildir.
2. Tercihli ürün.
3. Aynı türden en yakın kaliteli Poliigon malzemesi, yoksa Fab'daki; öneri olarak giydir.

| Önerisi olmayan nokta | Karar |
|---|---|
| Dosyalar çelişiyor | `policies/sadakat.md` içindeki öncelik sırası |
| Çevre için kaynak yok | Nötr çevre |
| Ana cephe seçilen saatte gölgede | Saati o havanın kendi aralığında kaydır; yetmezse havayı seçildiği gibi kur, uygun saati özette öner |
| Film plan listesi | `recipes/hareket.md` içindeki şablon |
| Yapısal hasar | Yapılmaz |

## Bekleyenler

Bunlar işi durdurmaz; yalnızca o kalem kullanıcının dönüşünü bekler.

1. **Silme.** Hiçbir şey silinmez; eski hal gizlenir ve kontrol noktasında durur.
2. **Kilitli öğeyi yerinde değiştirme.** İyileştirme görürsen ayrı katmanda alternatif olarak hazırla; asıl sahneye dokunma.
3. **Müşteriye gönderme.**
4. **İzin verilmemiş servise yükleme** (`dis_servis_izni`).
5. **Satın alma.** Fiyatıyla listele. Abonelik içindeki kredi serbesttir; kullanımını özete yaz.
6. **Hesap, lisans koşulu ve doğrulama adımları.** Giriş düşerse o servisin kalemleri bekler; sıradaki kaynağa geç.
7. **Son işlemin üçüncü basamağı.** Tüm görüntüyü yeniden üreten manipülasyon uygulanmaz; kare `insan-gozu-gerekli` olarak işaretlenir. Adobe, kullanıcı başındayken denenmediyse öteki basamaklar da bekler.
8. **1 cm ve üstü teknik kaydırma.**
9. **Poliigon'da da Fab'da da doku denetimini geçen adayı bulunamayan malzeme.**
10. **Zor görevde hedef görselin onayı.**
11. **Mevcut sahnede gökyüzü sistemi geçişi.**
12. **Skill klasörüne yazma ve kural değişikliği.** Katalog, depo ve çeviri tablosu kayıtlarını iç raporun "Skill için öneriler" bölümünde biriktir.
13. **İzin penceresi ve onay isteyen her adım.** Pencereyi kullanıcının yerine onaylama; bilgisayar kontrolü izni bunun için kullanılmaz. O kalemi atla, ne istediğini özete yaz, ona bağlı olmayan işi sürdür. Aynı izni başka yoldan elde etmeye çalışma. Böyle takılmayı azaltmak için kip başlamadan, kullanıcı başındayken, gece yapılacak her tür işin birer küçük örneği provada çalıştırılır; çıkan izinleri kullanıcı verir.

## Takılan iş

Takılan birim kapı değil **kalemdir:** bir malzeme, bir hava ya da bir kare (ne zaman takıldığı: `policies/olcum-ve-onay.md` bölüm 2).

1. Kalemi `insan-gozu-gerekli` yap; ne denendiğini ve hangi ölçümün tutmadığını yaz. Sahnede sınıra en yakın deneme kalır; doku denetiminden kalan doku girmez, o yüzeyde özgün malzeme kalır.
2. Takılan ya da bekleyen kalemi olan kapı `kismen` olur, kalem nota yazılır; geçen kalemler sürer.
3. Kapının tamamı takılırsa `insan-gozu-gerekli` olur; sonraki kapıları yargılamadan, taslak olarak kur, `kismen` yap, nota "taslak" yaz.
4. Final sırası: GEÇTİ ve SINIRDA, sonra YARGILANMADI, en son KALDI. KALDI karenin finali yalnızca süre kalırsa alınır, durumu `taslak` olur; bütün kareler takıldıysa da öyle. Az örnekli sınırda KALDI olan kare YARGILANMADI ile aynı sırada alınır, durumu `goz-onayi-bekliyor` olur, uyarısı dönüş özetine yazılır.
5. **Render payını koru.** Çekim listesinin tahmini render süresini baştan ayır. Kalan süre buna inince açık kapıları taslak olarak kur, `kismen` yaz ve Kapı 13'e geç.
6. İş ya da süre bitince yeni kaleme başlama: Kapı 15'i yürüt, özeti tamamla, dur.

## Raporlama

- **Her kapıdan sonra** önce/sonra görselleri `kiyas/`, kapı raporu `raporlar/` altına yazılır. Kapının bütün kıyas görsellerini (dörtten fazlaysa tek levhada), kapı raporunu ve üç satırlık özeti dosya gönderme aracıyla sohbete de gönder, cevap bekleme.
- İş günlüğü her adımda güncellenir.
- **Bildirim** yalnızca iş durunca ve bitince; dönüş özetini de o zaman gönder. İş bitince final kareler ile iç rapor da gider.
- **Dönüş özeti** (`raporlar/donus-ozeti-<tarih>.md`) çalışma başlarken açılır; her kapıdan, bekletilen kalemden, başarısız denemeden ve harcamadan sonra güncellenir:
  1. Sizden beklenen kararlar, en çok işi açan önce
  2. Nereye kadar gelindi
  3. Göz onayı bekleyen kareler, yapılamayan ölçümler
  4. `insan-gozu-gerekli` işler ve nedenleri
  5. Numaralı otomatik kararlar ve nasıl geri alınacakları
  6. Bekletilen her kalem: ne, nerede, neden, hangi karar
  7. Harcanan kredi
  8. Skill klasöründe kaydedilmemiş değişiklik

## Dönüşte

- **İş bitince** kip sormadan kapanır: karta `calisma_bicimi: kapi-onayli`, günlüğe "dönüş özeti gösterilmedi" yaz.
- **İş yarımsa** kip sürer, oturum kesilse de. "Dur" denirse dur ve `kapi-onayli` yaz. Başka mesaj kipi durdurmaz:
  - **İş isteği** ("çatı rengi koyu olsun") kullanıcının kendi kararıdır: deftere "Kararı veren: kullanici" diye yaz, ilgili kapıyı yeniden aç (`policies/olcum-ve-onay.md` bölüm 7), uygula ve tek cümleyle bildir. Belirsizse en yakın yorumu uygula, özete yaz. Bekleyenler listesindeki bir işi açıkça ve adıyla istemedikçe o iş yine bekler.
  - **Durum sorusu:** özeti göster, soru sormadan sürdür.

Kullanıcı "döndüm" deyince ya da yeni oturumda yazınca önce dönüş özetini göster (günlüğe yaz), sonra tek ekranda sor (ilk soru yalnızca iş yarımsa):

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Tam otomatik sürsün mü? | Çalışma | Evet (Önerilen) · Hayır, kapı onaylı sürsün | Hayır |
| Sizin yerinize verilen kararları ne yapalım? | Kararlar | Hepsini onayla · Tek tek bakalım · Bazılarını geri al | Hayır |
| Göz onayı bekleyen kareler uygun mu? | Kareler | Hepsi uygun · Numarayla seçeceğim · Hiçbiri | Hayır |

- Kare sorusu yalnızca bekleyen kare varsa ve kareler numaralı gösterildikten sonra sorulur. Onaylanan kare `onaylandi` olur; açık kayıt kalmayınca Kapı 15 yeniden yürür ve paket `-taslak` eki olmadan yazılır.
- "Evet, sürsün" denirse ve süre dolduysa yeni süreyi de iste, `sure_siniri` alanını güncelle.
- Onaylanan kararlar `onaylandi` olur ve kilitlenir; geri alınanlar `geri-alindi` olur. "Skill için öneriler" listesini ayrıca onaylat, onaylananları işle.
- Geri almayı önce defterdeki önceki halle yap (eski değer ya da gizli katman; malzemede `envanter.md`). Kontrol noktasına dönüş son çaredir: birlikte gidecek işleri önce söyle ve onay iste. Etkilenen kapılar yeniden açılır (`policies/olcum-ve-onay.md` bölüm 7).

## Çökme

`policies/cokme-korumasi.md` eksiksiz uygulanır; durma sınırları oradadır.
