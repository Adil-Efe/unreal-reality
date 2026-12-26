# Kapı 6: Peyzaj

**Katman:** yüzey. **Soru:** bitkiler gerçekten orada mı büyümüş, yoksa yerleştirilmiş mi?

## Giriş koşulu

Kapı 5 geçildi. Envanterde bitki ihtiyaçları belli. Kartta `peyzaj`, `konum` ve hava profillerinin mevsimi yazıyor.

## Sadakat

| Kartta | Sınıf | Ne yaparsın |
|---|---|---|
| Çizimde yerleşim var | Yerleşim kilitli; tür belirtilmemişse tür yorumlanan | Konumlara uy; tür seçimini varsayım defterine yaz |
| Yalnızca tarif var | Yorumlanan | Tarife göre yerleşim öner, onaylat |
| Hiçbir şey yok | Serbest | Aşağıdaki kurallara göre tasarla, önizlemeyle onaylat |

## Tür seçimi

Tür, parselin bulunduğu yerin iklimine ve mevsime uyar; stüdyonun şehrine bakılmaz. Depodaki ürün uygun değilse kullanılmaz. İklim dışı tür yalnızca stüdyo ya da müşteri isterse girer; kimin istediğini varsayım defterine yaz.

**Konya** (karasal iklim: sıcak kuru yaz, soğuk karlı kış):

- Uygun: yaprak döken ağaçlar (çınar, ıhlamur, akçaağaç, dişbudak, akasya, huş, at kestanesi), iğne yapraklılar (karaçam, sedir, ardıç, mavi ladin), süs meyveleri, gül, lavanta, şimşir ve kurakçıl çalılar, serin iklim çimi.
- Uygun değil: zeytin, narenciye, palmiye, sekoya ve tropik türler.
- Bu liste başlangıçtır; yerel bir peyzaj kaynağıyla doğrulanıp `depot/` altına taşınacak.

**Başka yer:** o iklimde yetişen türleri sen öner, tek listede onaylat.

**Mevsim:**

| Mevsim | Yaprak döken ağaç | Çim | Çiçek |
|---|---|---|---|
| İlkbahar | Taze, açık yeşil; bazıları çiçekte | Canlı | Var |
| Yaz | Koyu, dolgun yeşil | Canlı; sulanmayan yerde sararma | Az |
| Sonbahar | Sarı, turuncu, kızıl; yerde yaprak | Soluk | Yok |
| Kış | Yapraksız dallar | Soluk, kahverengi; kar profili varsa örtülü | Yok |

İğne yapraklılar dört mevsim yeşildir; kış karesinde yeşili onlar taşır. Yazı kurak geçen yerde (Konya böyledir) parsel dışındaki sulanmayan zemin yazın kuru ot ve topraktır; çim parsel içinde kalır.

**İkinci mevsim.** Hava profillerinde birden çok mevsim varsa peyzaj karttaki `mevsim` için `UR_Peyzaj`, öteki mevsim için `UR_Peyzaj_<mevsim>` (örnek `UR_Peyzaj_kis`) katmanında kurulur. Bitkilerin yeri ve boyu aynı kalır; yaprak, çim ve çiçek değişir. Aynı anda yalnızca bir katman görünür, bu yüzden her biri tek başına eksiksizdir (iğne yapraklılar ve havuz ikisinde de bulunur). Hangisinin görüneceği ışık durumunda saklanır (Kapı 7).

## Yapı kuralları

1. **Üç katman:** yer örtücü (çim, yonca, alçak bitki), çalı (çit, orta boy), ağaç. Her alanda en az ikisi, projede üçü de bulunur. Tek katmanlı peyzaj maket gibi durur.
2. **Çim tekdüze olmaz.** Kentucky Bluegrass içine White Clover ve yer yer seyrelme karışır; boy ve ton değişir. Kenarlarda ve gölgede daha seyrek.
3. **Geçiş bölgeleri ayrıca kurulur.** Gerçekçilik en çok burada bozulur:
   - Çim ile kaldırım: keskin çizgi değil; hafif taşma, toprak şeridi ya da kenar taşı.
   - Ağaç dibi: çıplak toprak, malç ya da ızgara; çim gövdeye kadar gelmez.
   - Duvar dibi: bitki duvara değer ya da arada çakıl şeridi bulunur.
   - Bordür ve derzler: aralardan çıkan ot ("hafif yaşanmış" ve üstü).
