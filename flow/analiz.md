# B yolu: projeyi analiz et

Mevcut bir Unreal sahnesini **hiçbir şeyi değiştirmeden** denetler; eksikleri ve yapılacakları çıkarır. On üç kapının (1 ile 13) yalnızca kontrol kısmı çalışır.

## Denetimden önce sor

Eksik listesi yalnızca bugünkü hale göre değil, hedefe göre çıkar. Tek ekranda sor:

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Sahne hangi ışıkta kullanılacak? | Işık | Sahnenin bugünkü ışığı (Önerilen) · Gündüz ya da kapalı hava · Altın saat · Blue hour ya da gece | Evet |
| Yapı ne kadar yaşanmış görünsün? | Eskitme | Sahnenin bugünkü hali (Önerilen) · Hafif yaşanmış · Yeni teslim · Yaşanmış | Hayır |

- C de seçildiyse ışık sorulmaz, render sorularından okunur. A da seçildiyse ikisi de sorulmaz; hedef karttadır.
- Cevapları karta yaz: eskitme `eskitme` alanına; planlanan başka ışık, o ailenin önerilen profiliyle (`flow/soru-akisi.md` Tur 4), hava profilleri tablosuna `bekliyor` durumunda ayrı satır olarak.
- Hedefte olup sahnede olmayan şey "eksik" yazılır (örneğin gece planlanıyor, armatür yok).

## Değişmez kural

Denetim sırasında özgün seviyede hiçbir şey değişmez, taşınmaz, silinmez, kaydedilmez. Sahnenin açılıştaki hali ile denetim sonundaki hali aynıdır. Sırayla:

1. Kaydedilmemiş değişiklik varsa sor, sonra `KN-00-denetim-oncesi-<tarih>-<saat>` kontrol noktasını al ve yapının ilk halini kaydet (`policies/sadakat.md`, "Mevcut sahne").
2. Seviyenin `UR_Denetim_<tarih>` adlı geçici kopyasını aç (kopyalama yolu denenmedi). Geçici kamera, muayene ışığı, durdurma ve titreme testi yalnızca orada yapılır; "ağır işlemden önce kaydet" kuralı da yalnızca kopya için geçerlidir.
3. Denetim bitince özgün seviyeyi yeniden aç, kopyayı kaldır, projede kalan dosyaları kullanıcıya söyle.

## 1. Oku

Sahneden okunabilen her şeyi karta yaz (`sahneden-okundu` notuyla); bunları kullanıcıya sorma.

