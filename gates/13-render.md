# Kapı 13: Render

**Katman:** çıktı. **Soru:** Unreal'den çıkan kare tek başına teslim edilebilir mi?

Hedef budur. Manipülasyon (Kapı 14) bir kurtarma adımıdır, planın parçası değil.

## Giriş koşulu

Kapı 11 geçildi (ve varsa Kapı 12). Kameralar kilitli.

Ayarlar ve şablonlar: `recipes/render.md`. Şablonlar test sahnesinde ölçülerek sabitlenir; forumdan ezber ayar kullanılmaz.

## Profil seçimi

| Profil | Yol | Ne için |
|---|---|---|
| Kahraman kare | Path Tracer | Durağan kareler; camlı cepheler |
| Film | Süre varsa Path Tracer, yoksa Lumen | Tanıtım filmi |
| Canlı | Lumen, gerçek zamanlı | Sunum modu, dijital ikiz (Kapı 12'de ölçüldü) |

Film için karar sorulur: toplam kare sayısını ve deneme karesinden hesaplanan tahmini süreyi iki yol için de göster; kullanıcı seçer. Tam otomatikte: tahmini süre karttaki süre sınırını aşmıyorsa Path Tracer, aşıyorsa Lumen; sınır yoksa Lumen ile render alınır ve Path Tracer seçeneği dönüş özetinde sunulur.

## Render merdiveni

Pahalı render'a boşuna girmemek için dört basamak; her basamak bir öncekini geçmeden başlamaz.

| Basamak | Ne | Amaç | Karar |
|---|---|---|---|
| 1. Önizleme | Düşük çözünürlük, düşük örnek | Kadraj, ışık, görünür kusur | Gözle; saniyeler |
| 2. Deneme | **Son ayarlarla**, küçük boyut (uzun kenar yaklaşık 1280) | Sayısal sınırlar burada ölçülür | `measure_frame.py`; kıyas ve soru |
| 3. Titreme denemesi | Son ayarlarla 2 saniyelik parça (yalnızca film) | Kareler arası tutarlılık | Fark haritası; Kapı 11 ölçütü |
| 4. Final | Tam çözünürlük, tam örnek | Teslim | Yeniden ölçüm |

Gerçeklik sorusu **2. basamakta** sorulur: "İstediğiniz gerçeklik seviyesine ulaştı mı?" Onaydan sonra finale geçilir; final yalnızca boyut ve temizlik farkı taşımalıdır. Final, denemeden belirgin farklı çıkarsa (parlaklık, renk) bir ayar çözünürlüğe bağlıdır; bul, düzelt, kataloğa yaz.

## Kurallar

1. **İki yol aynı görünmeli.** Proje hem Path Tracer hem Lumen çıktısı içeriyorsa aynı kameradan ikisini karşılaştır. Belirgin fark varsa neden Lumen ayarı ya da malzemedir; Path Tracer karesi doğruluk ölçüsüdür.
2. **Path Tracer örnekleri:** durağan karede tüm örnekler uzamsal, zamansal örnek 1. Animasyonda uzamsal 1 ve çok sayıda zamansal örnek, hareket bulanıklığı referans modunda.
3. **Gürültü giderici** yeterli örnekten sonra uygulanır; parlak nokta hatalarını temizlemez. Parlak nokta varsa kaynağını bul (çok parlak küçük ışık, çok parlak yansıtıcı yüzey).
4. **Isınma kareleri** her şablonda tanımlıdır; ilk karede bozukluk varsa önce ısınmayı artır.
5. **Çok büyük baskı:** parçalı Lumen render yerine Path Tracer. Parçalı render'da ekran uzayı efektleri ve zamansal kenar yumuşatma çalışmaz.
6. **Path Tracer sınırları:** taban rengi 0,8 üstü yüzeyler render'ı yavaşlatır (Kapı 4'te sınırlandı); hacimsel bulut ve sis kısmen desteklenir; HDRI arka plan nesnesi uyumlu değildir. Profildeki efekt Path Tracer'da görünmüyorsa deneme karesinde fark edilir: kullanıcıya söyle, uyumlu yöntemi öner.
7. **Her kare için çıktılar:**
   - Doğrusal EXR (ton eğrisi kapalı), renk işlemi için: `K01_<profil>_ana.exr`
   - Doğrudan kullanılacak görüntü: `K01_<profil>_ana.png`
   - Nesne kimliği katmanı (Kapı 14'te mimari maskesi için): `K01_<profil>_maske.png`
   - Dikey kare ayrı render edilir: `K01D_...`
8. **Uzun render'da çökme koruması:** film kare kare diske yazılır; çökmede kalan kareden devam edilir, baştan başlanmaz.
9. **Bilgisayar boşta kalmasın, ama kullanıcıyı da kilitlemesin.** Uzun render başlamadan tahmini süreyi söyle.

## Otomatik kontrol

| Kontrol | Geçme koşulu |
|---|---|
| Sayısal sınırlar | Deneme ve final karede `measure_frame.py` KALDI vermiyor |
| Çözünürlük | Karttaki teslim boyutunda; en-boy oranı formatla aynı |
| Gürültü | Düz yüzeylerde ve gölgelerde görünür gren ya da leke yok |
| Parlak nokta | Tek tük çok parlak piksel yok |
| Eksik kare | Filmde kare sayısı tam; hiçbir kare siyah, bozuk ya da öncekinden belirgin parlak değil |
| Titreme | Film denemesinde Kapı 11 ölçütü sağlanıyor |
| Deneme ile final | Ortalama parlaklık ve doygunluk farkı küçük |
| Dosyalar | Her kamera ve profil için ana EXR, ana görüntü ve maske var; adlar kurala uygun |

## Referans kıyası

Deneme karesi, yanında: `references/real/` içindeki ilgili klasör (gerçeklik), `references/studio/` içindeki ilgili kare (kalite hedefi), müşteri referansı. Önce/sonra: Kapı 7'deki profil karesi ile deneme render'ı.

## Kayıt

Kartın render kayıtları tablosu: kamera, profil, yol, şablon, süre, ölçüm. İşe yarayan ve yaramayan ayarlar kataloğa. Rapor `raporlar/13-render`.
