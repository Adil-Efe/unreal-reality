# Hata kataloğu

Belirti, neden, çözüm. Bir sorunla karşılaşınca önce burada ara; çözünce buraya yaz. Aynı sorun ikinci kez sıfırdan çözülmez.

**Kayıt kuralı:** yalnızca bir projede ya da test sahnesinde **gerçekten karşılaşılan ve çözülen** sorun "doğrulandı" olarak yazılır. Kaynağı belge ya da genel bilgi olan kayıt "doğrulanmadı" olarak işaretlenir ve ilk karşılaşmada sınanır.

Kod: `T` teknik kusur, `C` çökme ve yavaşlama, `M` manipülasyon nedeni, `R` render.

## Teknik kusurlar

| Kod | Belirti | Olası neden | Çözüm | Render yolu | Durum |
|---|---|---|---|---|---|
| T01 | Yüzey kamera hareket ettikçe titriyor, iki desen arasında gidip geliyor | Aynı düzlemde üst üste iki yüzey; çoğunlukla iki kez aktarılmış nesne | Kopyayı gizle; gerçekten iki ayrı yüzeyse birini 1 cm altında kaydır | İkisi | Doğrulanmadı |
| T02 | Kapalı odanın köşesinde ışık çizgisi | Duvar ile döşeme arasında açık kenar; tek yüzlü ince duvar | Geometriyi kapat; duvara kalınlık ver | Lumen | Doğrulanmadı |
| T03 | Uzak çit, korkuluk, tel kaynaşıyor ya da kırılıyor | İnce geometri piksel boyutunun altında | Uzak planda sadeleştirilmiş model; render'da daha fazla örnek | İkisi | Doğrulanmadı |
| T04 | Nesne kameraya yaklaşırken aniden değişiyor | Ayrıntı seviyesi geçişi | Geçiş mesafesini artır; Nanite | Lumen | Doğrulanmadı |
| T05 | Doku yakından bulanık, sonra netleşiyor | Doku akışı geç yükleniyor; bellek havuzu dolu | Render'da doku akışını beklet; havuzu büyüt; gereksiz büyük dokuları küçült | İkisi | Doğrulanmadı |
| T06 | Beyaz yüzeyler patlıyor, render uzuyor | Taban rengi 0,8 üstü | Taban rengini 0,8 altına çek | Path Tracer | Doğrulanmadı |
| T07 | Nesne ile gölgesi arasında boşluk | Gölge sapma ayarı; nesne zemine değmiyor | Nesneyi zemine oturt; sapmayı azalt | Lumen | Doğrulanmadı |
| T08 | Her şey 10 ya da 100 kat büyük ya da küçük | Aktarımda birim farkı | Aktarım birimini düzelt, yeniden aktar | İkisi | Doğrulanmadı |

## Render

| Kod | Belirti | Olası neden | Çözüm | Durum |
|---|---|---|---|---|
| R01 | Tek tük çok parlak pikseller | Çok küçük ve çok parlak ışık ya da yansıtıcı yüzey | Kaynağı bul, şiddetini ya da boyutunu düzelt; gürültü giderici bunu temizlemez | Doğrulanmadı |
| R02 | Filmde düz yüzeyler "kaynıyor" | Gürültü giderici kareden kareye farklı sonuç veriyor | Örnek sayısını artır; zamansal kararlı gürültü giderici | Doğrulanmadı |
| R03 | İlk kareler bozuk ya da karanlık | Isınma karesi yetersiz | Isınmayı artır | Doğrulanmadı |
| R04 | Path Tracer'da sis ya da bulut görünmüyor ya da farklı | Hacimsel efektlerin kısmi desteği | Deneme karesiyle doğrula; uyumlu yöntemi kullan | Doğrulanmadı |
| R05 | Final, denemeden daha parlak ya da soluk | Çözünürlüğe bağlı bir ayar (parlama, ekran uzayı efekti) | Ayarı bul, çözünürlükten bağımsız yap | Doğrulanmadı |
| R06 | Lumen karesi Path Tracer karesinden belirgin farklı | Lumen kalite ayarı; malzemenin iki yolda farklı davranması | Path Tracer karesini doğru kabul et; Lumen ayarını ya da malzemeyi düzelt | Doğrulanmadı |

## Çökme ve yavaşlama

| Kod | Ne yapılırken | Neden | Önlem | Sürüm | Durum |
|---|---|---|---|---|---|

## Manipülasyon nedenleri

Bir karede manipülasyon gerektiyse Unreal tarafında eksik kalan şey buraya yazılır; bir sonraki projede ilgili kapıda baştan kapatılır.

| Kod | Proje | Kare | Sorun | Basamak | Dönülecek kapı | Unreal'de ne yapılmalıydı |
|---|---|---|---|---|---|---|

## İşe yarayan iyileştirmeler

Performans ve render süresi için denenip işe yaradığı görülenler.

| Tarih | Sorun | Yapılan | Kazanç | Görüntüye etkisi |
|---|---|---|---|---|
