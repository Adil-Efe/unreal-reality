# Hata kataloğu

Belirti, neden, çözüm. Bir sorunla karşılaşınca önce burada ara; çözünce buraya yaz. Aynı sorun ikinci kez sıfırdan çözülmez.

**Kayıt kuralı:** yalnızca bir projede ya da deneme sahnesinde **gerçekten karşılaşılan ve çözülen** sorun "doğrulandı" olarak yazılır. Kaynağı belge ya da genel bilgi olan kayıt "doğrulanmadı" olarak işaretlenir ve ilk karşılaşmada sınanır.

Kod: `T` teknik kusur, `C` çökme ve yavaşlama, `M` manipülasyon nedeni, `RK` render kusuru.

## Teknik kusurlar

| Kod | Belirti | Olası neden | Çözüm | Render yolu | Durum |
|---|---|---|---|---|---|
| T01 | Yüzey kamera hareket ettikçe titriyor, iki desen arasında gidip geliyor | Aynı düzlemde üst üste iki yüzey; çoğunlukla iki kez aktarılmış nesne | Kopyayı gizle; gerçekten iki ayrı yüzeyse birini 1 cm altında kaydır | İkisi | Doğrulanmadı |
| T02 | Kapalı odanın köşesinde ışık çizgisi | Duvar ile döşeme arasında açık kenar; tek yüzlü ince duvar | Geometriyi kapat; duvara kalınlık ver | Lumen | Doğrulanmadı |
| T03 | Uzak çit, korkuluk, tel kaynaşıyor ya da kırılıyor | İnce geometri piksel boyutunun altında | Uzak planda sadeleştirilmiş model; render'da daha fazla örnek | İkisi | Doğrulanmadı |
| T04 | Nesne kameraya yaklaşırken aniden değişiyor | Ayrıntı seviyesi geçişi | Geçiş mesafesini artır; Nanite | Lumen | Doğrulanmadı |
| T05 | Doku yakından bulanık, sonra netleşiyor | Doku akışı geç yükleniyor; bellek havuzu dolu | Render'da doku akışını beklet; havuzu büyüt; gereksiz büyük dokuları küçült | İkisi | Doğrulanmadı |
| T06 | Beyaz yüzeyler patlıyor, render uzuyor | Taban rengi doğrusal 0,8 (8 bit renkte 231) üstü | Taban rengini bu sınırın altına çek; metaller muaf | Path Tracer | Doğrulanmadı |
| T07 | Nesne ile gölgesi arasında boşluk | Gölge sapma ayarı; nesne zemine değmiyor | Nesneyi zemine oturt; sapmayı azalt | Lumen | Doğrulanmadı |
| T08 | Her şey 10 ya da 100 kat büyük ya da küçük | Aktarımda birim farkı | Aktarım birimini düzelt, yeniden aktar | İkisi | Doğrulanmadı |

## Render

| Kod | Belirti | Olası neden | Çözüm | Durum |
|---|---|---|---|---|
| RK01 | Tek tük çok parlak pikseller | Çok küçük ve çok parlak ışık ya da yansıtıcı yüzey | Kaynağı bul, şiddetini ya da boyutunu düzelt; gürültü giderici bunu temizlemez | Doğrulanmadı |
| RK02 | Filmde düz yüzeyler "kaynıyor" | Gürültü giderici kareden kareye farklı sonuç veriyor | Örnek sayısını artır; zamansal kararlı gürültü giderici | Doğrulanmadı |
| RK03 | İlk kareler bozuk ya da karanlık | Isınma karesi yetersiz | Isınmayı artır | Doğrulanmadı |
| RK04 | Path Tracer'da sis ya da bulut görünmüyor ya da farklı | Hacimsel efektlerin kısmi desteği; sis ayrıca açılmak ister (belgede okundu) | Deneme karesiyle doğrula; uyumlu yöntemi kullan | Doğrulanmadı |
| RK05 | Final, denemeden daha parlak ya da soluk | Çözünürlüğe bağlı bir ayar (parlama, ekran uzayı efekti) | Ayarı bul, çözünürlükten bağımsız yap | Doğrulanmadı |
| RK06 | Lumen karesi Path Tracer karesinden belirgin farklı | Lumen kalite ayarı; malzemenin iki yolda farklı davranması | Path Tracer karesini doğru kabul et; Lumen ayarını ya da malzemeyi düzelt | Doğrulanmadı |
| RK07 | Path Tracer'da çim, yaprak ya da ince bitki görünmüyor ya da kaba | Çok ayrıntılı model varsayılan olarak basitleştirilmiş yedek ağıyla (fallback mesh) çizilir (belgede okundu) | Yedek ağın ayrıntısını yükselt ya da ayrıntılı ağın çizilmesini aç | Doğrulanmadı |
| RK08 | Path Tracer'da rüzgârlı bitki donuk ya da yanlış yerde | Rüzgâr hareketi ayrıca açılmak ister (belgede okundu) | Hareketi aç; durağan karede rüzgârı kapat | Doğrulanmadı |
| RK09 | Path Tracer'da bulutun yere düşen gölgesi yok ya da farklı | Bulut gölgesinin kısmi desteği | Deneme karesiyle doğrula; ışığı bu gölge olmadan yargıla | Doğrulanmadı |
| RK10 | Path Tracer'da su ya da havuz yüzeyi siyah | Su malzemesinin sınırlı desteği (belgede okundu) | Önce ürünün ayarını dene; yine siyahsa ürünü bozuk say (Kapı 2). İki yolda aynı görünmesi beklenmez, farkı rapora yaz | Doğrulanmadı |
| RK11 | Path Tracer'da arka plan küresi (HDRI) görünmüyor ya da ışığı yanlış | Path Tracer ile uyumlu değil | Kullanma; gökyüzü ana sistemden gelir | Doğrulanmadı |

RK04 ve RK07'den RK11'e kadar olan kayıtlar motorun kendi koşullarıdır. Açılması gereken ayarın Unreal'deki adı ilk denemede bulunup satırına yazılır.

## Çökme ve yavaşlama

| Kod | Ne yapılırken | Neden | Önlem | Sürüm | Durum |
|---|---|---|---|---|---|

## Manipülasyon nedenleri

Bir karede manipülasyon gerektiyse Unreal tarafında eksik kalan şey buraya yazılır; bir sonraki projede ilgili kapıda baştan kapatılır. Proje adı yazılmaz; iç kod karttaki `proje_kodu` alanıdır. Üç araç da denendiyse Araç sütununa hepsinin puanı ve seçilen yazılır.

| Kod | İç kod | Kare | Sorun | Basamak | Araç | Dönülecek kapı | Unreal'de ne yapılmalıydı |
|---|---|---|---|---|---|---|---|

### Manipülasyon oranı

Proje başına bir satır, iş bitince yazılır: kaç kare teslim edildi, kaçı işlendi. İç rapordaki "önceki projelerle karşılaştırma" buradan okunur.

| İç kod | Kare | İşlenen | Tarih |
|---|---|---|---|

## İşe yarayan iyileştirmeler

Performans ve render süresi için denenip işe yaradığı görülenler.

| Tarih | Sorun | Yapılan | Kazanç | Görüntüye etkisi |
|---|---|---|---|---|
