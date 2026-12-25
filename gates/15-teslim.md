# Kapı 15: Teslim

**Katman:** çıktı. **Soru:** müşteriye gidecek paket eksiksiz ve doğru mu?

Bu kapı paketi **hazırlar**; müşteriye göndermez. Gönderim her zaman kullanıcının işidir (tam otomatikte de).

## Giriş koşulu

Kapı 13 ve 14 geçildi. Kartta `insan-gozu-gerekli` ya da `yeniden-acildi` durumunda kapı yok; varsa önce onlar kapanır ya da kullanıcı açıkça "bu haliyle teslim" der.

## Paket

`<proje>/unreal-reality/teslim/<tarih>/` altında:

| Klasör | İçerik |
|---|---|
| `gorseller/` | Teslim edilecek kareler; yatay ve dikey ayrı. Manipülasyon uygulanmışsa işlenmiş sürüm, uygulanmamışsa ana görüntü |
| `film/` | Varsa film dosyaları |
| `uygulama/` | Varsa sunum modu ya da dijital ikiz paketi ve kısa kullanım notu |
| `rapor/` | Müşteri raporu (karttaki biçimde) |

Ana EXR dosyaları ve iç rapor teslim paketine girmez; proje klasöründe kalır.

Dosya adları müşterinin okuyacağı biçimde: `<ProjeAdi>_<kare no>_<profil>_<yatay|dikey>.<uzantı>`. İç kodlar (`K01`, `_ana`, `_islenmis`) müşteri dosyalarında görünmez; eşleme tablosu iç raporda durur.

## Otomatik kontrol

| Kontrol | Geçme koşulu |
|---|---|
| Eksiksizlik | Karttaki her kamera × her profil × her format için bir görsel var; eksik olan gerekçesiyle listelenmiş |
| Çözünürlük | Her görsel karttaki teslim boyutunda; en-boy oranı doğru |
| Son ölçüm | Teslim edilecek her görsel `measure_frame.py` ile ölçülmüş; KALDI yok |
| Doğru sürüm | Manipülasyon uygulanan karede işlenmiş sürüm, diğerlerinde ana görüntü pakette; ikisi karışmamış |
| Sadakat | Manipülasyon uygulanan her karenin bindirme kontrolü kayıtlı ve geçmiş |
| Film | Kare sayısı, kare hızı ve süre plan listesiyle aynı; ilk ve son kare temiz; ses varsa eşzamanlı |
| Uygulama | Paket temiz bir klasörden açılıyor; tur tamamlanıyor; Kapı 12 ölçümleri raporda |
| Yabancı içerik | Pakette referans görseli, Pinterest görseli, deneme karesi, iç not ya da kimlik maskesi yok |
| Renk | Görseller standart ekran renk uzayında ve gömülü profille; EXR değil |
| Adlar | Kurala uygun; Türkçe karakter ve boşluk sorunu yok |

## Raporlar

**Müşteri raporu** (`templates/rapor-musteri.md`): görseller, onay bekleyen varsayımlar (yorumlanan seçimler), fizik düzeltmeleri, öneriler. Teknik ayrıntı, iç kod, hata ve çökme bilgisi yok.

**İç rapor** (`templates/rapor-ic.md`): her şey. Kapı kapı ölçümler, varsayım defterinin tamamı, teknik düzeltmeler, manipülasyon kayıtları ve oranı, çökmeler, render süreleri, açık kalanlar.

## Soru

Paketin içeriğini ve müşteri raporunu göster. "Teslim paketi hazır; değiştirmek istediğin bir şey var mı?" Müşteriye gönderimi kullanıcı yapar.

## Proje sonu kaydı

Teslimden sonra, aynı oturumda:

1. **Ne tuttu, ne tutmadı.** Kapılardaki "hayır" ve "kısmen" cevapları, nedenleri ve çözümleri karttan toplanır.
2. **Kataloğa işlenecekler.** Yeni kusur türleri, çökme tetikleyicileri, manipülasyon nedenleri.
3. **Depo.** Onaylanan ürün ve dokular "tercihli" adayı olarak işaretlenir; reddedilenler nedenleriyle not edilir. Çeviri tablosuna yeni terimler.
4. **Aday profil ve reçete.** Bu projede onaylanan ve mevcut tanımdan farklılaşan hava profili ayarı ya da kamera reçetesi aday olarak önerilir.
5. **Kütüphane.** Kullanıcı isterse müşteri referansı ve en iyi final kareler `references/studio/` altına eklenir; ardından `analyze_references.py` ve `calibrate_limits.py` çalıştırılır.
6. **Kural önerileri.** Skill kurallarında değişiklik gerektiren her şey **öneri** olarak listelenir; onaylananlar skill reposuna işlenir ve commit edilir.

Skill reposundaki değişiklikler (katalog, depo, çeviri tablosu, kütüphane) kullanıcıya özetlenir ve onayla gönderilir.

## Kayıt

Kartta tüm kapılar `gecti` ya da `atlandi`; teslim tarihi ve paket yolu. İş günlüğüne "teslim paketi hazır". Son kontrol noktası: `KN-15-teslim-<tarih>`.
