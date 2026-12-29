---
name: unreal-reality
description: Unreal Engine'de mimari sahneyi kurma, denetleme ve Unreal'den kare ya da film alma işinde önce bu skill; proje adı ya da K01 geçse de fine-uretim değil. Dış mekânı gerçeğe en yakın hale getirir. 3ds Max, AutoCAD, vaziyet planı ya da yalnızca tariften sahne; malzeme ve doku, eskitme, peyzaj, atmosfer ve hava profili, doğal ve yapay ışık, kamera, render (Path Tracer, Lumen, Movie Render Queue), film, sunum modu, dijital ikiz; kalite kapıları, önce/sonra kıyası, gerçeklik ölçümü, rapor. Mevcut Unreal sahnesinin eksiklerini ve yapılacaklarını çıkarır; Unreal'den çıkmış hazır kareye gerçekçilik manipülasyonu yapar. Kullanıcı "Unreal'e aktar", "Unreal'e geçtik", "Unreal'de devam", "Unreal'den render al", "projeyi analiz et", "eksikleri çıkar", "gerçekçi olmadı", "yapay duruyor", "atmosferi kur", "malzemeleri giydir", "kamera koy", "dijital ikiz", "hava profili" ya da "kalite kapısı" dediğinde kullan.
---

# unreal-reality

Mimari projeyi Unreal Engine'de gerçek hayata en yakın görünüme getirir. Kaliteyi şansa değil sisteme bağlar: her projede aynı sorular, aynı kapılar, aynı ölçümler.

**Şimdilik yalnızca dış mekân.** İç mekân istenirse kapsam dışı olduğunu söyle ve dur; bu skill'in soruları ve sayısal sınırları iç mekâna uygulanmaz.

Bu dosya akışı ve nereye bakılacağını söyler. Kararların gerekçesi `docs/SISTEM-PLANI.md` içindedir; plan ile kapı, akış ya da politika dosyası çelişirse uygulama dosyası geçerlidir, farkı kullanıcıya söyle. Bu skill'in sayıları (örneğin gece yanan pencere oranı) Unreal işinde öteki skill'lerin sayılarından önce gelir.

## Yollar

- `<skill>`: bu dosyanın bulunduğu klasör, `${CLAUDE_SKILL_DIR}`.
- `<proje>`: Unreal proje klasörü (`.uproject` dosyasının yanı).
- `<veri>`: `<proje>/unreal-reality`.

`kiyas/`, `raporlar/`, `referanslar/`, `dokular/`, `render/`, `teslim/`, `son-islem/` ve kart dosyaları `<veri>` altındadır; `tools/`, `references/`, `gates/`, `flow/`, `policies/`, `depot/`, `catalog/`, `profiles/`, `recipes/`, `templates/` ve `docs/` `<skill>` altındadır. Komutlarda yollar tam yazılır: çift tırnak içinde, düz bölüyle, sonunda bölü olmadan.

```
python "<skill>/tools/measure_frame.py" "<veri>/render/2026-12-26-1/K01_P01_ana.png" --aile gunduz
```

## Her oturumun ilk adımı

Kullanıcı deneme sahnesi ya da kalibrasyon istiyorsa proje soruları sorulmaz: `docs/SISTEM-PLANI.md` bölüm 17 izlenir. Değilse sırayla:

Kartta `calisma_bicimi: tam-otomatik` varsa, iş yarımsa ve oturumu kullanıcının yeni bir mesajı açmadıysa (kesinti, özetleme, kendiliğinden devam) 3. ve 4. adım atlanır: soru sorma, yarım adımı kurtar, kaldığın yerden sür.

1. **Klasörü ve kartı bul.** Önce niyeti anla; Unreal projesinin yerini kullanıcı söylemediyse sor. Kart: `<veri>/proje-karti.md`. (Hazır kare işinde Unreal gerekmez, kart proje adıyla aranır: `flow/yalniz-manipulasyon.md`.)
   - **Kart yoksa:** giriş kapısını sor (`flow/giris.md`), `python "<skill>/tools/init_project.py" "<proje>"` ile veri klasörünü kur, seçilen yolun sorularını `flow/soru-akisi.md` içinden sor.
   - **Kart varsa:** kartı ve `is-gunlugu.md` dosyasının son satırlarını oku. Cevabı olan hiçbir şeyi yeniden sorma.
   - **Yeni iş isteniyorsa** (bitmiş projeden yeni kare gibi) kartın eski halini sakla ve giriş kapısını yeniden sor (`flow/giris.md`, "Aynı projede yeni iş").
