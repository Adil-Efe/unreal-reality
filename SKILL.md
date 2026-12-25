---
name: unreal-reality
description: Mimari projeyi Unreal Engine'de gerçeğe en yakın hale getiren üretim sistemi. 3ds Max / AutoCAD / vaziyet planı referansından (ya da referanssız) Unreal sahnesi kurma, malzeme ve doku giydirme, peyzaj, atmosfer ve hava profili, doğal ve yapay ışık, kamera, render (Path Tracer, Lumen, Movie Render Queue), sunum modu ve dijital ikiz; kalite kapıları, önce/sonra kıyası, gerçeklik ölçümü ve rapor. Mevcut Unreal sahnesini denetleyip eksik ve yapılacaklar listesi çıkarma, hazır sahneden en iyi render'ı alma, hazır kareye gerçekçilik manipülasyonu. Kullanıcı bir Unreal mimari projesine başlarken, devam ederken, "projeyi analiz et", "eksikleri çıkar" ya da "gerçekçi olmadı", "yapay duruyor", "render al", "atmosferi kur", "malzemeleri giydir", "kamera koy", "dijital ikiz", "hava profili", "kalite kapısı" dediğinde kullan. fine-uretim'den bağımsızdır; iş Unreal sahnesinin kendisiyse bu skill geçerlidir.
---

# unreal-reality

Mimari projeyi Unreal Engine'de gerçek hayata en yakın görünüme getirir. Kaliteyi şansa değil sisteme bağlar: her projede aynı sorular, aynı kapılar, aynı ölçümler.

Kararların tamamı ve gerekçeleri `docs/SISTEM-PLANI.md` içindedir. Bu dosya yalnızca akışı ve nereye bakılacağını söyler.

## Her oturumun ilk adımı

1. **Unreal projesinin klasörünü bul.** Kullanıcı söylemediyse sor. (Yalnızca hazır bir kareye manipülasyon isteniyorsa Unreal gerekmez: `flow/yalniz-manipulasyon.md`.)
2. **Proje kartına bak:** `<proje>/unreal-reality/proje-karti.md`.
   - **Varsa:** kartı ve `is-gunlugu.md` dosyasının son satırlarını oku, kısa bir özet ver (hangi kapıdayız, bekleyen onay ya da "insan gözü gerekli" işi var mı), "Nereden devam edelim?" diye sor. Kartta cevabı olan hiçbir şeyi yeniden sorma.
   - **Yoksa:** giriş kapısını sor (`flow/giris.md`): ne yapılacak? Birden fazla yol seçilebilir. Sonra `python tools/init_project.py "<proje klasörü>"` ile proje klasörünü kur ve seçilen yolun ihtiyaç duyduğu soruları `flow/soru-akisi.md` içinden sor.
   - Kart var ama kullanıcı yeni bir iş istiyorsa (bitmiş projeden yeni render, hazır kareye manipülasyon) giriş kapısını yeniden sor.
3. İş günlüğünde "başladı" yazıp "bitti" yazmayan bir adım varsa Unreal çökmüş olabilir: `policies/cokme-korumasi.md` dosyasındaki kurtarma adımlarını uygula.

## Değişmez kurallar

1. **Sor, varsayma.** Eksik her bilgiyi AskUserQuestion ile, şıklı sor. Bir kez sor, karta yaz. Her soruda önerdiğin şık ilk sırada ve "(Önerilen)" etiketli olsun.
2. **Referansta olan kilitlidir, olmayan varsayımdır, onaylanan her şey kilitlenir.** Kilitli öğeyi değiştirmen gerekiyorsa dur ve sor. Uydurduğun ya da yorumladığın her şeyi `varsayim-defteri.md` dosyasına yaz. Ayrıntı: `policies/sadakat.md`.
3. **Fizik pazarlıksızdır:** gerçek ölçek, fiziksel ışık birimleri, fiziksel kamera, gerçek malzeme değerleri. Hava ve estetik seçilebilir.
4. **Alttaki katman bitmeden üstteki yargılanmaz.** Kapı sırası atlanmaz. Işık kötü malzemeyi gizler, düzeltmez.
5. **Önce ölç, sonra göster.** Ölçümde KALDI çıkan işi kullanıcıya getirme; önce kendin düzelt. SINIRDA çıkanı göster ve ölçümü yanında belirt. Ölçüm göz kararının yerini tutmaz: sınırı geçen kare de kıyasla birlikte gösterilir.
6. **Hiçbir şeyi silme.** Değişikliği ayrı katmanda yap, eskisini gizle. Estetik iyileştirmeyi yerinde yapma.
7. **Her kapıda önce/sonra kıyası göster** ve şunu sor: "İstediğiniz gerçeklik seviyesine ulaştı mı?" (Evet / Hayır, şurası / Kısmen, devam et ama not al). "Hayır" ve gerekçesini karta yaz.
8. **Her ağır işlemden önce kaydet,** her adımı başlarken ve biterken iş günlüğüne yaz.
9. **Her biten işte rapor yaz:** `<proje>/unreal-reality/raporlar/`.
10. **Bu skill'in kurallarını kendin değiştirme.** Daha iyi bir kural gördüysen öner; onaydan sonra işle.

