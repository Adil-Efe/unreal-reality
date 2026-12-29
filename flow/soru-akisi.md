# Proje başı soru akışı

Giriş kapısından (`flow/giris.md`) sonra yürütülür. Hangi turların sorulacağını seçilen yol belirler; tablo `flow/giris.md` içindedir. Aşağıdaki akışın tamamı A yolu (Unreal'e geçir) içindir. Amaç: sonraki tüm kapıların ihtiyaç duyduğu bilgiyi bir kez almak ve `proje-karti.md` dosyasına yazmak. Yalnızca tek kapıyı ilgilendiren soru o kapıda sorulur (Tur 5).

## Nasıl sorulur

- AskUserQuestion kullan. Bir çağrıda en fazla 4 soru, bir soruda 2 ile 4 şık vardır; "Diğer" kendiliğinden eklenir, ayrıca yazma.
- Kullanıcıya "siz" diye hitap et. Başlık en fazla 12 karakterdir; kapı sorusunda kapının kısa adıdır.
- Önerdiğin bir şık varsa ilk sırada ve sonunda "(Önerilen)" olsun.
- Şıkkı yazılmamış kapı sorusunda "Evet, devam · Değiştireceklerim var" kullan.
- Kullanıcı ilk mesajında bir bilgiyi zaten verdiyse o soruyu atla ve karta yaz.
- Serbest metin gereken bilgileri (proje adı, müşteri, konum) şıkla sorma; tek bir düz mesajla birlikte iste.
- Her turdan sonra cevapları karta yaz, sonra sıradaki tura geç. Cevap sonradan değişirse eski değeri yanına not düş.
- "Diğer" cevabını tek cümleyle yorumla ve teyit et. Kullanıcı "sonra karar veririm" derse alanı `bekliyor` olarak yaz ve o bilgiye ihtiyaç duyan kapıda yeniden sor.
- Yanıtsız kalan soruyu bir kez yeniden sor; yine boşsa `bekliyor` yaz.
- **Çelişki, ikinci cevabın geldiği ekranda bir kez çözülür;** kapanış özetinde yeniden sorulmaz. Örnekler: kar ile kış dışı mevsim; "Hiçbiri" ya da "Yok" ile başka şık; "Kurma" ile gece ya da blue hour.

## Tur 0: düz mesajla istenenler

Tek mesajda sor: proje adı, müşteri adı, parselin konumu (adres ya da koordinat), kuzey yönünün nereden bilindiği ve ana cephenin hangisi olduğu (birden çok blok varsa hangi bloğun). İç kodu (`proje_kodu`) sen öner, aynı mesajda teyit et.

Koordinat güneş hesabı için gerekir. Bilinmiyorsa şehir merkezini kullan ve varsayım defterine yaz. Ana cephe bilinmiyorsa `bekliyor` yaz; Kapı 1 kuşbakışı kareyi göstererek sorar.

## Tur 1: niyet

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Bu projeden hangi çıktılar isteniyor? | Çıktı | Durağan kare · Film · Sunum modu · Dijital ikiz | Evet |
| Görünüm hangi ayarda olsun? | Ayar | Gerçekçi: gerçek fotoğraf sınırlarında (Önerilen) · Sunum: biraz daha sıcak ve doygun · İkisi de | Hayır |
| Nasıl çalışalım? | Çalışma | Kapı onaylı: her kapının sonunda onay (Önerilen) · Adım adım: kapı başına en çok üç onay · Tam otomatik: onaysız, raporlarla | Hayır |

- **İkisi de:** tek render alınır, ondan gerçekçi ve sunum olmak üzere iki ton sürümü çıkarılır; süre ikiye katlanmaz. İkisinin penceresi gerçekçi olanınkidir. Sıcak pencereli sunum ikinci render demektir ve yalnızca kullanıcı isterse yapılır; süre farkı Kapı 10'da çekim listesiyle söylenir. Kartta ikinci hava satırı açılmaz.
- **Tam otomatik:** sorular yine başta sorulur, Tur 5 dahil; kip akışın sonundaki onayla başlar. Neyin kullanıcıyı bekleyeceğini `policies/tam-otomatik.md`, "Bekleyenler" listesinden bir kez özetle.
- Seçilen iş istenen çıktıyı veriyor mu bak: `flow/giris.md`, "Durum kontrolü".
- C de seçildiyse render sorularını hemen ardından sor: `flow/render-yolu.md` bölüm 1.

## Tur 2: şehir ve envanter

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Proje hangi şehirde? | Şehir | Konya · Başka şehir | Hayır |
| Elinizde hangi model ve çizim dosyaları var? | Model | 3ds Max sahnesi · AutoCAD çizimi · Vaziyet planı · Hiçbiri | Evet |
| Elinizde hangi yardımcı belgeler var? | Belgeler | Eski render ya da görsel · Malzeme listesi · Saha fotoğrafı · Hiçbiri | Evet |

Tur 0'daki adres şehri zaten söylüyorsa şehir sorusunu atla. "Başka şehir" seçilirse adını düz mesajla iste ve şehir görünümünün yalnızca Konya için hazır olduğunu söyle. Şehir yalnızca şehir görünümü, güneş hesabı ve peyzaj tür seçimi için kullanılır; bitkiler projenin iklimine göre seçilir.

Cevaba göre iki alanı karta yaz:

| Eldeki | `model_kaynagi` | `referans_durumu` |
|---|---|---|
| 3ds Max sahnesi | `max` | `dosya-var` |
| Çizim ya da plan var, model yok | `cizimden` | `dosya-var` |
| Yalnızca görsel, fotoğraf ya da tarif | `tariften` | `tarif-referans` |
| Hazır Unreal sahnesi (B, C, E) | `mevcut-sahne` | Dosya varsa `dosya-var`, yoksa `sahne-referans` |

`cizimden` ve `tariften` işlerinde yapının nasıl kurulacağı `gates/01-aktarim.md`, "Model yoksa" bölümündedir.

Var denen dosyaları `gates/01-aktarim.md`, "Hazırlık" listesine göre tek mesajda iste; her dosyanın yolunu karta yaz. Müşterinin verdiği kaynak dosyalar değiştirilmez, işlem gerekiyorsa kopyası üzerinde yapılır.

## Tur 3: referans

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Bu proje için hangi referans görsel ya da videoları kullanalım? | Referans | Kütüphanedekiler (Önerilen) · Müşteri verdi · Benim ekleyeceklerim var · Yok | Evet |

- **Müşteri verdi, Benim ekleyeceklerim var:** dosyaları ya da bağlantıları iste, `<veri>/referanslar/` altına koy. Skill reposuna koyma. Bunları Tur 4'ten önce çözümle; Tur 4'te önerilen şıkkı bunlar belirler.
- **Kütüphanedekiler:** seçilen profile en yakın örnekleri Tur 4'ten hemen sonra `references/studio/` ve `references/real/` içinden göster.
- **Yok:** yalnızca projeye özel referans olmadığını anlatır; kapılardaki gerçek fotoğraf kıyası yine yapılır.
- Her referansı çözümle (ışık yönü, ton, doygunluk, kamera yüksekliği, hareket), en yakın profile ve reçeteye bağla, "Bu referanstan şunu anladım: ..." diye teyit iste. Çok sayıda referansı gruplayıp tek seferde teyit et.
- Referans gerçeklik sınırlarını aşıyorsa söyle ve "sunum" ayarını öner.

## Tur 4: hava

Profil sayısı dört şıkkı aştığı için iki adımda sorulur.

**Adım 1**

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Hangi ışık koşulları isteniyor? | Işık | Gündüz · Altın saat · Blue hour ve gece · Kapalı ve özel hava | Evet |
| Hangi mevsim? | Mevsim | Yaz (Önerilen) · İlkbahar · Sonbahar · Kış | Hayır |

**Adım 2:** seçilen her aile için bir soru, hepsi aynı çağrıda.

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Hangi gündüz ışığı? | Gündüz | Berrak ikindi (Önerilen) · Parçalı bulutlu gündüz · Kuşluk · Öğle | Evet |
| Hangi altın saat? | Altın saat | Akşam golden hour (Önerilen) · Sabah golden hour ve hafif pus · Gün batımı | Evet |
| Blue hour mu, gece mi? | Blue ve gece | Akşam blue hour (Önerilen) · Blue hour ve ıslak zemin · Gece | Evet |
| Hangi kapalı ya da özel hava? | Özel hava | Kapalı yumuşak (Önerilen) · Sis · Fırtına öncesi · Kar | Evet |

Kurallar:

- Bir projede birden fazla profil seçilebilir; her biri karta kendi mevsimiyle ayrı satır olarak yazılır.
- Sunum modu ve dijital ikiz seçildiyse profillerin tek bir gün eğrisinin durakları olacağını söyle.
- Seçilen her profilin o mevsimde tutup tutmadığına bak. Tutmuyorsa hemen söyle, en yakın profili ya da tutan mevsimi öner:

  ```
  python "<skill>/tools/sun_position.py" --enlem 37.87 --boylam 32.49 --mevsim yaz --profil P01 --cephe 200
  ```

- Cephe uyumu: ana cephe seçilen saatte ışık almıyorsa (aynı komut söyler) kullanıcıyı uyar ve en yakın uygun saati, hiçbir saat uymuyorsa sırayla blue hour, kapalı hava ya da yaz tarihini öner. Bu kontrol kuzey, konum ve ana cephe bilgisi geldiğinde bir kez yapılır, sonraki kapılarda yinelenmez.
- Kar seçildi ve mevsim kış değilse kışı öner:

  | Soru | Başlık | Şıklar | Çoklu |
  |---|---|---|---|
  | Kar seçtiniz ama mevsim kış değil. Nasıl olsun? | Kar | Yalnızca kar karesi kış olsun (Önerilen) · Bütün kareler kış olsun · Kardan vazgeçelim | Hayır |

- Öğle profili seçilirse uyar: stüdyo kütüphanesindeki hiçbir kare öğle ışığında değil; cephe düz görünür.

## Tur 5: içerik

Bu sorular kapı onaylı ve adım adım çalışmada kendi kapısında, tam otomatikte hepsi burada sorulur.

**Kapı 2'nin başında, tek ekranda:**

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Peyzaj için elinizde ne var? | Peyzaj | Çizimde yerleşim var · Yalnızca tarif var · Hiçbir şey yok, skill önersin | Hayır |
| Yapay ışıklandırma kurulsun mu? | Işıklar | Profil gerektiriyorsa kur (Önerilen) · Her durumda kur · Kurma | Hayır |
| Sahnede hangileri olsun? | Yaşam | İnsan · Araç · Balkon ve bahçe eşyası · Hiçbiri | Evet |

Gece ya da blue hour profili varsa "Kurma" şıkkını gösterme.

**Eskitme Kapı 5'te, donanım Kapı 12'de** (yalnızca sunum modu ya da dijital ikizde):

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Yapı ne kadar yaşanmış görünsün? | Eskitme | Hafif yaşanmış (Önerilen) · Yeni teslim · Yaşanmış | Hayır |
| Müşteri hangi bilgisayarda çalıştıracak? | Donanım | Bilinmiyor, orta seviye varsay (Önerilen) · Güçlü ekran kartı · Dizüstü ya da zayıf kart · Müşteride çalışmayacak | Hayır |

## Tur 6: teslim

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Görseller hangi ölçüde olsun? | Ölçü | Uzun kenar 3840, yatay 16:9 ve dikey 4:5 (Önerilen) · Uzun kenar 3840, yalnızca yatay 16:9 · Uzun kenar 3840, yalnızca dikey 4:5 | Hayır |
| Ne kadar süremiz var? | Süre | Bugün · Birkaç gün · Sınır yok | Hayır |
| Bu projenin görüntüleri dış servislere yüklenebilir mi? | Yükleme | Evet · Yalnızca Adobe · Hayır | Hayır |
| Raporlar hangi biçimde olsun? | Rapor | Yerel web sayfası (Önerilen) · PDF · İkisi de | Hayır |

- Yalnızca sunum modu ya da dijital ikiz isteniyorsa ölçü ve süre sorulmaz. C de seçildiyse süre render sorularında alınmıştır, burada sorulmaz. Cevabın karta saat olarak nasıl yazılacağı `flow/render-yolu.md` bölüm 1'dedir.
- Yükleme sorusunun açıklaması: "Bu izin Flow, ChatGPT, ReRender ve Adobe içindir. Claude kareleri çalışırken zaten görür; kıyaslar yalnızca size gelir." Cevap `dis_servis_izni` alanına `hepsi`, `adobe` ya da `hayir` olarak yazılır.
- Rapor biçimi müşteri raporu ile iş sonu raporu içindir; kapı raporları sohbette özetlenir. Yerel web sayfası, bilgisayarda duran tek dosyadır.
- Film isteniyorsa ardından yalnızca süresini sor. Kare hızı karta 25 yazılır.

  | Soru | Başlık | Şıklar | Çoklu |
  |---|---|---|---|
  | Film ne kadar sürsün? | Film süresi | Yaklaşık 40 saniye (Önerilen) · Yaklaşık 20 saniye · Yaklaşık 60 saniye | Hayır |

- Bütçe sorulmaz: ücretli ürün Kapı 2'nin tablosunda fiyatıyla onaya gelir.

## Akışın sonunda

1. Kartın tamamını kısa bir özetle göster (kare hızı gibi sormadan yazdıkların da görünsün) ve "Bu bilgilerle başlayalım mı?" diye sor: Evet, devam · Değiştireceklerim var. Tam otomatikte aynı ekrana `policies/tam-otomatik.md`, "Ayrılmadan önce" listesi de girer; kipi bu tek onay başlatır.
2. Bu projede hangi kapıların açık, hangilerinin atlanacağını karta yaz (B ve C'de yol dosyası belirler):
   - Performans: yalnızca sunum modu ya da dijital ikiz varsa açık.
   - Yapay ışıklandırma: "Kurma" denirse (Tur 5) ve hiçbir profil gece ya da blue hour değilse hafif geçilir.
   - Render ve son işlem (13, 14): kare ya da film istenmiyorsa ya da C seçilmediyse `atlandi`. Teslim (15): gezilebilir çıktı da yoksa `atlandi`.
   - Son işlem: manipülasyon "Hayır" ise yalnızca ölçüm yapılır.
3. Unreal sürümünü ve açık seviyenin yolunu MCP üzerinden oku; `unreal_surumu` ve `calisma_seviyesi` alanlarına yaz.
4. İş günlüğüne "Proje kartı tamamlandı" yaz ve seçilen yola gir: A için Kapı 1, B için `flow/analiz.md`, C için `flow/render-yolu.md`.
