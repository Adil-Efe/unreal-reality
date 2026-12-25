# Kapı 12: Performans

**Katman:** sunum. **Soru:** akıcı çalışıyor mu?

**Yalnızca sunum modu ya da dijital ikiz varsa açıktır.** Yalnızca render isteniyorsa kartta `atlandi` olarak işaretlenir; render süresi Kapı 13'ün konusudur.

Gezilebilir çıktıda kalite, akıcı çalışmazsa anlamını yitirir. Bu kapıda Lumen (gerçek zamanlı) ölçülür.

## Giriş koşulu

Kapı 11 geçildi.

## İki hedef

| Hedef | Donanım | Kalite | Asgari kare hızı |
|---|---|---|---|
| Stüdyo | RTX 5090 | En yüksek ayar | 60 kare/sn, 4K |
| Müşteri | Karttaki `musteri_donanimi` | Ölçeklenebilir ayar | 30 kare/sn, 1080p; hiçbir noktada 24'ün altına düşmez |

Müşteri donanımı "bilinmiyor" ise orta seviye bir ekran kartı varsay (8 GB bellekli, bir iki nesil önceki orta sınıf). Müşteri donanımı elde yoksa hedef, çözünürlük ve kalite düşürülerek stüdyo bilgisayarında yaklaşık olarak sınanır; bunun **tahmin olduğunu** raporda belirt ve teslimden önce gerçek donanımda deneme iste.

Kartta "müşteride çalışmayacak" yazıyorsa yalnızca stüdyo hedefi ölçülür.

## Ölçüm

1. **Sabit tur.** Kapı 11'deki tur, gerçek yürüyüş hızında. Tur boyunca kare süresi kaydedilir.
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
5. Işık: gölge düşüren ışık sayısı, etki mesafeleri; çok ışıklı sahnede MegaLights.
6. Yansıma ve aydınlatma kalitesi: ölçeklenebilir ayarlar.
7. Çözünürlük ölçekleme (yükseltme yöntemi): en son.

Stüdyo hedefinin görüntüsü bozulmaz: müşteri hedefi **ayrı bir kalite ayarı** olarak tanımlanır, sahne tek kalır.

## Sadakat

İyileştirme kilitli öğeyi değiştirmez, görünür bir öğeyi kaldırmaz. Her iyileştirmeden sonra teslim kameralarından önce/sonra kıyası yapılır; görünür fark varsa kullanıcıya sorulur.

## Otomatik kontrol

| Kontrol | Geçme koşulu |
|---|---|
| Kare hızı | Tur boyunca her iki hedefte asgari değerin üstünde |
| Bellek | Hedef donanımın belleğinin yüzde 85'inin altında |
| Takılma | Isınmış turda 100 ms üstü duraklama yok |
| Yükleme | 60 sn altında (aşıyorsa raporla ve sor) |
| Görüntü | İyileştirme sonrası teslim kameralarında stüdyo ayarında görünür fark yok |
| Teknik sağlık | İyileştirme yeni kusur üretmedi (hafif tarama) |

## Soru

Ölçüm tablosu ve en kötü üç noktanın görüntüsü. "Bu akıcılık yeterli mi?" (Evet / Müşteri ayarında daha akıcı olsun / Müşteri ayarında daha kaliteli olsun).

## Kayıt

Ölçüm tablosu karta ve rapora (`raporlar/12-performans`); müşteri hedefi tahminse açıkça yazılır; işe yarayan iyileştirmeler kataloğa.