2. **Yarım adım var mı?** Günlükte karşılığı olmayan bir `basladi` varsa oturum mu kesildi, Unreal mi çöktü, önce onu ayırt et (`policies/cokme-korumasi.md`, "Kurtarma").
3. **İş tam otomatikse** ya da günlükte "dönüş özeti gösterilmedi" yazıyorsa önce dönüş özetini göster.
4. **Kısa özet ver** (hangi kapıdayız, bekleyen onay ya da `insan-gozu-gerekli` iş var mı) ve "Nereden devam edelim?" diye sor.
5. **Sahneye dokunmadan önce** doğru projeye bağlı olduğunu ve karttaki `calisma_seviyesi` alanında yazan seviyenin açık olduğunu doğrula ("Unreal ile çalışma").

Kart eski bir skill sürümüyle açıldıysa (`skill_surumu` farklıysa) kartta olmayan alanları şablondan `bekliyor` olarak ekle, dolu alana dokunma, sürümü güncelle. `git diff <eski sürüm> -- profiles/sinirlar.json` boş değilse bunu bir kez söyle: onaylanmış kareler yeniden yargılanmaz, yeni sınır yalnızca yeni ölçümlere uygulanır.

Konuşma özetlendiyse kartı, günlüğün son satırlarını ve üzerinde çalışılan kapı dosyasını yeniden oku.

## Değişmez kurallar

1. **Sor, varsayma.** Eksik her bilgiyi AskUserQuestion ile, şıklı sor. Bir kez sor, karta yaz; kapının istediği kart alanı boş ya da `bekliyor` ise o anda sor. Bir önerin varsa ilk sıraya koy ve "(Önerilen)" etiketini ekle; kapı onayında "Evet" şıkkı etiket almaz.
2. **Referansta olan kilitlidir, olmayan varsayımdır, onaylanan her şey kilitlenir.** Kilitli öğeyi değiştirmen gerekiyorsa dur ve sor. Uydurduğun ya da yorumladığın her şeyi `varsayim-defteri.md` dosyasına yaz. Ayrıntı: `policies/sadakat.md`.
3. **Fizik pazarlıksızdır:** gerçek ölçek, fiziksel ışık birimleri, fiziksel kamera, gerçek malzeme değerleri. Hava ve estetik seçilebilir.
4. **Alttaki katman bitmeden üstteki yargılanmaz.** Kapı sırası atlanmaz. Işık kötü malzemeyi gizler, düzeltmez.
5. **Önce ölç, sonra göster.** Ölçümde KALDI çıkan işi önce kendin düzelt; kaç kez deneneceği, ne zaman sorulacağı ve "hayır" cevabının yolu `policies/olcum-ve-onay.md` içindedir. Çıkış kodu 2 ölçüm sonucu değildir ve deneme sayılmaz: sahneyi değil dosyayı, komutu ya da kurulumu düzelt.
6. **Hiçbir şeyi silme.** Değişikliği ayrı katmanda yap, eskisini gizle. Var olan malzeme ve doku varlığı düzenlenmez, türevi oluşturulup atanır. Skill'in kendi kurduğu geçici denetim kopyasını kaldırması silme sayılmaz. Estetik iyileştirmeyi yerinde yapma.
7. **Her kapıda önce/sonra kıyası göster.** Kamera başına tek görsel: önce, sonra, gerçek fotoğraf. Görsel sohbete gider, soru ondan sonra sorulur: "İstediğiniz gerçeklik seviyesine ulaştı mı?" (Evet · Hayır, şurası · Kısmen, devam et ama not al). Kapı dosyası kendi sorusunu veriyorsa o geçerlidir.
8. **Her ağır işlemden önce kaydet,** her adımı başlarken ve biterken iş günlüğüne yaz.
9. **Her biten işte rapor yaz:** `<veri>/raporlar/`. Var olan raporun, karenin ya da kıyasın üzerine yazılmaz; yenisi `-2`, `-3` ekini alır.
10. **Bu skill'in kurallarını kendin değiştirme.** Veri satırı (hata kaydı, onaylı malzeme eşleşmesi, ölçülmüş değer, kullanıldı notu) eklemek serbesttir ve özetlenir; kapı, politika ve akış metni, sayısal sınırlar, reçete ve profil tanımı, ürün sınıfı yalnızca onayla değişir.

## Beş yol

Giriş kapısında seçilir; birden fazlası ya da hepsi seçilebilir. Sıra her zaman A, B, E, C'dir; D tek başına ya da en sonda yürür.

