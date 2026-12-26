# Reçeteler: hareket

Film, sunum modu ve dijital ikiz için. Kurallar stüdyo kütüphanesindeki üç videonun çözümlemesinden çıkarıldı (`references/studio/STUDYO.md`).

## Film

### Değişmez kurallar

1. **Açılış binayla yapılmaz.** İlk plan çevre, bitki, gökyüzü ya da bir ayrıntıdır; yapı ikinci ya da üçüncü planda görünür.
2. **Plan sırası:** geniş, orta, ayrıntı. Sonra yeniden geniş.
3. **Plan süresi 3 ile 6 saniye.** Daha kısa plan telaşlı, daha uzun plan durağan olur.
4. **Her planda tek hareket.** Aynı anda hem ilerleyip hem dönmek yok.
5. **Hareket yavaştır.** Göz yapıyı okuyabilmeli.
6. **Her planda ön plan vardır.** Kamera ile yapı arasında bir öğe derinliği kurar.
7. **Düşey çizgiler hareket boyunca dik kalır** (kuşbakışı planlar hariç).
8. **Kesmeler serttir;** geçiş efekti yok. İstenirse yalnızca açılış ve kapanışta kararma.
9. **Film sessiz teslim edilir.** Müzik istenirse lisanslı dosyayı kullanıcı verir, skill yalnızca ekler (`recipes/render.md`, "Film birleştirme").

### Hareket türleri

| Kod | Hareket | Hız | Ne zaman |
|---|---|---|---|
| H1 | Yavaş ileri | 0,2 ile 0,5 m/sn | Yaklaşma; giriş ve avlu |
| H2 | Yavaş geri | 0,2 ile 0,5 m/sn | Ayrıntıdan bütüne açılma |
| H3 | Yana kayma | 0,2 ile 0,5 m/sn | Cephe boyunca; ön plan öğeleri kayar, derinlik okunur |
| H4 | Yükselme | 0,2 ile 0,4 m/sn | Zeminden cepheye; yüksek yapıda |
| H5 | Yavaş yörünge | Saniyede 2 ile 4 derece | Yapının hacmi; kahraman plan |
| H6 | Havadan süzülme | 2 ile 5 m/sn | Kuşbakışı; yüksekte hız yavaş algılanır |
| H7 | Sabit | Yok | Yalnızca sahnede hareket varsa: yaprak, su, insan, ışık değişimi |

Hareket yumuşak başlar ve yumuşak biter; plan içinde hız değişmez.

### Plan listesi şablonu

Kapı 10'da `<veri>/plan-listesi.md` olarak yazılır ve onaylatılır. Plan kodu `PL` ile başlar; `P` kodu hava profilinindir.

| Kod | Plan türü | Durağan reçete | Hareket | Süre | Profil | Not |
|---|---|---|---|---|---|---|
| PL01 | Açılış (çevre ya da ayrıntı) | R7 | H3 | 4 sn | | Yapı henüz görünmez ya da bulanık |
| PL02 | Geniş | R4 | H6 | 5 sn | | Yerleşim |
| PL03 | Geniş | R1 | H5 | 6 sn | | Kahraman plan |
| PL04 | Orta | R3 | H1 | 5 sn | | Avlu |
| PL05 | Orta | R6 | H3 | 4 sn | | Sokaktan |
| PL06 | Ayrıntı | R8 | H2 | 4 sn | | Giriş |
| PL07 | Ayrıntı | R8 | H7 | 3 sn | | Malzeme; yaprak gölgesi oynar |
| PL08 | Kapanış (geniş) | R1 | H2 | 6 sn | Blue hour (P05) | Işıklar yanmış |

Bu sekiz plan yaklaşık 37 saniyedir. Süre karttaki `film` alanına göre plan eklenerek ya da çıkarılarak ayarlanır; plan süreleri uzatılmaz.

### Profil ve süreklilik

- Bir film içinde profil değişebilir (gündüzden blue hour'a), ama aynı profildeki planlar art arda gelir.
- Art arda gelen planlarda güneş yönü ve gölge tutarlıdır.
- Kare hızı karttaki `film` alanındadır: 25 kare/sn, kullanıcı isterse 24 ya da 30. Sosyal medya için ayrıca dikey sürüm isteniyorsa planlar dikey kadrajla **yeniden** render edilir.

## Sunum modu ve dijital ikiz

Burada uygulamanın nasıl davranacağı yazar; kurulması ve paketlenmesi `gates/12-performans.md`, "Uygulamayı kur ve paketle" bölümündedir.

### Gezinti

- Yürüyüş hızı 1,2 ile 1,5 m/sn; göz yüksekliği 1,6 m.
- Kamera hiçbir yüzeyin içinden geçmez: çarpışma açık, dar yerlerde kamera duvara gömülmez.
- Baş hareketi yumuşak; ani dönüş yok. Görüş açısı 60 ile 75 derece (geniş açı bulantı yapar ve oranları bozar).
- Kullanıcı sahnenin dışına çıkamaz; görünmez sınır çevrenin yakın halkasında.

### Duraklar

Her durak bir durağan reçeteye karşılık gelen hazır bakış noktasıdır. Kullanıcı tek tuşla durağa gider; geçiş yumuşak bir kamera hareketidir ya da kısa bir kararmadır (yüzeylerin içinden uçarak geçmez).

En az, projede varsa: kahraman bakış (R1), avlu (R3), kuşbakışı (R4), giriş (R8), bir balkon (R9).

### Zaman ve hava

Gün eğrisi `profiles/hava-profilleri.md` içindeki duraklarla. İlk sürümde kullanıcı hazır duraklardan seçer, hava seçenekleri ayrı düğmelerdir; saatin serbestçe kaydırılması sonraki sürümün işidir.

### Dijital ikiz ek kuralları

- Ölçü doğruluğu Kapı 1'deki sınırla korunur; hiçbir görsel iyileştirme ölçüyü değiştirmez.
- Veri katmanı (daire bilgisi, alan, durum) görsel katmandan ayrıdır; ilk sürümde yoktur.
- Performans hedefi Kapı 12'de ölçülür.
