# Kapı 13: Render

**Katman:** çıktı. **Soru:** Unreal'den çıkan kare tek başına teslim edilebilir mi?

Hedef budur. Manipülasyon (Kapı 14) bir kurtarma adımıdır, planın parçası değil.

## Giriş koşulu

Kapı 11 geçildi (ve varsa Kapı 12). Kameralar kilitli; çekim listesi (karttaki Kameralar tablosu) ve film varsa plan listesi onaylı. `recipes/render.md` içindeki "Gerekenler" kurulu; değilse render'dan önce söyle.

Ayarlar ve şablonlar: `recipes/render.md`. Şablonlar deneme sahnesinde ölçülerek sabitlenir; forumdan ezber ayar kullanılmaz.

## Render türü

| Tür | Yol | Ne için |
|---|---|---|
| Kahraman kare | Path Tracer | Durağan kareler; camlı cepheler |
| Film | Süre varsa Path Tracer, yoksa Lumen | Tanıtım filmi |
| Canlı | Lumen, gerçek zamanlı | Sunum modu, dijital ikiz (Kapı 12'de ölçüldü) |

Yol karttan okunur (`render_yolu`; film için varsa önce Kapı 13 notu), yeniden sorulmaz. Yalnızca alan boşsa, `karsilastir` yazıyorsa ya da filmin tahmini süresi `sure_siniri` içinde kalan süreyi aşıyorsa sor. Sormadan önce aynı deneme karesini, toplam kare sayısını ve tahmini süreyi iki yol için de göster.

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Hangi yolla render alalım? | Yol | Path Tracer · Lumen | Hayır |

Tam otomatikte sorulmaz. Kartta `lumen` yazıyorsa Lumen; yazmıyorsa:

- **Durağan kare:** Path Tracer.
- **Film:** tahmini süre `sure_siniri` içinde kalan süreyi aşmıyorsa ya da `sure_siniri: yok` ise Path Tracer, aşıyorsa Lumen.
- **Film, `sure_siniri` hiç cevaplanmamış:** Lumen; Path Tracer seçeneği dönüş özetinde sunulur.

Seçilen yolu `render_yolu` alanına yaz. Film durağan kareden farklı yolla alınacaksa alan değişmez; filmin yolu Kapı 13 satırının Not sütununa yazılır.

## Render merdiveni

Pahalı render'a boşuna girmemek için dört basamak. Bir basamak, önceki geçince ya da kararı karta yazılınca başlar (`policies/olcum-ve-onay.md` bölüm 2).

Her havada önce kayıtlı ışık durumunu çağır (`UR_Isik_P01`); ışığı elle yeniden kurma. Hazır sahnenin korunan ışığı `UR_Isik_mevcut` durumudur; o kayıt yoksa ışık hiç değişmemiştir ve bu adım atlanır.

| Basamak | Ne | Amaç | Karar |
|---|---|---|---|
| 1. Önizleme | Editör görünümü ya da düşük ayar | Kadraj, ışık, görünür kusur | Gözle; ölçülmez |
| 2. Deneme | **Son ayarlarla**, uzun kenar 1280, gren kapalı; filmde plan başına bir kare | Sayısal sınırlar, gürültü ve parlak nokta burada ölçülür | `measure_frame.py`; kıyas ve soru |
| 3. Titreme denemesi | Deneme ayarı ve boyuyla 2 saniyelik parça (yalnızca film; en riskli iki plandan) | Kareler arası tutarlılık | Fark haritası; Kapı 11 ölçütü |
| 4. Final | Tam çözünürlük, tam örnek, gren açık | Teslim | Yeniden ölçüm |

En riskli plan: ince çizgi (korkuluk, çit), yaprak ya da cam yansıması en çok olan plan.

Gerçeklik sorusu **2. basamakta** sorulur: "İstediğiniz gerçeklik seviyesine ulaştı mı?" Onaydan sonra finale geçilir; final yalnızca boyut, temizlik ve gren farkı taşır. Parlaklık ya da renk farkı kontrol tablosundaki sınırı aşarsa bir ayar çözünürlüğe bağlıdır; bul, düzelt, kataloğa yaz.

## Kurallar

1. **İki yol aynı görünmeli.** Proje hem Path Tracer hem Lumen çıktısı içeriyorsa aynı kameradan ikisini karşılaştır. Belirgin fark varsa neden Lumen ayarı ya da malzemedir; Path Tracer karesi doğruluk ölçüsüdür. Su yüzeyinde yakın eşleşme beklenmez; fark rapora yazılır.
2. **Path Tracer örnekleri:** durağan karede tüm örnekler uzamsal, zamansal örnek 1. Animasyonda uzamsal 1 ve çok sayıda zamansal örnek, hareket bulanıklığı referans modunda.
3. **Gürültü giderici** yeterli örnekten sonra uygulanır; parlak nokta hatalarını temizlemez. Parlak nokta varsa kaynağını bul (çok parlak küçük ışık, çok parlak yansıtıcı yüzey).
4. **Isınma kareleri** her şablonda tanımlıdır; ilk karede bozukluk varsa önce ısınmayı artır.
5. **Çok büyük baskı:** parçalı Lumen render yerine Path Tracer. Parçalı render'da ekran uzayı efektleri ve zamansal kenar yumuşatma çalışmaz.
6. **Path Tracer sınırları:** taban rengi 0,8 üstü yüzeyler render'ı yavaşlatır (Kapı 4'te sınırlandı); hacimsel bulut ve sis kısmen desteklenir; HDRI arka plan nesnesi uyumlu değildir. Profildeki efekt Path Tracer'da görünmüyorsa deneme karesinde fark edilir: kullanıcıya söyle, uyumlu yöntemi öner. EasyAtmos yalnızca durağan ana karede, kullanıcı isterse denenir (`depot/urunler.md`).
7. **Her kare için çıktılar:** doğrusal EXR, doğrudan kullanılacak PNG ve `manipulasyon: evet` ise mimari maskesi; dikey kare ayrı render edilir. Adlar ve klasör: `recipes/render.md`, "Çıktı kuralları". Işık, pozlama ve renk kararı kameranın ana karesinde (`K01`) verilir; öteki format (`K01D`) aynı ayarla çıkar. Yalnızca öteki format KALDI alırsa ayar değiştirilmez; kare notuyla gösterilir.
8. **Uzun render'da çökme koruması:** film kare kare diske yazılır; çökmede kalan kareden devam edilir, baştan başlanmaz. Devam ederken yazılmış kareleri say, bozuk olabileceği için son kareyi yeniden al, eksik aralık için yeni iş kur. Donmuş render'ın ölçütü `policies/cokme-korumasi.md` içindedir.
9. **Bilgisayar boşta kalmasın, ama kullanıcıyı da kilitlemesin.** Uzun render başlamadan tahmini süreyi söyle, boş disk alanını (`recipes/render.md`, "Süre tahmini") ve uyku ayarını denetle; uygun değilse başlama, söyle.
10. **Finaller önem sırasıyla alınır:** ana kare (kahraman kamera) ve karttaki ilk hava önce. Ölçümü tutmayan karenin sırası `policies/tam-otomatik.md`, "Takılan iş" bölümündedir. `sure_siniri` dolunca yeni render başlatma: kalan kareleri kapı notuna `bekliyor` diye yaz, kapıyı `kismen` yap ve özet ver.

