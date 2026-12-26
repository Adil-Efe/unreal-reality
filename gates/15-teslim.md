# Kapı 15: Teslim

**Katman:** çıktı. **Soru:** müşteriye gidecek paket eksiksiz ve doğru mu?

Bu kapı paketi **hazırlar**; müşteriye göndermez. Gönderim her zaman kullanıcının işidir (tam otomatikte de).

## Giriş koşulu

Bu işte yürüyen her kapı geçti ya da denetlendi. Kare ve film yoksa 13 ile 14 `atlandi` yazılır; 15 yalnızca gezilebilir çıktı da yoksa atlanır. Kısmen, bekleyen ya da KALDI kayıt varsa kullanıcıya göster ve sor: "Açık notlar var, ne yapalım?" (Böyle teslim et · Önce düzelt). "Böyle teslim et" denirse notlar kapanır, eksikler gerekçesiyle listelenir, paket normal adla hazırlanır. Tam otomatikte sorulmaz: paket taslak adıyla hazırlanır.

- Paketten önce kartın "hayır ve kısmen" tablosundaki açık notları ve `goz-onayi-bekliyor` kareleri kullanıcıya yeniden göster.
- Taslak pakette bekleyen kare ötekileri durdurmaz: `goz-onayi-bekliyor` ve `taslak` olanlar pakete durumlarıyla girer, `insan-gozu-gerekli` olan eksik listesinde nedeniyle durur.
- KALDI kare için kartta "olduğu gibi teslim" kararı yazılıysa o kayıt kapanmış sayılır.

## Paket

`<veri>/teslim/<tarih>/` altında; aynı gün ikinci paket `-2`, taslak paket `-taslak` ekini alır:

| Klasör | İçerik |
|---|---|
| `gorseller/` | Teslim edilecek kareler; yatay ve dikey ayrı. Kartın render kayıtlarında `onaylandi` yazan son klasörden alınır. Manipülasyon uygulanmışsa işlenmiş sürüm, uygulanmamışsa ana görüntü |
| `film/` | Varsa film dosyaları |
| `uygulama/` | Varsa sunum modu ya da dijital ikiz paketi (son paketin yolu Kapı 12 satırının Not sütununda) ve kısa kullanım notu |
| `rapor/` | Müşteri raporu (karttaki biçimde) |

Ana EXR dosyaları ve iç rapor teslim paketine girmez; proje klasöründe kalır.

Dosya adları müşterinin okuyacağı biçimde: `<ProjeAdi>_<kare no>_<profil>_<yatay|dikey>.<uzantı>`. `<profil>` burada okunur kısa addır (`aksam-golden-hour`); iki görünüm seçildiyse ada `_gercekci` ya da `_sunum` eklenir. İç kodlar (`K01`, `P01`, `_ana`, `_islenmis`) müşteri dosyalarında görünmez; eşleme tablosu iç raporda durur.

## Otomatik kontrol

| Kontrol | Geçme koşulu |
|---|---|
| Eksiksizlik | Kameralar tablosunda istenen her kare; iki görünüm de seçildiyse her karenin iki ton sürümü. Eksik olan gerekçesiyle listelenmiş |
| Çözünürlük | Her görsel karttaki teslim boyutunda (`teslim_olcusu`); en-boy oranı doğru |
| Son ölçüm | Teslim edilecek her görsel `measure_frame.py` ile, iki görünümde her biri kendi ayarıyla ölçülmüş; KALDI yok ya da "olduğu gibi teslim" kararı kartta |
| Doğru sürüm | Manipülasyon uygulanan karede işlenmiş sürüm, diğerlerinde ana görüntü pakette; ikisi karışmamış |
| Sadakat | İkinci ya da üçüncü basamak uygulanan her karede maske içi farkın 0 olduğu ya da kullanıcının göz onayı kayıtlı |
| Yapının ilk hali | `<veri>/ref-dokum.json` sahneyle karşılaştırılmış; her farkın defterde karşılığı var (`policies/sadakat.md`, "Doğrulama") |
| Film | Kare sayısı, kare hızı ve süre plan listesiyle aynı; ilk ve son kare temiz; tek video dosyası (`recipes/render.md`, "Film birleştirme"). Ses yalnızca kullanıcının lisanslı dosyasıysa var ve eşzamanlı |
| Uygulama | Paket temiz bir klasörden açılıyor; tur tamamlanıyor; Kapı 12 ölçümleri raporda |
| Haklar | Uygulama paketindeki ürünlerden "Uygulama içinde dağıtım" sütunu `evet` olmayanlar (`-` yazan ve depoda satırı olmayan dahil) adıyla kullanıcıya listelenmiş (`depot/urunler.md`). Her teslim karesi tam boyutunda incelenmiş: okunaklı plaka, tanınan marka ya da öne çıkan yüz yok |
| Yabancı içerik | Pakette referans görseli, Pinterest görseli, deneme karesi, iç not ya da maske yok. Müşteri raporunda yorum satırı ve iç kod kalmamış. Uygulama, `UR_Arsiv` katmanı ve kontrol noktası kopyaları olmadan paketlenmiş |
| Renk | Görseller standart ekran renk uzayında (sRGB) ve gömülü profille; EXR değil. Profil, paketteki PNG kopyasına Pillow ile gömülür (`icc_profile`); piksel değişmez |
| Adlar | Kurala uygun; Türkçe karakter ve boşluk sorunu yok |

