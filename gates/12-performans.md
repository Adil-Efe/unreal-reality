# Kapı 12: Performans

**Katman:** sunum. **Soru:** akıcı çalışıyor mu?

**Yalnızca sunum modu ya da dijital ikiz varsa açıktır.** Yalnızca render isteniyorsa kartta `atlandi` olarak işaretlenir; render süresi Kapı 13'ün konusudur.

Gezilebilir çıktıda kalite, akıcı çalışmazsa anlamını yitirir. Bu kapıda önce müşterinin açacağı uygulama kurulup paketlenir, sonra o uygulamada Lumen (gerçek zamanlı) ölçülür.

## Giriş koşulu

Kapı 11 geçildi. Karttaki `musteri_donanimi` boş ya da `bekliyor` ise Donanım sorusunu sor (`flow/soru-akisi.md`, "Tur 5").

## Uygulamayı kur ve paketle

Ölçümden önce, bu sırayla yapılır. İlk sürümde serbest gezinti, hazır bakış noktaları, saat ve hava düğmeleri vardır; daire bilgisi ve satış durumu yoktur. Gezinti, durak ve saat geçişinin nasıl davranacağı `recipes/hareket.md` içindedir. Adımların Unreal'de nasıl yapılacağı **denenmedi:** ilk projede işe yarayan yol buraya eklenmek üzere önerilir.

1. **Gezinti ve çarpışma.** Zemin, duvar, merdiven ve korkulukta çarpışmayı aç. Girişten her durağa yürüyerek git; takılma, düşme ya da yüzeyin içinden geçme olmasın.
2. **Görünmez sınır.** Gezilen alanın çevresini kapat; hiçbir yönde sahnenin bittiği yere varılmasın.
3. **Durak düğmeleri.** Kapı 10'da onaylanan her durak için bir düğme.
4. **Saat ve hava düğmeleri.** Yalnızca onaylı profiller için. Düğme o profilin kayıtlı ışık durumunu (`UR_Isik_P01`) çağırır; değerler yeniden girilmez.
5. **İki kalite ayarı.** Stüdyo ve müşteri (aşağıdaki iki hedef); ölçüm için uygulamada ikisi arasında geçilebilmeli. Uygulama müşteri ayarıyla açılır, müşteride çalışmayacaksa stüdyo ayarıyla.
6. **Paketle.** Önce kontrol noktası al. Paketi `<veri>/teslim/uygulama-<tarih>-<sıra>/` içine çıkar, önceki paketin üzerine yazma. `UR_Arsiv` katmanı, `UR_Denetim_` seviyeleri ve kontrol noktası kopyaları pakete girmez.
7. **Temiz klasörden aç.** Paketi Unreal projesinin dışında boş bir klasöre kopyala ve oradan çalıştır. Her düğmeye bas, sabit turu baştan sona yürü.

## İki hedef

| Hedef | Donanım | Kalite | Asgari kare hızı |
|---|---|---|---|
| Stüdyo | RTX 5090 | En yüksek ayar | 60 kare/sn, 4K |
| Müşteri | Karttaki `musteri_donanimi` | Ölçeklenebilir ayar | 30 kare/sn, 1080p; hiçbir noktada 24'ün altına düşmez |

Müşteri donanımı "bilinmiyor" ise orta seviye bir ekran kartı varsay (8 GB bellekli, bir iki nesil önceki orta sınıf). Müşteri donanımı elde yoksa hedef, çözünürlük ve kalite düşürülerek stüdyo bilgisayarında yaklaşık olarak sınanır; bunun **tahmin olduğunu** raporda belirt ve teslimden önce gerçek donanımda deneme iste.

Kartta "müşteride çalışmayacak" yazıyorsa yalnızca stüdyo hedefi ölçülür.

## Ölçüm

Bütün ölçümler paketlenmiş uygulamada yapılır; editörde okunan değer sayılmaz. Ölçerken Unreal kapalıdır, çünkü ekran kartı belleğini paylaşır.

