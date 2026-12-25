# B yolu: projeyi analiz et

Mevcut bir Unreal sahnesini **hiçbir şeyi değiştirmeden** denetler; eksikleri ve yapılacakları çıkarır. On beş kapının yalnızca kontrol kısmı çalışır.

## Değişmez kural

Denetim sırasında sahnede hiçbir şey değişmez, taşınmaz, silinmez, kaydedilmez. Tek istisna: kare almak için geçici kamera ve muayene ışığı gerekirse bunlar ayrı bir geçici seviyede ya da `UR_Denetim` katmanında kurulur ve denetim bitince kaldırılır. Sahnenin açılıştaki hali ile denetim sonundaki hali aynıdır.

Başlamadan önce bir kontrol noktası al (`policies/cokme-korumasi.md`): `KN-00-denetim-oncesi-<tarih>`.

## 1. Oku

Sahneden okunabilen her şeyi karta yaz (`sahneden-okundu` notuyla); bunları kullanıcıya sorma.

- Unreal sürümü, render yolu ayarları, proje ayarları (Lumen, Nanite, ışın izleme).
- Seviye yapısı, katmanlar, nesne sayısı.
- Malzeme, doku ve model listesi (Kapı 2'deki tarama).
- Işıklar: güneş yönü ve şiddeti, gökyüzü sistemi, yapay ışıkların birimi ve renk sıcaklığı.
- Kameralar: sayı, odak, yükseklik, eğim.
- Bitkiler: tür, sayı, katman.
- Kullanılan ürünler; depodakilerle eşleşenler.

## 2. Kare al

- **Mevcut kameralardan,** sahnenin kendi ışığıyla: "şu anki hali".
- **Aynı kameralardan nötr muayene ışığında:** malzeme ve eskitme böyle yargılanır.
- Kamera yoksa: göz hizasından dört yön ve bir kuşbakışı.
- Hareketli çıktı hedefleniyorsa bir kameradan titreme testi (8 kare).

Kareler `<proje>/unreal-reality/kiyas/denetim/` altına.

## 3. Kapı kapı not ver

Her kapının "Otomatik kontrol" tablosunu çalıştır. Her kontrol üç sonuçtan birini alır:

| Sonuç | Anlamı |
|---|---|
| Geçer | Kontrol sağlanıyor |
| Eksik | Sağlanmıyor; bulgu olarak yazılır |
| Ölçülemedi | Kontrol için gereken bilgi yok (örneğin referans dosyası olmadan sayım). Tahmin edilmez; neden ölçülemediği yazılır |

Araçlar: dokular `tools/check_texture.py`, kareler `tools/measure_frame.py`, vaziyet planı varsa `tools/overlay_check.py`.

**Referans dosyası yoksa** (Max, çizim, plan): Kapı 1'deki sadakat kontrolleri "ölçülemedi" olur. Yerine iç tutarlılık denetlenir: insan ölçeği (kapı, kat, korkuluk yükseklikleri), birim, zemine oturma, çakışma.

## 4. Bulguları sırala

Her bulgu bir satırdır:

| Alan | Değerler |
|---|---|
| Kapı | 1 ile 15 |
| Bulgu | Ne eksik; nerede (nesne, malzeme ya da kamera adıyla) |
| Kanıt | Kare, ölçüm değeri ya da sayım |
| Önem | Kritik: teslim karesinde görünür ve gerçekliği bozar · Orta: görünür ama bozmaz, ya da yalnızca gezinirken görünür · Düşük: görünmez ya da zevk meselesi |
| Emek | Hızlı: bir oturumda, birkaç ayar · Orta: bir kapının bir bölümü · Büyük: kapının tamamı ya da yeniden kurulum |
| Sınıf | Düzeltme kilitli öğeye dokunuyor mu? (`policies/sadakat.md`) |

Sıralama: önce **kritik ve hızlı** olanlar (az emekle en çok kazanç), sonra kritik ve orta, kritik ve büyük, sonra orta önemdekiler. Düşük önemliler ayrı listede.

Kapı sırası kuralı burada da geçerli: alttaki katmandaki bir eksik (örneğin ölçek hatası ya da eşik altı doku) üsttekilerin (ışık, kamera) yargısını geçersiz kılar. Böyle bir bulgu varsa üst kapıların notunun yanına "alt katman düzelince yeniden bakılmalı" yaz.

## 5. Raporu sun

`<proje>/unreal-reality/raporlar/denetim-<tarih>.md` (şablon: `templates/rapor-denetim.md`).

Kullanıcıya özet:

1. **Genel durum:** on beş kapının tablosu (geçer, eksik sayısı, ölçülemedi sayısı).
2. **En önemli beş bulgu,** kanıt kareleriyle.
3. **Yapılacaklar listesi,** sıralı; her satırda önem ve emek.
4. **Gerçeklik kıyası:** mevcut kare, yanında `references/real/` ve `references/studio/` içindeki en yakın örnek.

## 6. Sor

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Bulgularla ne yapalım? | Uygulama | Kritik olanları uygula (Önerilen) · Hepsini uygula · Listeden seçeceğim · Yalnızca rapor kalsın | Hayır |

- **Listeden seçeceğim:** yapılacaklar listesini numaralı göster; kullanıcı numaraları yazar.
- **Yalnızca rapor:** iş burada biter.
- C yolu da seçildiyse soruya şu şık eklenir, "Hepsini uygula" yerine: **Render'ı etkileyenleri uygula** (seçilen kameralardan görünen bulgular).

Tam otomatikte sorulmaz: kritik olanlar uygulanır, kilitli öğeye dokunanlar bekletilir.

## 7. Uygula

Seçilen her iş, ait olduğu kapının yönergesiyle yapılır (`gates/NN-ad.md`): o kapının kuralları, kıyası ve sorusu aynen geçerlidir. İşler **kapı sırasına göre** yürür, listedeki sıraya göre değil.

Bir kapının işleri bitince o kapının otomatik kontrolleri yeniden çalışır ve kart güncellenir. Üst kapıların "yeniden bakılmalı" notları o zaman tartılır.

## Mevcut sahnede sadakat

Referans dosyası yoksa sahnenin denetim öncesi hali referans olur; ayrıntı `policies/sadakat.md`, "Mevcut sahne" bölümünde.

## Kayıt

Kartta her kapının yanına denetim notu ve tarih; yapılacaklar listesi `<proje>/unreal-reality/yapilacaklar.md` olarak, her satırın durumu (bekliyor, yapıldı, vazgeçildi) ile. İş günlüğüne "denetim bitti: <kritik sayısı> kritik, <orta> orta, <düşük> düşük".