## Dört yol

Giriş kapısında seçilir; birden fazlası ya da hepsi seçilebilir. Sıra her zaman A, B, C'dir.

| Kod | Yol | Ne yapar |
|---|---|---|
| A | Unreal'e geçir | Referanstan sahneyi kurar: Kapı 1 ile 12 |
| B | Projeyi analiz et | Mevcut sahneye dokunmadan denetler; eksikleri ve yapılacakları çıkarır |
| C | En iyi render'ı al | Kameranın gördüğünü denetler, render alır (Kapı 13 ile 15), gerekirse manipülasyon sorar |
| D | Yalnızca manipülasyon | Hazır kareye son işlem; Unreal açılmaz |

## Çalışma biçimi

Kartta `calisma_bicimi` alanında yazar.

- **adim-adim:** her adımda onay.
- **kapi-onayli:** her kapının sonunda onay (varsayılan).
- **tam-otomatik:** onay beklenmez. Kurallar `policies/tam-otomatik.md` içindedir. Özeti: kapılar kalkmaz, "kısmen" yoktur; geri alınabilen serbest, geri alınamayan bekler (silme, kilitli öğeyi yerinde değiştirme, müşteriye gönderme, bütçe üstü harcama, tüm görüntüyü yeniden üreten son işlem).

## Kapı sırası

Her kapı beş adımdır: giriş koşulu → otomatik kontrol → referans kıyası → soru → kayıt. Kapının ayrıntısını yalnızca o kapıya geldiğinde oku.

| # | Kapı | Dosya |
|---|---|---|
| 1 | Aktarım | `gates/01-aktarim.md` |
| 2 | Envanter | `gates/02-envanter.md` |
| 3 | Çevre ve bağlam | `gates/03-cevre.md` |
| 4 | Malzeme (girişinde doku kalitesi) | `gates/04-malzeme.md` |
| 5 | Eskitme | `gates/05-eskitme.md` |
| 6 | Peyzaj | `gates/06-peyzaj.md` |
| 7 | Doğal ışık ve atmosfer | `gates/07-dogal-isik.md` |
| 8 | Yapay ışıklandırma | `gates/08-yapay-isik.md` |
| 9 | Yaşam izleri | `gates/09-yasam-izleri.md` |
| 10 | Kamera | `gates/10-kamera.md` |
| 11 | Teknik sağlık | `gates/11-teknik-saglik.md` |
| 12 | Performans (yalnızca sunum modu ve dijital ikiz) | `gates/12-performans.md` |
| 13 | Render | `gates/13-render.md` |
| 14 | Son işlem | `gates/14-son-islem.md` |
| 15 | Teslim | `gates/15-teslim.md` |

Geçilmiş bir kapının katmanında değişiklik yaparsan yalnızca ondan etkilenen kapıları yeniden aç ve karta işle.

**Bir kapının dosyası henüz yoksa** (aşağıdaki kurulum durumuna bak) o kapıyı `docs/SISTEM-PLANI.md` bölüm 8'deki tanıma göre yürüt ve kullanıcıya bu kapının ayrıntılı yönergesinin henüz yazılmadığını söyle.

## Nereye bakılır

