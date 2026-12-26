# Stüdyo kütüphanesi: kalite hedefi

Bu klasör "bizim çıtamız bu" diye seçilmiş örnekleri tutar. `real/` gerçeklik ölçüsüdür, Pinterest panoları hava hedefidir; buradakiler **ulaşılmak istenen bitmiş iş kalitesidir.**

Proje başında sorulur: "Referans olarak kütüphanedekileri mi kullanayım, eklemek istediğin var mı?" Müşterinin verdiği referanslar projenin kendi klasöründe kalır; kullanıcı isterse proje sonunda buraya eklenir (Kapı 15). Skill'in ürettiği ve kullanıcının beğendiği kareler de aynı yolla eklenebilir.

## Render görselleri

Kaynak: ReRender ile üretilmiş 12 görsel (25 Aralık 2026'da eklendi). Yapay zekâ çıktısı oldukları için ayrıntıda fiziksel hata içerebilirler; ışık, ton, malzeme zenginliği ve kadraj için örnektirler, ölçü ya da yapım ayrıntısı için değil.

### `render-exterior/`

| Dosya | Saat ve hava | Kamera reçetesi | Öne çıkan |
|---|---|---|---|
| `coastal-hotel` | Berrak ikindi | Eğik kuşbakışı | Teraslı kütle, her terasta üç katmanlı bitki |
| `coastal-villa` | Akşam golden hour | Ön plan çerçeveli | Dal ve çalı ön planda, havuz yansıması, iç ışık yanıyor |
| `courtyard-house` | Kapalı, ıslak zemin | Avlu, tek kaçış noktası | Yanık ahşap, yosun, ıslak taş; iç ve dış ışık dengesi |
| `forest-residence` | Sis | Kahraman üç çeyrek | Brüt beton kalıp izi, sisle derinlik, sıcak pencereler |
| `hillside-residence` | Akşam blue hour | Eğik kuşbakışı | Basamak ve duvar dibi ışıkları, karanlık aralıklar |
| `terraced-housing` | Sabah golden hour | Sokak, yaya gözü | Tuğla sıra ev, cepheye düşen yaprak gölgesi, parke taşı |

### `render-interior/`

İç mekân profilleri kurulurken kullanılacak: `boutique-lobby`, `double-height-loft`, `indigo-library`, `minimal-stair`, `modern-cafe`, `sunlit-living`.

### Ölçümler (ortanca)

| Klasör | Parlaklık | Kontrast (stop) | Doygunluk | Renk sıcaklığı |
|---|---|---|---|---|
| `render-exterior` | 0,20 | 5,6 | 0,33 | 5900 K |
| `render-interior` | 0,20 | 5,5 | 0,37 | 4960 K |
| `real/daytime-clear` ile kıyas | 0,23 ile 0,30 | 4,6 ile 6,0 | 0,20 ile 0,32 | 6500 ile 7200 K |

Bunlar ilk ölçümdür, yalnızca bağlamdır; kare yargılanırken `profiles/sinirlar.json` kullanılır.

### Bu görsellerden çıkan kurallar

1. **Doygunluk gerçek fotoğrafa yakın, renk sıcaklığı daha sıcak.** Çıta olarak seçilen görünüm, gerçekçi sınırların üst kenarında ve yaklaşık 600 ile 1000 K daha sıcak duruyor. Sunum ayarının sınırı `profiles/sinirlar.json` içindedir ve gerçek fotoğraflardan türetilir (gerçekçi sınır, biraz daha yüksek doygunluk payıyla); bu klasördeki görseller sınır hesabına girmez.
2. **Hiçbir karede patlama yok.** Parlak alan oranı sıfıra yakın; gökyüzü ve güneş alan yüzeyler ayrıntısını koruyor.
3. **Işık hep yandan ve alçaktan geliyor.** Öğle güneşi olan kare yok; cephede uzun gölge ve yaprak gölgesi var.
4. **Pencerelerin arkası dolu.** Gündüz karelerinde bile iç mekân görünüyor ve sıcak ışık yanıyor; boş, kara cam yok.
5. **Bitki mimariye değiyor.** Teras kenarından sarkan, duvar dibinden çıkan, ön planda kadraja giren bitki her karede var.
6. **Malzeme sayısı az.** Her karede iki ya da üç ana malzeme (taş, ahşap, cam) ve hepsi sıcak nötr tonlarda.
7. **Blue hour'da gökyüzü hâlâ aydınlık.** `hillside-residence` karesinde gökyüzü mavi, armatürler alçak ve aralarında karanlık var; Lighting panosundaki kuralla aynı.

## Videolar

Videoların kendisi repoda tutulmaz; bağlantı ve çözümleme tutulur. Ölçümler 1080p akıştan, her videoda eşit aralıklı 24 ile 72 kare küçültülerek alındı; durağan görsellerdeki ölçümlerle kabaca kıyaslanabilir, kontrast değeri sıkıştırma nedeniyle daha yüksek çıkar.

| Kod | Bağlantı | Yükleyen | Süre | Tür |
|---|---|---|---|---|
| V01 | https://www.youtube.com/watch?v=4SRDX6Rmr3o | oguzhandagdelen | 40 sn | Dış mekân tanıtım filmi (Unreal 5.4, Lumen) |
| V02 | https://www.youtube.com/watch?v=VGNEHc1XYWk | Soyhan Yazgan | 12 sn | İç mekân kısa film |
| V03 | https://www.youtube.com/watch?v=WDzT6Pesy7w | Sergei Tishkin | 4 dk 33 sn | İç mekân filmi ve etkileşimli gezinti |

| Kod | Parlaklık | Kontrast (stop) | Doygunluk | Renk sıcaklığı | Siyaha yakın alan |
|---|---|---|---|---|---|
| V01 | 0,25 | 6,3 | 0,33 | 7540 K | %2 |
| V02 | 0,13 | 8,8 | 0,28 | 5680 K | %19 |
| V03 | 0,13 | 7,6 | 0,18 | 5980 K | %11 |

### V01: dış mekân tanıtım filmi

- Tropik bitki örtüsü içinde beyaz, kavisli bir villa; kapalı ve yumuşak gün ışığı.
- **Kurgu sırası:** yaprakların arasından başlar, ön plandaki arabanın ayrıntısına geçer, bina en son ve yaprakların arkasından açılır. Bina ilk karede gösterilmez.
- **Ön plan her planda var:** yaprak, dal ya da araç kadrajın bir kenarını kapatır ve bulanıktır; derinlik buradan gelir.
- Uzun odak ve sığ alan derinliği; kamera yavaş ve tek yönde hareket eder.
- Sinema oranı (üstte ve altta siyah bant).
- Ton: doygunluk ve kontrast gerçek gündüz fotoğraflarının sınırları içinde, renk biraz soğuk. Gerçekçi ayarın videodaki karşılığı.

### V02: iç mekân kısa film

- Koyu ahşap ve koyu duvarlı daire; pencereden jaluzi arasından gelen tek güçlü gün ışığı.
- **Dört plan, her biri yaklaşık 3 saniye:** geniş salon, mutfak tezgâhı ayrıntısı, çok yakın nesne çekimi (netlik kaydırmalı), yatak odası.
- Karanlık bırakmaktan çekinmiyor: görüntünün beşte biri siyaha yakın, ama parlak tarafta patlama yok.
- Doğrusal aydınlatma şeridi tezgâh üstünü sıyırıyor; malzeme dokusu bu ışıkla okunuyor.

### V03: iç mekân filmi ve etkileşimli gezinti

- Nötr, düşük doygunluklu palet (0,18): gri, meşe, siyah deri. Renk yalnızca manzaradan ve sıcak aydınlatmadan geliyor.
- İlk bölüm film: tepeden nesne çekimleri, yavaş kaydırmalar, aynı odanın farklı açıları.
- İkinci bölüm **etkileşimli gezinti:** ekranda bir noktadan diğerine geçiş düğmeleri, görünümler arası gezinme okları ve menüye dönüş var. Dijital ikiz ve sunum modu için arayüz örneği.
- Aydınlatma: raf arkası ve tavan çevresi gizli şerit ışık, tek tek sarkıtlar; pencere dışında gerçek şehir manzarası.

### Videolardan çıkan kurallar (kamera hareketi reçeteleri için)

1. **Açılış binayla yapılmaz.** Önce ortam ya da ayrıntı, sonra bina.
2. **Plan sırası: geniş, orta, ayrıntı.** Her mekânda en az bir çok yakın nesne ya da malzeme planı bulunur.
3. **Plan süresi 3 ile 6 saniye;** kamera her planda tek bir hareket yapar (ileri, yana ya da yukarı), birleşik hareket yoktur.
4. **Hareket yavaştır.** Hız hissi kurgudan gelir, kameradan değil.
5. **Sığ alan derinliği ve ön plan** dış mekânda yaprak ve araçla, iç mekânda nesneyle kurulur.
6. **Karanlık korunur.** İç mekânda gölgeler doldurulmaz; parlak taraf patlatılmaz.
7. **Etkileşimli gezintide arayüz küçük ve sade** kalır; görüntünün önüne geçmez.