1. **Sabit tur.** Kapı 11'deki tur, gerçek yürüyüş hızında. Tur boyunca kare süresi kaydedilir (kayıt yöntemi denenmedi).
2. **En kötü nokta.** Kare hızının en düştüğü üç konum bulunur; iyileştirme oradan başlar.
3. **Bellek.** Ekran kartı belleği kullanımı; müşteri hedefinin belleğini aşan doku ve ağ yükü işaretlenir.
4. **Yükleme süresi.** Uygulama açılışından gezilebilir hale gelene kadar.
5. **Takılma.** Tur sırasında ani duraklama (gölgelendirici derlemesi, doku yüklemesi) sayılır.

Her profil (gündüz, blue hour, gece) ayrı ölçülür; çok ışıklı gece profili genellikle en ağırıdır.

## İyileştirme sırası

Görüntüyü en az bozan önce:

1. Görünmeyeni çizme: kameranın görmediği nesneler, uzak ayrıntılar.
2. Ayrıntı seviyeleri ve Nanite: uzak nesnelerde daha hafif ağ.
3. Doku belleği: görünürlüğüne göre fazla büyük dokular.
4. Bitki: yoğunluk ve gölge mesafesi (uzak çimde gölge kapatma).
5. Işık: gölge düşüren ışık sayısı, etki mesafeleri; çok ışıklı sahnede MegaLights (denenmedi).
6. Yansıma ve aydınlatma kalitesi: ölçeklenebilir ayarlar.
7. Çözünürlük ölçekleme (yükseltme yöntemi): en son.

Sıranın her turundan sonra yeniden paketle ve ölç. Hedef tutmuyor ve sırada yapılacak iyileştirme kalmadıysa zorlama: ölçümle birlikte `policies/olcum-ve-onay.md` bölüm 2'deki soruya geç.

Stüdyo hedefinin görüntüsü bozulmaz: müşteri hedefi **ayrı bir kalite ayarı** olarak tanımlanır, sahne tek kalır.

## Sadakat

İyileştirme kilitli öğeyi değiştirmez, görünür bir öğeyi kaldırmaz. Her iyileştirmeden sonra teslim kameralarından önce/sonra kıyası yapılır; görünür fark varsa kullanıcıya sorulur.

## Otomatik kontrol

| Kontrol | Geçme koşulu |
|---|---|
| Uygulama | Temiz klasörden açılıyor; durak, saat ve hava düğmelerinin hepsi çalışıyor; tur tamamlanıyor |
| Kare hızı | Tur boyunca her iki hedefte asgari değerin üstünde |
| Bellek | Hedef donanımın belleğinin yüzde 85'inin altında |
| Takılma | Isınmış turda 100 ms üstü duraklama yok |
| Yükleme | 60 sn altında (aşıyorsa raporla ve sor) |
| Görüntü | İyileştirme sonrası teslim kameralarında stüdyo ayarında görünür fark yok |
| Teknik sağlık | İyileştirme yeni kusur üretmedi (hafif tarama) |

## Soru

Ölçüm tablosunu, en kötü üç noktanın görüntüsünü ve uygulamanın yolunu ver (kullanıcı isterse kendisi gezer), sonra sor:

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Bu akıcılık yeterli mi? | Performans | Evet · Müşteri ayarında daha akıcı olsun · Müşteri ayarında daha kaliteli olsun | Hayır |

## Kayıt

Ölçüm tablosu rapora (`raporlar/12-performans-<tarih>.md`), özeti ve son paketin yolu karttaki Kapı 12 satırının Not sütununa yazılır; Kapı 15 uygulamayı oradan alır. Müşteri hedefi tahminse açıkça yazılır; işe yarayan iyileştirmeler kataloğa.

Kare ya da film istenmediyse Kapı 13 ile 14 `atlandi` yazılır, iş Kapı 15 ile sürer.