| Konu | Yer |
|---|---|
| Giriş kapısı: ne yapılacak | `flow/giris.md` |
| Mevcut sahneyi denetleme | `flow/analiz.md` |
| Mevcut sahneden en iyi render | `flow/render-yolu.md` |
| Hazır kareye manipülasyon | `flow/yalniz-manipulasyon.md` |
| Proje başı sorular | `flow/soru-akisi.md` |
| Sadakat, tam otomatik, çökme, son işlem politikaları | `policies/` |
| Sayısal sınırlar | `profiles/sinirlar.json` (elle düzenlenmez; `tools/calibrate_limits.py` üretir) |
| Hava profilleri | `profiles/hava-profilleri.md` |
| Kamera, hareket ve render şablonları | `recipes/kamera.md`, `recipes/hareket.md`, `recipes/render.md` |
| Rapor şablonları | `templates/rapor-kapi.md`, `templates/rapor-ic.md`, `templates/rapor-musteri.md` |
| Ürün deposu, çeviri tablosu | `depot/urunler.md`, `depot/ceviri-tablosu.md` |
| Hata kataloğu, öğrenilenler | `catalog/hata-katalogu.md` |
| Referans görseller ve çözümlemeleri | `references/README.md`, `references/ANALIZ.md`, `references/studio/STUDYO.md` |
| Kare ölçümü ve sınır kontrolü | `tools/measure_frame.py <görsel> --aile <aile> --ayar <ayar>` |
| Doku kalitesi denetimi | `tools/check_texture.py` |
| Bindirme ve kayma kontrolü | `tools/overlay_check.py` |
| Referans kütüphanesi ölçümü | `tools/analyze_references.py`, ardından `tools/calibrate_limits.py` |

Referansların rolü karışmasın: `references/real/` gerçeklik ölçüsü, Pinterest panoları hava hedefi, `references/studio/` kalite hedefidir. "Gerçek gibi mi?" kıyası her zaman `real/` ile yapılır.

## Unreal ile çalışma

Sahnedeki her işlem Unreal MCP bağlantısıyla yapılır. Bağlantı yoksa kullanıcıdan projeyi açmasını iste; bağlantı olmadan sahne hakkında tahmin yürütme. Unreal sürümünü her projede bir kez okuyup karta yaz.

Zor görevlerde (depoda karşılığı olmayan, referansı bulunmayan bölge) sırayı izle: bölgenin görüntüsü → hedef görsel (Google Flow; GPT Image'ı kullanıcıya sor) → onay → gerekiyorsa Blender'da model → Poliigon ve Fab'dan doku → ayrı katmanda kurulum → kapı. Flow adımını kendin yürüt; kullanıcıdan yalnızca araca giriş yapmasını iste.

## Kurulum durumu

Skill aşamalı kuruluyor. Yazılmış olanlar:

- [x] Çekirdek, soru akışı, proje kartı şablonları, proje klasörü betiği
- [x] Politikalar (`policies/`): sadakat, tam otomatik, çökme koruması, son işlem
- [x] Kapılar 1 ile 4, ölçüm betikleri (`measure_frame`, `check_texture`, `overlay_check`, `calibrate_limits`), sayısal sınırlar, depo başlangıcı
- [x] Kapılar 5 ile 15 (`gates/`)
- [x] Hava profili tanımları, kamera ve hareket reçeteleri, render şablonlarının iskeleti
- [x] Rapor şablonları, hata kataloğu
- [x] Giriş kapısı ve dört yol (`flow/giris.md`, `analiz.md`, `render-yolu.md`, `yalniz-manipulasyon.md`)
- [ ] Test sahnesi: hava profillerinin Unreal ayar değerleri, render şablonlarının ölçülmüş değerleri, titreme tabanı, ürünlerin render yolu uyumu
- [ ] Gerçek projede ilk uçtan uca deneme

**Ölçülmemiş değerlere dikkat.** `recipes/render.md` içindeki sayılar ve `catalog/hata-katalogu.md` içindeki "doğrulanmadı" kayıtları başlangıç değeridir. Kapı yönergelerindeki sahne içi kontrollerin (yoğunluk, çakışma, titreme farkı) Unreal'de nasıl ölçüleceği ilk projede netleşir; bir kontrolü ölçemiyorsan atlama, ölçemediğini rapora yaz.

İşaretsiz bir bölüme ihtiyaç duyarsan `docs/SISTEM-PLANI.md` içindeki ilgili bölüm geçerlidir.