- Unreal sürümü, render yolu ayarları, proje ayarları (Lumen, Nanite, ışın izleme).
- Seviye yapısı, katmanlar, nesne sayısı.
- Malzeme, doku ve model listesi (Kapı 2'deki tarama); `<veri>/envanter.md` olarak kaydet.
- Işıklar: güneş yönü ve şiddeti, gökyüzü sistemi, yapay ışıkların birimi ve renk sıcaklığı.
- Kameralar: sayı, odak, yükseklik, eğim; karta `K` koduyla (`recipes/render.md`, "Çıktı kuralları").
- Bitkiler: tür, sayı, katman.
- Kullanılan ürünler; depodakilerle eşleşenler.

İki okumayı kullanıcıya birer cümleyle teyit ettir:

- **Işık:** güneşin yüksekliğini ve gökyüzünü `profiles/hava-profilleri.md` tablosundaki en yakın profile bağla: "Sahne akşam golden hour görünüyor, öyle ölçüyorum." Karta profil satırı olarak yaz; kareler o profilin ailesiyle ölçülür.
- **Mimari nesneler:** yapı gövdesi, cephe, doğrama ve korkuluk listesi. Manipülasyonda korunacak bina maskesi bu listeden çıkar.

## 2. Kare al

Hepsi geçici kopyada, deneme karesi olarak alınır (`recipes/render.md`, "Kare alma") ve `<veri>/kiyas/denetim/` altına yazılır.

- **Mevcut kameralardan,** sahnenin kendi ışığıyla: "şu anki hali".
- **Aynı kameralardan nötr muayene ışığında** (`gates/04-malzeme.md`, "Muayene ışığı"): malzeme ve eskitme böyle yargılanır. Sahnenin kendi ışığı, sisi ve renk düzeltmesi önce kapatılır.
- **Kıyas kameralarından** (`KK1` ile `KK5`: göz hizasından dört yön ve bir kuşbakışı). Yerlerini karta yaz; düzeltmeye geçilirse özgün seviyede aynı yerlere, `UR_Kamera` katmanına kurulur. Sahnede kamera yoksa yalnızca bunlar kullanılır.
- Film, sunum modu ya da dijital ikiz hedefleniyorsa bir kameradan titreme testi (8 kare).

## 3. Kapı kapı not ver

Her kapının "Otomatik kontrol" tablosunu çalıştır. Dört istisna var:

- **Kapı 2:** yalnızca tarama ve doku denetimi.
- **Kapı 11:** "Durağan tarama" ve "Geçme koşulu".
- **Kapı 12:** yalnızca sunum modu ya da dijital ikiz hedefleniyorsa.
- **Kapı 13:** yalnızca render ayarları ve varsa eldeki kareler.

Her kontrol üç sonuçtan birini alır:

| Sonuç | Anlamı |
|---|---|
| Geçer | Kontrol sağlanıyor |
| Eksik | Sağlanmıyor; bulgu olarak yazılır. Kapı metni "bilgi olarak yazılır" diyorsa eksik sayılmaz, rapora not olur |
| Ölçülemedi | Kontrol için gereken bilgi yok (örneğin referans dosyası olmadan sayım). Tahmin edilmez; neden ölçülemediği yazılır |

Araçlar: dokular `tools/check_texture.py`, kareler `tools/measure_frame.py`, vaziyet planı varsa köşe ölçümü `tools/overlay_check.py` (Kapı 1). Betiğin GEÇTİ ve SINIRDA sonucu "geçer", KALDI "eksik" yazılır; YARGILANMADI kare gözle kıyaslanır (`policies/olcum-ve-onay.md` bölüm 6).

**Sahnedeki dokular:** çözünürlük, sıkıştırma ve döşeme ölçeği Unreal'den okunur (`gates/04-malzeme.md`, "Mevcut sahnedeki doku"). Okunamayan bilgi "ölçülemedi" yazılır, eksik sayılmaz.

**Referans dosyası yoksa** (Max, çizim, plan): Kapı 1'deki sadakat kontrolleri "ölçülemedi" olur. Yerine iç tutarlılık denetlenir: insan ölçeği (kapı, kat, korkuluk yükseklikleri), birim, zemine oturma, çakışma.

## 4. Bulguları sırala

Her bulgu bir satırdır:

| Alan | Değerler |
|---|---|
| Kapı | 1 ile 13 |
| Bulgu | Ne eksik; nerede (nesne, malzeme ya da kamera adıyla) |
| Kanıt | Kare, ölçüm değeri ya da sayım |
| Önem | Kritik: teslim karesinde görünür ve gerçekliği bozar · Orta: görünür ama bozmaz, ya da yalnızca gezinirken görünür · Düşük: görünmez ya da zevk meselesi |
| Emek | Hızlı: bir oturumda, birkaç ayar · Orta: bir kapının bir bölümü · Büyük: kapının tamamı ya da yeniden kurulum |
| Sınıf | Düzeltme kilitli öğeye dokunuyor mu? (`policies/sadakat.md`) |

Sıralama: önce **kritik ve hızlı** olanlar (az emekle en çok kazanç), sonra kritik ve orta, kritik ve büyük, sonra orta önemdekiler. Düşük önemliler ayrı listede.

Kapı sırası kuralı burada da geçerli: alttaki katmandaki bir eksik (örneğin ölçek hatası ya da eşik altı doku) üsttekilerin (ışık, kamera) yargısını geçersiz kılar. Böyle bir bulgu varsa üst kapıların notunun yanına "alt katman düzelince yeniden bakılmalı" yaz.

## 5. Raporu sun

`<veri>/raporlar/denetim-<tarih>.md` (şablon: `templates/rapor-denetim.md`).

Kullanıcıya özet:

1. **Genel durum:** on üç kapının tablosu (geçer, eksik sayısı, ölçülemedi sayısı) ve tek cümle: kaç kontrol ölçülemedi, neden.
2. **En önemli beş bulgu,** kanıt kareleriyle.
3. **Yapılacaklar listesi,** sıralı; her satırda önem ve emek.
4. **Gerçeklik kıyası:** mevcut kare, yanında `references/real/` içindeki en yakın örnek; `references/studio/` örneği ayrıca gösterilir.

## 6. Sor

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Bulgularla ne yapalım? | Uygulama | Kritik olanları uygula (Önerilen) · Hepsini uygula · Listeden seçeceğim · Yalnızca rapor kalsın | Hayır |

- **Listeden seçeceğim:** yapılacaklar listesini numaralı göster; kullanıcı numaraları yazar.
- **Yalnızca rapor:** düzeltme yapılmaz, doğrudan bölüm 8'e geçilir.
- C yolu da seçildiyse iki şık değişir: "Hepsini uygula" yerine **Render'ı etkileyenleri uygula** (seçilen kameralardan görünen bulgular), "Yalnızca rapor kalsın" yerine **Düzeltme yapma, render'a geç.** Render sorularında "Sahnedeki ışığı koru" dendiyse ışık bulguları yalnızca raporlanır. "Sahnedekini iyileştir" ya da "Yeni profil seç" dendiyse o ışık onaylı iştir: bu soruya verilen cevap ne olursa olsun Kapı 7 (güneş ufkun altındaysa Kapı 8 de) yürür.
- Düzeltme seçilince, kartta yoksa dış servis izni ve rapor biçimi sorulur (`flow/soru-akisi.md`, "Tur 6").

Tam otomatikte sorulmaz: kritik olanlar uygulanır, kilitli öğeye dokunanlar bekletilir.

## 7. Uygula

Düzeltme özgün seviyede yapılır. Seçilen her iş, ait olduğu kapının yönergesiyle yapılır (`gates/<no>-<ad>.md`): o kapının kuralları, kıyası ve sorusu aynen geçerlidir. İşler **kapı sırasına göre** yürür, listedeki sıraya göre değil.

Bir kapının işleri bitince o kapının otomatik kontrolleri yeniden çalışır ve kart güncellenir. Üst kapıların "yeniden bakılmalı" notları o zaman tartılır.

Onaylanan yapılacaklar satırı envanter onayı yerine de geçer. Doku değişecekse önce `gates/02-envanter.md` içindeki aday gösterme adımı yalnızca o malzemeler için yürür: kadrajda en çok yer kaplayan en çok dördünde üç aday gösterilir. Seçilmeyen bulgu yüzünden kalan kontrol kapıyı kilitlemez; yanına "kullanıcı kararıyla açık" yazılır.

## 8. Kapat

1. Düzeltme yapıldıysa denetim raporunun sonundaki "Kapananlar ve kalanlar" bölümünü doldur.
2. C seçilmediyse işi kısa iç raporla kapat (`gates/15-teslim.md`, "İşin kapanışı"); A da seçildiyse ve gezilebilir çıktı isteniyorsa Kapı 15'e geç.
3. Skill klasöründe kaydedilmemiş değişiklik varsa listele, onayla kaydet ve gönder (`SKILL.md`, "Skill'in bakımı").

## Sahneyi az önce biz kurduysak

A ile birlikte seçildiyse denetimi sahneyi kuran değil, kurulum notlarını görmeyen ayrı bir Claude (alt ajan) yapar. Ona ne verileceği, ne söylenmeyeceği ve alt ajan açılamazsa ne yapılacağı `gates/11-teknik-saglik.md`, "Bağımsız göz" bölümündedir. Yukarıdaki bölümlerden farkı:

- Bölüm 1 atlanır; ışık ve kameralar karttadır.
- Kapsam dardır: kapıların kontrol tabloları yalnızca oradaki listeye ve üç yeni açıya uygulanır.
- Aynı gün geçilmiş sahne verisi kontrolleri yinelenmez.

## Mevcut sahnede sadakat

Referans dosyası yoksa sahnenin denetim öncesi hali referans olur; ayrıntı `policies/sadakat.md`, "Mevcut sahne" bölümünde.

## Kayıt

Kartta her kapının durumu (`denetlendi` ya da nedeniyle `atlandi`; işi yapılıp onaylanan ve önceden geçilmiş kapı `gecti`), denetim notu ve tarih; yapılacaklar listesi `<veri>/yapilacaklar.md` olarak, her satırın durumu (`bekliyor`, `onaylandi`, `yapildi`, `vazgecildi`) ile. İş günlüğüne "denetim bitti: <kritik sayısı> kritik, <orta> orta, <düşük> düşük".
