# E yolu: hazır projeyi yalnızca ayarlarla gerçekçi yap

Bitmiş bir Unreal projesini, **dokusuna, modeline ve yerleşimine dokunmadan** deneme sahnesinde ulaşılan ışık, malzeme ve render ayarlarına getirmek. Sahne kurulmaz, ürün indirilmez, nesne eklenmez.

**Durum: aday.** Değerler deneme sahnesinden ölçülerek çıkarıldı; neyin denendiği `recipes/unreal-paketi.md`, "Neyin denendiği" tablosundadır.

## 1. Ne değişir, ne değişmez

| Değişir | Değişmez |
|---|---|
| Güneş, gökyüzü, pus, poz, film eğrisi | Dokular ve asıl malzeme dosyaları |
| Yüzeyin pürüz, parlama, kabartma, kontrast ayarı ve geniş alandaki hafif ton farkı | Yüzeyin ana rengi ve malzemenin türü |
| Bitki yeşili, gerçek aralığın altındaysa (ayrıca sorulur) | Bitkinin türü, yeri, sayısı; yeşil olmayan yaprak |
| Var olan lambanın kaynak boyutu, menzili, gölgesi; akşam penceresi patlıyorsa şiddeti | Lambanın yeri, sayısı, rengi |
| Render ayarları | Bina, eşya, araç, insan, kamera kadrajı |

Nasıl: her malzemenin **kopyasının** sonuna aynı ayar katmanı eklenir ve kopya, yalnızca çalışma seviyesindeki yüzeye atanır. Paketlerin kendi ayar adlarına güvenilmez: adlar her pakette başkadır, değerleri de anlamlı olmayabilir. Eski atamalar `geri-alma.json` dosyasına yazılır; `--geri` yüzeyleri ve lambaları ilk haline döndürür. Işık kurulumu bu komutla geri alınmaz: iş kopyada yürüdüğü için asıl seviye zaten eski ışığıyla durur.

**Bu yolun çözemedikleri.** Bunları işe başlamadan söyle, bittiğinde raporda adıyla listele:

- Düşük çözünürlüklü ya da tekrar eden doku, kaba bitki modeli, boş oda, eksik perde, düz kutu komşu bina, eksik yaşam izi, pencereyle hizasız taş derzi.
- Verniksiz araba boyası ve arabanın yansıtacağı boş çevre (T12, T25); insanların ten ve giysi rengi.

Deneme sahnesindeki kalitenin bir bölümü model ve doku işinden geldi. Bu yol o sonuca yaklaşır, aynısını vermez. Fark gerekiyorsa B yolunu öner.

## 2. Sorular

Tur 0, Tur 1, Tur 3 ve Tur 6 `flow/giris.md` tablosuna göre sorulur. Sahnede kamera varsa önce "şu anki hali" karelerini göster. Sonra iki çağrı:

**Çağrı 1**

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Neler ayarlansın? | Kapsam | Hepsi (Önerilen) · Işık ve poz · Yüzey ayarları · Lambalar | Evet |
| Hangi ışıkta çalışalım? | Işık | Gündüz ve akşam (Önerilen) · Yalnızca gündüz · Yalnızca akşam · Sahnedeki gökyüzü kalsın, yalnızca poz ayarlansın | Hayır |
| Bitkilerin yeşili gerçek aralığa çekilsin mi? | Bitki rengi | Evet, yalnızca koyu kalanlar (Önerilen) · Hayır, dokunma | Hayır |
| Hangi kameralar kullanılsın? | Kamera | Sahnedeki kameralar (Önerilen) · Yeni kameralar öner · İkisi de | Hayır |

**Çağrı 2**

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Hangi render yolunu kullanalım? | Yol | Path Tracer (Önerilen) · Lumen · İkisini karşılaştır, sonra karar ver | Hayır |
| Ne kadar süremiz var? | Süre | Bugün · Birkaç gün · Sınır yok | Hayır |

- C de seçildiyse kamera, yol ve süre bir kez sorulur; derinlik sorulmaz, "Hızlı" sayılır.
- Gündüz ya da akşam seçildiyse güneş hesabı için konum ve kuzey gerekir. Projede Ultra Dynamic Sky yoksa indirme yapma: ya kullanıcı ekler ya da "Sahnedeki gökyüzü kalsın" ile sürülür.
- "Işık ve poz" seçilmediyse ışık sorusu sorulmaz, sahnedeki ışık kalır.

## 3. Sıra

1. **Koru.** Kaydedilmemiş değişikliği sor (`policies/sadakat.md`, "Mevcut sahne"), kontrol noktası al, seviyenin kopyasını aç. Bütün iş kopyada yürür; asıl seviyeye yazılmaz. Lambalar başka alt seviyedeyse onların da kopyası gerekir.
2. **Önce karesi.** Seçilen kameralardan sahnenin kendi ışığıyla.
3. **Işık.** `recipes/unreal-paketi.md`, "Işık durumu"; sonra yalnızca ışıkla bir kare. Neyin ışıktan, neyin malzemeden geldiği böyle ayrılır.
4. **Tara.** `python "<skill>/tools/unreal/tune_project.py" "<veri>/ayar/ayar.json" --tara`. Malzemeleri sınıflar, renklerini ölçer, `plan.md` yazar. Ayar dosyasının alanları betiğin başındadır; türevler `kit` klasörüne yazılır (varsayılan `/Game/UR_Kit`), müşteri başka yer istediyse orası verilir.
5. **Planı oku.** Yanlış ya da "emin değil" sınıfı ayar dosyasındaki `sinif` ile düzelt, dokunulmaması gerekeni `atla` listesine yaz, yeniden tara. Sınıf yanlışsa sonuç da yanlış olur; bu adım atlanmaz. Adım adım kipte plan kullanıcıya gösterilir.
6. **Uygula.** `--uygula`. Renkler yeniden ölçülür, ana renkten sapan kendiliğinden düzeltilir.
7. **Bak.** Deneme kareleri: önce, yalnızca ışık, ışık ve ayar yan yana (`tools/compare_sheet.py`). Akşam pencereleri düz beyazsa oda lambalarını kıs: `lamba_kati`, klasör klasör (`recipes/unreal-paketi.md`, "Işık durumu"). Kareyi ölç (`tools/measure_frame.py`), sonra gözle bak: plastikleşen yüzey, lekelenen duvar, neon yeşil. Fazla kaçan malzemeyi `ek` ile kıs, `--geri` ve `--tara` ile yeniden başla.
8. **Sor.** "İstediğiniz gerçeklik seviyesine ulaştı mı?" "Hayır" ise `policies/olcum-ve-onay.md`; sorun 1. bölümdeki listedeyse ayarla uğraşma, söyle ve B yolunu öner.
9. **Final ve teslim.** `flow/render-yolu.md` bölüm 5 ile 7.

"Emin değil" kalan malzemeye araç dokunmaz; sınıfı `sinif` ile verilmeyenler rapora yazılır.

## 4. Kapılar

7 ve 8 (yalnızca ayar), 10 (ince ayar), 13, 14, 15 yürür. 4 ve 6 `denetlendi`, ötekiler `atlandi` yazılır; not: "ayar yolu".

## Kayıt

Karta `yollar`, `derinlik: hizli`, `render_yolu`, `sure_siniri`. `<veri>/ayar/` içinde `ayar.json`, `plan.json`, `plan.md`, `sonuc.json`, `geri-alma.json` durur. `geri-alma.json` silinirse geri dönüş yalnızca kontrol noktasından yapılır.