## Otomatik kontrol

| Kontrol | Geçme koşulu |
|---|---|
| Işık durumu | Çağrılan her havada, en son onaylı kıyas karesiyle (örnek `kiyas/08-KK1-P05-sonra.png`) aynı kameradan bir deneme karesi alındı; parlaklık farkı en çok %5, doygunluk farkı en çok 0,03* |
| Görüntüleme ayarları | `recipes/render.md` içindeki tabloyla aynı; otomatik pozlama ve otomatik beyaz dengesi kapalı |
| Sayısal sınırlar | Deneme ve final karede KALDI yok ya da karar kartta kayıtlı ve kare Kapı 14'e devredildi. Filmde her planın ilk, orta ve son karesi ölçüldü |
| Çözünürlük | Karttaki `teslim_olcusu` ile aynı; en-boy oranı formatla aynı |
| Gürültü | Deneme karesinde düz yüzeylerde ve gölgelerde görünür gürültü ya da leke yok |
| Parlak nokta | Deneme karesinde tek tük çok parlak piksel yok |
| Arşiv | Deneme karesinde `UR_Arsiv` katmanındaki hiçbir nesne görünmüyor |
| Titreme | Film denemesinde Kapı 11 ölçütü sağlanıyor |
| Eksik kare | Filmde kare sayısı tam, siyah ya da bozuk kare yok; aynı planda art arda iki karenin parlaklık farkı en çok %10* (nasıl bakılacağı: `recipes/render.md`, "Titreme tabanı") |
| Deneme ile final | Parlaklık farkı en çok %5, doygunluk farkı en çok 0,03* |
| Dosyalar | Kameralar tablosunda istenen her kare; iki görünüm de seçildiyse her karenin iki ton sürümü. Çıktılar ve adlar yukarıdaki 7. maddeye uygun |

\* Başlangıç değeri, ölçülmedi. Karşılaştırılan sayılar `measure_frame.py` çıktısındaki "Ortalama parlaklık" (yüzde olarak fark) ve "Doygunluk" (düz fark) satırlarıdır.

## Referans kıyası

Kural `policies/olcum-ve-onay.md` bölüm 4'tedir. Burada önce karesi Kapı 10'da saklanan kare (`kiyas/10-K01-P01-once.png`), sonra karesi deneme karesidir. Kalite hedefi olarak `references/studio/` içindeki ilgili kare ve varsa müşteri referansı sohbette ayrıca gösterilir.

## Kayıt

Kartın render kayıtları tablosuna her kare için bir satır; filmde plan başına bir satır, Kamera sütununda plan kodu (`PL03`). Klasör ve Durum sütunları boş kalmaz: Kapı 15 kareyi onlarla bulur. Kullanıcı başındayken uygun bulduğu ya da "olduğu gibi teslim et" dediği kare `onaylandi` yazılır; KALDI notu Ölçüm sonucu sütununda kalır. Tam otomatikte GEÇTİ ya da SINIRDA olan ve yazılı göz kontrolü temiz çıkan kare `onaylandi`, YARGILANMADI olan ile az örnekli sınırda KALDI olan `goz-onayi-bekliyor` yazılır. İşe yarayan ve yaramayan ayarlar kataloğa. Rapor `raporlar/13-render-<tarih>.md`.

Film kareleri Kapı 14'ten sonra videoya çevrilir: `recipes/render.md`, "Film birleştirme".