## Raporlar

**Müşteri raporu** (`templates/rapor-musteri.md`): görseller, onay bekleyen seçimler (defterde türü `yorum` olan bütün satırlar ile türü `serbest` olan bitki, armatür, araç ve eşya seçimleri; kararı kim vermiş olursa olsun), kullanılan malzemeler, fizik düzeltmeleri, öneriler. Teknik ayrıntı, iç kod, hata ve çökme bilgisi yok.

**İç rapor** (`templates/rapor-ic.md`): her şey. Kapı kapı ölçümler, varsayım defterinin tamamı, teknik düzeltmeler, manipülasyon kayıtları ve oranı, çökmeler, render süreleri, kontrol noktalarının yolu ve boyutu, açık kalanlar.

**Biçim** (`rapor_bicimi`, iki rapor için): `.md` her zaman yazılır ve kaynaktır; `<veri>/raporlar/` altında durur, müşteri paketine yalnızca seçilen biçim konur (seçilen biçim `.md` ise o). Web sayfası, aynı klasörde aynı adla duran, görselleri içine gömülü tek dosyalık yerel sayfadır; PDF bu sayfadan Edge ile yazdırılır (denenmedi). İnternette yayımlama yalnızca kullanıcı isterse yapılır ve gerçek fotoğraf sütunu çıkarılır.

## Soru

Paketin içeriğini, eksik listesini ve müşteri raporunu göster, sonra sor. Müşteriye gönderimi kullanıcı yapar.

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Teslim paketi hazır; bu haliyle uygun mu? | Teslim | Evet, devam · Değiştireceklerim var | Hayır |

## Proje sonu kaydı

Teslimden sonra, aynı oturumda. Tam otomatikte skill klasörüne yazılmaz; kayıtlar iç raporun "Skill için öneriler" bölümünde birikir.

1. **Ne tuttu, ne tutmadı.** Kapılardaki "hayır" ve "kısmen" cevapları, nedenleri ve çözümleri karttan toplanır.
2. **Kataloğa işlenecekler.** Yeni kusur türleri, çökme tetikleyicileri, manipülasyon nedenleri ve bu işin manipülasyon oranı. Skill tablolarına proje adı değil `proje_kodu` yazılır; karşılığı kartta durur.
3. **Depo.** Onaylanan ürün ve dokular "tercihli" adayı olarak işaretlenir; reddedilenler nedenleriyle not edilir. Çeviri tablosuna yeni terimler.
4. **Aday profil ve reçete.** Bu projede onaylanan ve mevcut tanımdan farklılaşan hava profili ayarı ya da kamera reçetesi aday olarak önerilir.
5. **Kütüphane.** Kullanıcı isterse müşteri referansı ve en iyi final kareler `references/studio/` altına eklenir. Önce iki şey sor: "Proje duyuruldu mu?" ve "Müşteri, görsellerinin saklanmasına izin veriyor mu?" (Evet · Hayır). Biri hayırsa eklenmez. Ekleme sırası SKILL.md, "Skill'in bakımı" bölümündedir. Skill'in kendi kareleri yalnızca kalite hedefidir, sınır hesabına girmez.
6. **Kural önerileri.** Skill kurallarında değişiklik gerektiren her şey **öneri** olarak listelenir; onaylananlar skill reposuna işlenir ve commit edilir.

Skill reposundaki değişiklikler (katalog, depo, çeviri tablosu, kütüphane) kullanıcıya özetlenir ve onayla gönderilir (SKILL.md, "Skill'in bakımı"). Skill deposuna yalnızca adı yazılan dosyalar eklenir; toplu ekleme yapılmaz.

## İşin kapanışı

Bu kapı yürümüyorsa (yalnızca sahne kurma ya da analiz, gezilebilir çıktı yok) paket ve müşteri raporu hazırlanmaz: iş kısa iç rapor ve yukarıdaki proje sonu kaydıyla kapanır. Kapanmadan önce yapının ilk hali (`<veri>/ref-dokum.json`) sahneyle karşılaştırılır (`policies/sadakat.md`, "Doğrulama").

Her işin sonunda kontrol noktaları kullanıcıya boyutlarıyla gösterilir; skill silmez, arşive taşımayı önerir.

## Kayıt

Kapı durumları giriş koşulundaki gibidir. Kartın İşler tablosuna iş no, tarih ve teslim klasörü yazılır. İş günlüğüne "teslim paketi hazır". Son kontrol noktası: `KN-15-teslim-<tarih>-<saat>`.