4. **Bitki mimariye değer.** Teras kenarından sarkan, duvar dibinden çıkan, ön planda kadraja giren bitki. Stüdyo kütüphanesindeki her karede bu var. Ön planı karttaki `taslak` kameralara göre kur.
5. **Gruplar halinde ve düzensiz.** Aynı tür üçlü, beşli gruplarda; eşit aralıkla dizilmez (çizimde aks varsa aksa uyulur ama bitkiler birebir aynı olmaz).
6. **Her kopya farklı.** Aynı model yan yana kullanılıyorsa dönüş, ölçek (yüzde 85 ile 115) ve mümkünse çeşit farklı.
7. **Yaş tutarlı.** Belirtilmediyse peyzaj yaklaşık beş yıllık gösterilir: ne çıplak fidan ne yetişkin ağaç; varsayım defterine `serbest` olarak yaz. Karttaki `eskitme` yeni teslim ise fidan boyu ve destek kazığı. Mevcut ağaç korunuyorsa referansta belirtilmiştir.
8. **Rüzgâr.** Hareketli çıktılarda bitkiler hafifçe hareket eder; tamamen durağan bitki ölü görünür. Path Tracer'da hareketli bitkinin doğru render edildiğini depodaki ürün kaydından kontrol et.
9. **Yakın plan ağacı yoksa** (Kapı 2'de ürün seçilemediyse) ağaç katmanı orta ve uzak planda kurulur, eksik rapora yazılır; kapı bu yüzden kilitlenmez.
10. **Havuz ve süs havuzu bu kapıda kurulur,** envanterdeki su ürünüyle.

Her şey `UR_Peyzaj` katmanına gider; ikinci mevsim kendi katmanına.

## Otomatik kontrol

| Kontrol | Geçme koşulu |
|---|---|
| Zemine oturma | Havada kalan ya da gömülmüş bitki yok; eğimli zeminde gövde dik |
| Çakışma | Bitki yapının, yolun ya da başka bitkinin içinden geçmiyor |
| Ölçek | Ağaç boyları türüne ve yaşına uygun; 1,7 m insan figürüyle kıyasla tutarlı |
| Tekrar | Aynı model, aynı dönüş ve aynı ölçekle komşu konumda yok |
| Üç katman | Her peyzaj alanında en az iki katman, alanların toplamında üçü de var |
| Tür ve mevsim | Türler parselin iklimine uygun ya da isteyen defterde yazılı; yaprak durumu mevsimle tutarlı. Mevcut sahnedeki uyumsuz tür eksik sayılmaz, bilgi olarak yazılır |
| Yerleşim | Çizimde yerleşim varsa çizili bitki alanlarının ve ağaçların en az dört noktası köşe ölçümünde GEÇTİ (`gates/01-aktarim.md`, "Köşe ölçümü"); bindirme görseli yalnızca gözle bakmak içindir |
| Geçiş | Çim ile sert zemin arasında boşluk ya da jilet gibi çizgi yok |
| Yaprak | Güneşe karşı karede (ışık bitkinin arkasından gelirken) yapraklar ışık geçiriyor, siyah leke gibi durmuyor |
| Su | Yüzeyi yatay; kenarında boşluk ya da taşma yok |
| Yük | Üçgen ve örnek sayısı çıktı türünün bütçesinde (dijital ikiz ve sunum modunda Kapı 12 ölçer) |

## Referans kıyası

Peyzajın göründüğü kıyas kameralarından önce/sonra; muayene ışığında, yandan ışık açıkken (`gates/04-malzeme.md`, "Muayene ışığı"): bitkinin hacmi böyle görünür. Ayrıca:

- İkinci mevsim varsa aynı kareler o katman görünürken de.
- Hiçbir kıyas kamerasının görmediği peyzaj alanı için göz hizasından bir kare.
- "Yaprak" kontrolü için bir deneme karesi (`recipes/render.md`, "Kare alma"): güneş bu kapıda kapalıdır, yandan ışığı bitkinin arkasına al.

Gerçek fotoğraf `references/README.md`, "Kıyas fotoğrafı nasıl seçilir" kuralıyla seçilir. Sohbette ayrıca göster:

- `references/craft/landscape/`,
- `references/studio/render-exterior/` (bitkinin mimariye değmesi),
- Mevsime göre `references/season/`.

## Soru

"Peyzaj istediğiniz gerçeklik seviyesine ulaştı mı?" (Evet · Hayır, şurası · Kısmen, devam et ama not al).

## Kayıt

Tür seçimleri ve serbest yerleşimler varsayım defterine; kullanılan ürünler envantere; rapor `raporlar/06-peyzaj-<tarih>.md`.

## Sık hatalar

- Halı gibi tekdüze, kusursuz çim.
- Eşit aralıklı, aynı boyda, aynı yöne bakan ağaç sırası.
- İklime uymayan gösterişli türler.
- Bitkilerin yapıdan uzak, ayrı adacıklarda durması.
- Yaz karesinde sonbahar ağacı ya da tersi.