| Kod | Yol | Ne yapar |
|---|---|---|
| A | Unreal'e geçir | Referanstan sahneyi kurar: Kapı 1 ile 12; sunum modu ya da dijital ikiz isteniyorsa ardından Kapı 15 |
| B | Projeyi analiz et | Mevcut sahneye dokunmadan denetler; eksikleri ve yapılacakları çıkarır |
| C | En iyi render'ı al | Kameranın gördüğünü denetler, render alır (Kapı 13 ile 15), gerekirse manipülasyon sorar |
| E | Yalnızca ayarla gerçekçi yap | Bitmiş sahnede doku ve modele dokunmadan ışık, malzeme, lamba ve render ayarlarını değiştirir; geri alınabilir |
| D | Yalnızca manipülasyon | Hazır kareye son işlem; Unreal açılmaz |

## Çalışma biçimi

Kartta `calisma_bicimi` alanında yazar.

- **adim-adim:** kapının içinde de sorulur. Kapının işi en çok üç parçaya bölünür; her parça bir kareyle gösterilir ve sorulur: Devam · Düzelt · Bu kapıda artık sorma. Son parçanın sorusu kapı sorusudur.
- **kapi-onayli:** her kapının sonunda onay (varsayılan).
- **tam-otomatik:** onay beklenmez; kapılar kalkmaz. Neyin serbest olduğu, neyin kullanıcıyı beklediği ve başlamadan önceki hazırlık listesi `policies/tam-otomatik.md` içindedir. Kip yalnızca o iş için geçerlidir.

## Kapı sırası

Her kapı aynı sırayla yürür: **giriş koşulu → önce karesi → iş → otomatik kontrol ve hafif tarama → kıyas → soru → kayıt ve kontrol noktası.** Hafif tarama, yalnızca bu kapıda eklenenler için `gates/11-teknik-saglik.md` içindeki "Durağan tarama" tablosudur; kontrol noktası `policies/cokme-korumasi.md` bölüm 2'dedir. Kapının ayrıntısını yalnızca o kapıya geldiğinde oku.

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

- **B, C ve E yollarında** hangi kapıların yürüyeceğini yol dosyası belirler. Giriş koşulundaki "Kapı N geçildi" orada "Kapı N bu işte ele alındı ya da atlandı" diye okunur. Yalnızca kontrol edilen kapı `denetlendi`, hiç yürümeyen kapı nedeni notta olmak üzere `atlandi` yazılır.
- **Geçilmiş bir kapının katmanı değişirse** yalnızca ondan etkilenen kapılar yeniden açılır: `policies/olcum-ve-onay.md` bölüm 7.

## Nereye bakılır

| Konu | Yer |
|---|---|
| Giriş kapısı: ne yapılacak | `flow/giris.md` |
| Proje başı sorular | `flow/soru-akisi.md` |
| Mevcut sahneyi denetleme | `flow/analiz.md` |
| Mevcut sahneden en iyi render | `flow/render-yolu.md` |
| Hazır projeyi yalnızca ayarlarla gerçekçi yapma | `flow/ayar-yolu.md` |
| Hazır kareye manipülasyon | `flow/yalniz-manipulasyon.md` |
| Ölçüm sonucu, deneme sayısı, kıyas, "hayır" cevabı | `policies/olcum-ve-onay.md` (ilk kapıdan önce) |
| Kilitli, yorumlanan, serbest; zor görev | `policies/sadakat.md` (ilk yorumdan önce) |
| Çökme, kesilme, kontrol noktası | `policies/cokme-korumasi.md` (ilk ağır işlemden önce) |
| Onaysız çalışma | `policies/tam-otomatik.md` |
| Manipülasyon basamakları | `policies/son-islem.md` (manipülasyondan önce) |
| Sayısal sınırlar | `profiles/sinirlar.json` (elle düzenlenmez) |
| Hava profilleri | `profiles/hava-profilleri.md` |
| Kamera, hareket ve render şablonları | `recipes/kamera.md`, `recipes/hareket.md`, `recipes/render.md` |
| Hazır betikler: ışık durumu, toplu render, malzeme, bitki, cephe (aday) | `recipes/unreal-paketi.md` (Kapı 4, 6, 7, 8, 10 ve 13'te Unreal'de betik yazmadan önce) |
| Rapor şablonları | `templates/rapor-kapi.md`, `templates/rapor-ic.md`, `templates/rapor-musteri.md`, `templates/rapor-denetim.md` |
| Ürün deposu, çeviri tablosu | `depot/urunler.md`, `depot/ceviri-tablosu.md` |
| Hata kataloğu, öğrenilenler | `catalog/hata-katalogu.md` |
| Referans görseller ve çözümlemeleri | `references/README.md`, `references/ANALIZ.md`, `references/studio/STUDYO.md` |

