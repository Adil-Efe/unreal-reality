# Son işlem politikası

Render'dan sonra, teslimden önce uygulanır (Kapı 14).

## Hedef

**Unreal'den çıkan kare tek başına teslim edilebilir olmalıdır.** Manipülasyon yalnızca bu tutmadığında devreye giren kurtarma adımıdır ve tek amacı görüntüyü gerçeğe yaklaştırmaktır. Tasarım değiştirilmez, öğe eklenmez ya da çıkarılmaz.

## Akış

1. Final kareyi ölç (`profiles/` içindeki sınırlar). Ölçüm **müşterinin göreceği karede** yapılır.
2. **Sınırları geçiyorsa** soru sorma; kare olduğu gibi teslime gider.
3. **Geçmiyorsa** ya da kullanıcı kareyi yetersiz bulduysa: sorunu adlandır, en düşük uygun basamağı öner ve sor:
   - Önerilen basamağı uygula (Önerilen)
   - Başka basamak seç
   - Manipülasyon yapma, Unreal'de düzelt
   - Olduğu gibi teslim et
4. Sonucu önce/sonra olarak göster; "İstediğiniz gerçeklik seviyesine ulaştı mı?" diye sor.

Karttaki `manipulasyon` alanı şıkları daraltır: `hayir` ise yalnızca ölçüm ve "Unreal'de düzelt" kalır; `yalnizca-renk-ton` ise yalnızca birinci basamak önerilir.

## Üç basamak

Kural: **sorunu çözen en düşük basamak kullanılır.**

| Basamak | Sorun | Araç | Sadakat riski |
|---|---|---|---|
| 1. Renk ve ton | Görüntü yapay, düz ya da fazla temiz | Adobe bağlayıcısı (ayar, ton, efekt) | Yok |
| 2. Bölgesel düzeltme | Tek bir bölge kötü: çim, gökyüzü, bir ağaç, zemin birleşimi | Adobe bağlayıcısı (tarifle seçim ve üretken dolgu) | Düşük |
| 3. Tüm görüntü | Genel gerçeklik hissi eksik | ChatGPT, Google Flow ya da ReRender (kullanıcıya sorulur) | Yüksek |

**Birinci basamak** çoğu "yapay duruyor" şikâyetini çözer: hafif gren, mercek kusuru, parlak alanlarda yumuşama, gölgelerde hafif renk, kontrast ve renk dengesi. Geometriye dokunmaz.

**İkinci basamak** yalnızca seçili alanı değiştirir. Seçim mimariye taşmamalıdır; taşıyorsa maskeyi daralt.

**Üçüncü basamak** görüntünün tamamını yeniden üretir ve mimariyi fark edilmeden değiştirebilir. İki önlem zorunludur:

1. **Geri bindirme.** Üretilen görüntü Unreal çıktısının üzerine katman olarak konur; mimari, Unreal'den çıkan nesne kimliği maskesiyle özgün haline döndürülür. Yapay zekâ yalnızca çevreyi, bitkiyi, gökyüzünü ve atmosferi iyileştirmiş olur.
2. **Bindirme kontrolü.** Maskelenmeyen yerlerde de kenar çizgileri Unreal çıktısıyla karşılaştırılır. Kilitli öğelerde (cephe çizgileri, boşluklar, kat sayısı) kayma varsa kare geçmez.

Üçüncü basamak **tam otomatikte uygulanmaz**; kare `insan-gozu-gerekli` olarak işaretlenir.

## Değişmez kurallar

- **Unreal çıktısı ana kopyadır.** Her zaman saklanır; işlenmiş görüntü onun üzerine yazılmaz. Dosya adları: `K01_profil_ana.exr`, `K01_profil_ana.png`, `K01_profil_islenmis.png`.
- **Sayısal sınırlar son görüntüye uygulanır.** Manipülasyondan sonra kare yeniden ölçülür; sınır dışına çıktıysa (örneğin doygunluk arttıysa) geçmez.
- **Ücretli işlem bütçeye tabidir.** Üretken dolgu ve yapay zekâ üretimi kredi harcayabilir; karttaki bütçe aşılmaz.
- **Görsel dış servise yüklenmeden önce** kullanıcının bu projede manipülasyona izin verdiği karttan doğrulanır.

## Manipülasyon bir eksiği gösterir

Uygulanan her manipülasyon üç yere yazılır:

1. Kartın "manipülasyon kayıtları" tablosuna: kare, basamak, araç, neden.
2. `catalog/hata-katalogu.md` dosyasına: Unreal tarafında neyin eksik kaldığı.
3. İlgili kapıya iş olarak: örneğin "çim yapay duruyordu" notu peyzaj kapısının çim reçetesine döner.

Aynı neden üç projede tekrar ederse ilgili kapının reçetesi için kural değişikliği öner.

**Başarı ölçüsü:** manipülasyon gerektiren karelerin oranı projeden projeye düşmelidir. Her proje raporunda bu oran ve önceki projelerle kıyası yer alır.

## Doğrulanacaklar

Adobe bağlayıcısı henüz denenmedi. İlk kullanımda şunları ölç ve bu dosyayı güncellemeyi öner:

- Doğrusal EXR kabul ediyor mu? Etmiyorsa birinci basamak 16 bit görüntü üzerinde yapılır.
- Dışarıdan maske kabul ediyor mu? Etmiyorsa geri bindirme yerelde betikle yapılır.
- Çözünürlük sınırı ve kredi tüketimi nedir?
