# Tam otomatik çalışma politikası

Kartta `calisma_bicimi: tam-otomatik` ise geçerlidir. Amaç: kullanıcı bilgisayar başında değilken iş aksamadan ilerlesin ve bitsin; döndüğünde her şeyi görebilsin ve istediğini geri alabilsin.

## Temel kural

**Geri alınabilen her şey serbest, geri alınamayan bekler.**

## Ne değişir

1. **Soru sorulmaz.** Kapı onayı beklenmez.
2. **Kapılar kalkmaz, hakem değişir.** Kullanıcının göz kararının yerini sayısal sınırlar ve referans kıyası alır.
3. **"Kısmen" yoktur.** Kapı ya sınırları geçer ya da iş yeniden denenir.
4. **Seçimlerde sıra bellidir:**
   1. Zorunlu ürün
   2. Tercihli ürün
   3. Onaylanmış projelerde en çok kullanılan
   4. Hiçbiri yoksa: o kalem bekletilir
5. **Her seçim** varsayım defterine `otomatik-karar` olarak, nedeniyle yazılır.
6. **Çelişkilerde** `policies/sadakat.md` içindeki öncelik sırası sorulmadan uygulanır ve `otomatik-karar` olarak yazılır.

## Bekleyen beş şey

Bunlar işi durdurmaz; yalnızca o kalem kullanıcının dönüşünü bekler.

1. **Silme.** Hiçbir şey silinmez; eski hal gizlenir ve kontrol noktasında durur.
2. **Kilitli öğeyi yerinde değiştirme.** İyileştirme görürsen ayrı katmanda alternatif olarak hazırla; asıl sahneye dokunma.
3. **Müşteriye gönderme.** Hiçbir şey dışarı gönderilmez.
4. **Bütçe üstü harcama.** Kartta yazan bütçeyi aşan ücretli model, doku ya da üretim kredisi kullanılmaz. Bütçe "harcama yok" ise hiçbir ücretli işlem yapılmaz.
5. **Son işlemin üçüncü basamağı.** Tüm görüntüyü yeniden üreten manipülasyon uygulanmaz; kare `insan-gozu-gerekli` olarak işaretlenir.

Ayrıca: 1 cm ve üstü teknik kaydırma, depoda karşılığı olmayan malzeme ve skill kurallarında değişiklik de bekler.

## Takılan iş

Bir kapı **üç denemede** sınırları geçemezse:

1. Kartta durumu `insan-gozu-gerekli` yap; ne denendiğini ve hangi ölçümün tutmadığını yaz.
2. O kapıya bağlı olmayan işlere geç. Bağımlılık: bir kapı ancak kendinden önceki katman geçildiyse yargılanabilir; ama hazırlık işleri (örneğin kamera adaylarının hesaplanması, ihtiyaç listesindeki ürünlerin içeri alınması) önden yapılabilir.
3. Yapılabilecek bağımsız iş kalmadıysa dur ve özet raporu yaz.

Aynı adımı aynı şekilde tekrar etme; her deneme farklı bir düzeltme içermeli.

## Raporlama

- **Her kapıdan sonra** önce/sonra görselleri ve kapı raporu `<proje>/unreal-reality/raporlar/` altına yazılır. Kıyas görselleri `kiyas/` altında durur.
- İş günlüğü her adımda güncellenir.
- Çalışma bittiğinde ya da durduğunda **dönüş özeti** yazılır (`raporlar/donus-ozeti.md`):
  1. Nereye kadar gelindi
  2. Verilen tüm otomatik kararlar, tek liste halinde; her birinin nasıl geri alınacağı
  3. `insan-gozu-gerekli` işaretli işler ve nedenleri
  4. Bekleyen beş şeyden hangilerinin beklediği
  5. Harcanan kredi ya da ücret

## Dönüşte

Kullanıcı döndüğünde önce dönüş özetini göster. Otomatik kararları toplu onaya sun: hepsini onayla, tek tek bak, şunları geri al. Onaylanan kararlar `onaylandi` olur ve kilitlenir; geri alınanlar kontrol noktasından döndürülür.

## Çökme

Tam otomatikte çökme koruması daha da önemlidir: `policies/cokme-korumasi.md` eksiksiz uygulanır. Üçüncü çökmede o adım durdurulur, `insan-gozu-gerekli` olarak işaretlenir ve bağımsız işlere geçilir.