| Araç | Ne yapar |
|---|---|
| `tools/init_project.py` | Projenin veri klasörünü kurar |
| `tools/measure_frame.py` | Kareyi ölçer, sınırla karşılaştırır |
| `tools/compare_sheet.py` | Önce, sonra ve gerçek fotoğrafı tek kıyas görselinde birleştirir; numaralı aday levhası da yapar |
| `tools/check_texture.py` | Doku setini denetler |
| `tools/overlay_check.py` | Vaziyet planı köşe ölçümü; işlenmiş karede kadraj kontrolü ve binayı geri koyma |
| `tools/sun_position.py` | Tarih, saat ve cepheye göre güneş; profilin o gün tutup tutmadığı |
| `tools/analyze_references.py`, `tools/calibrate_limits.py` | Referans kütüphanesinden sayısal sınırları üretir |
| `tools/unreal/tune_project.py` | Hazır projeyi yalnızca ayarlarla düzeltir, geri alır (`flow/ayar-yolu.md`) |
| `tools/unreal/` | Unreal'de çalışan betikler; kullanımı `recipes/unreal-paketi.md` |
| `tools/self_check.py` | Skill deposunun iç tutarlılığını denetler |

Referansların rolü karışmasın: `references/real/` gerçeklik ölçüsü, Pinterest panoları hava hedefi, `references/studio/` kalite hedefidir. "Gerçek gibi mi?" kıyası her zaman `real/` ile yapılır; kıyas fotoğrafının nasıl seçileceği `references/README.md` içindedir. Sayısal yargı yalnızca `profiles/sinirlar.json` dosyasından gelir, belgelerdeki sayılar bağlamdır.

## Unreal ile çalışma

Sahnedeki her işlem Unreal MCP bağlantısıyla yapılır; bağlantı olmadan sahne hakkında tahmin yürütme.

1. Sahne işinden önce `unreal-mcp` skill'ini yükle; kurulum ve arıza giderme oradadır.
2. Bağlantıyı listede görünmesiyle değil, salt okunur bir çağrının cevabıyla doğrula. Cevap yoksa sırayla bak ve eksiği adıyla söyle: Unreal açık mı; ModelContextProtocol ve AllToolsets eklentileri açık mı; sunucu başlatılmış mı; oturum `.mcp.json` dosyasının bulunduğu klasörde mi açılmış.
3. Her oturumda ilk yazmadan önce açık projenin karttaki `unreal_projesi` olduğunu ve başka bir sohbetin aynı sahnede çalışmadığını doğrula: günlüğün son satırı az önce yazılmışsa ve senin değilse sor. Tutmuyorsa hiçbir şey yazma, sor.
4. Proje taşındıysa karttaki yolu güncelle ve kullanıcıya söyle; bulunamayan dış dosyanın yeni yolunu iste. Unreal sürümünü her projede bir kez okuyup karta yaz.

Depoda karşılığı olmayan ya da referansı bulunmayan bölge zor görevdir: `policies/sadakat.md`, "Zor görev". Araç adımını kendin yürüt; kullanıcıdan yalnızca giriş yapmasını iste.

**Ölçülmemiş değerlere dikkat.** `recipes/render.md` içindeki sayılar ve `catalog/hata-katalogu.md` içinde `doğrulanmadı` yazan kayıtlar başlangıç değeridir. Sahne içi kontrollerin (yoğunluk, çakışma, titreme farkı) Unreal'de nasıl ölçüleceği ilk projede netleşir; bir kontrolü ölçemiyorsan atlama, ölçemediğini rapora yaz. İlk projede yazılan ve işe yarayan ölçüm kodu proje klasöründe saklanır, proje sonunda `tools/` klasörüne eklenmek üzere önerilir.

## Skill'in bakımı

- Skill klasöründe kaydedilmemiş değişiklik var mı, oturum başında ve her işin sonunda bir kez bak; varsa listele, onayla kaydet ve gönder. Tam otomatikte skill klasörüne yazılmaz.
- Her kayıttan önce `python "<skill>/tools/self_check.py"` çalışır; bulduğu sorun kapanmadan kaydedilmez.
- Kütüphaneye görsel ekleme sırası: görselleri uzun kenarı en çok 1600 piksel olacak biçimde küçültüp ekle, yeni panoyu `tools/calibrate_limits.py` içindeki aile listesine yaz, `analyze_references.py` ve `calibrate_limits.py` çalıştır, eski ve yeni sınırın farkını kullanıcıya göster, onayla `calibrate_limits.py --yaz` ve kaydet.
