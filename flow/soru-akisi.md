# Proje başı soru akışı

Giriş kapısından (`flow/giris.md`) sonra yürütülür. Hangi turların sorulacağını seçilen yol belirler; tablo `flow/giris.md` içindedir. Aşağıdaki akışın tamamı A yolu (Unreal'e geçir) içindir. Amaç: sonraki tüm kapıların ihtiyaç duyduğu bilgiyi bir kez almak ve `proje-karti.md` dosyasına yazmak.

## Nasıl sorulur

- AskUserQuestion kullan. Bir çağrıda en fazla 4 soru, bir soruda 2 ile 4 şık vardır; "Diğer" kendiliğinden eklenir, ayrıca yazma.
- Önerdiğin şık ilk sırada ve sonunda "(Önerilen)" olsun.
- Kullanıcı ilk mesajında bir bilgiyi zaten verdiyse o soruyu atla ve karta yaz.
- Serbest metin gereken bilgileri (proje adı, müşteri, konum) şıkla sorma; tek bir düz mesajla birlikte iste.
- Her turdan sonra cevapları karta yaz, sonra sıradaki tura geç.
- Kullanıcı "sonra karar veririm" derse alanı `bekliyor` olarak yaz ve o bilgiye ihtiyaç duyan kapıda yeniden sor.

## Tur 0: düz mesajla istenenler

Tek mesajda sor: proje adı, müşteri adı, parselin konumu (adres ya da koordinat) ve kuzey yönü biliniyorsa nasıl bilindiği.

Koordinat güneş hesabı için gerekir. Bilinmiyorsa şehir merkezini kullan ve varsayım defterine yaz.

## Tur 1: niyet

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Bu projeden hangi çıktılar isteniyor? | Çıktı | Render · Sunum modu · Dijital ikiz | Evet |
| Görünüm hangi ayarda olsun? | Ayar | Gerçekçi: gerçek fotoğraf sınırlarında (Önerilen) · Sunum: biraz daha sıcak ve doygun · İkisi de | Hayır |
| Hangi formatlar gerekiyor? | Format | Yatay · Dikey · İkisi de (Önerilen) | Hayır |
| Nasıl çalışalım? | Çalışma | Kapı onaylı: her kapının sonunda onay (Önerilen) · Adım adım: her adımda onay · Tam otomatik: onaysız, raporlarla | Hayır |

"Tam otomatik" seçilirse Tur 6'da bütçeyi mutlaka sor ve `policies/tam-otomatik.md` içindeki bekleyen beş şeyi kullanıcıya bir kez özetle.

## Tur 2: şehir ve envanter

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Hangi şehirde bulunuyorsunuz? | Şehir | Konya | Hayır |
| Elinizde hangi model ve çizim dosyaları var? | Model | 3ds Max sahnesi · AutoCAD çizimi · Vaziyet planı · Hiçbiri | Evet |
| Elinizde hangi yardımcı belgeler var? | Belgeler | Eski render ya da görsel · Malzeme listesi · Saha fotoğrafı · Hiçbiri | Evet |

Şehir sorusunda şimdilik tek şık vardır; başka şehir "Diğer" ile gelir ve o şehir için peyzaj listesi ile şehir görünümü olmadığını söyle. Şehir yalnızca şehir görünümü, güneş hesabı ve peyzaj tür seçimi için kullanılır.

Cevaba göre senaryoyu karta yaz:

- **tam-referans:** model (Max) ve en az bir çizim var.
- **kismi-referans:** yalnızca biri var ya da yalnızca görsel var.
- **sifirdan:** hiçbiri yok. Bu durumda tarif ve onaylanan hedef görsel referans olur; zor görev protokolü baştan devreye girer.

Var denen her dosyanın yolunu iste ve karta yaz.

## Tur 3: referans

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Bu proje için referans görsel ya da video var mı? | Referans | Kütüphanedekileri kullan (Önerilen) · Müşteri verdi · İkisi de · Yok | Hayır |

- **Müşteri verdi:** dosyaları ya da bağlantıları iste, `<proje>/unreal-reality/referanslar/` altına koy. Skill reposuna koyma.
- **Kütüphanedekiler:** Tur 4'te seçilen profile en yakın örnekleri `references/studio/` ve `references/real/` içinden göster.
- Her referansı çözümle (ışık yönü, ton, doygunluk, kamera yüksekliği, hareket), en yakın profile ve reçeteye bağla, "Bu referanstan şunu anladım: ..." diye teyit iste.
- Referans gerçeklik sınırlarını aşıyorsa söyle ve "sunum" ayarını öner.

## Tur 4: hava

Profil sayısı dört şıkkı aştığı için iki adımda sorulur.

**Adım 1**

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Hangi ışık koşulları isteniyor? | Işık | Gündüz · Altın saat · Blue hour ve gece · Kapalı ve özel hava | Evet |
| Hangi mevsim? | Mevsim | Yaz (Önerilen) · İlkbahar · Sonbahar · Kış | Hayır |

**Adım 2:** seçilen her aile için ayrı soru.

| Aile | Şıklar |
|---|---|
| Gündüz | Berrak ikindi (Önerilen) · Parçalı bulutlu gündüz · Kuşluk · Öğle |
| Altın saat | Akşam golden hour (Önerilen) · Sabah golden hour ve hafif pus · Gün batımı |
| Blue hour ve gece | Akşam blue hour (Önerilen) · Blue hour ve ıslak zemin · Gece |
| Kapalı ve özel hava | Kapalı yumuşak (Önerilen) · Sis · Fırtına öncesi · Kar |

Kurallar:

- Bir projede birden fazla profil seçilebilir; her biri karta ayrı satır olarak yazılır.
- Sunum modu ve dijital ikiz seçildiyse profillerin tek bir gün eğrisinin durakları olacağını söyle.
- Cephe uyumu: ana cephe seçilen saatte ışık almıyorsa (kuzey yönü ve güneş hesabından) kullanıcıyı uyar ve en yakın uygun saati öner. Bu kontrol kuzey ve konum bilgisi geldiğinde yapılır.
- Öğle profili seçilirse uyar: stüdyo kütüphanesindeki hiçbir kare öğle ışığında değil; cephe düz görünür.

## Tur 5: içerik

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Yapı ne kadar yaşanmış görünsün? | Eskitme | Hafif yaşanmış (Önerilen) · Yeni teslim · Yaşanmış | Hayır |
| Peyzaj için elimizde ne var? | Peyzaj | Çizimde yerleşim var · Yalnızca tarif var · Hiçbir şey yok, skill önersin | Hayır |
| Sahnede hangileri olsun? | Yaşam | İnsan · Araç · Balkon ve bahçe eşyası · Hiçbiri | Evet |
| Yapay ışıklandırma? | Işıklar | Profil gerektiriyorsa kur (Önerilen) · Her durumda kur · Kurma | Hayır |

## Tur 6: teslim

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Müşteri hangi bilgisayarda çalıştıracak? | Donanım | Bilinmiyor, orta seviye varsay (Önerilen) · Güçlü ekran kartı · Dizüstü ya da zayıf kart · Müşteride çalışmayacak | Hayır |
| Raporlar hangi biçimde olsun? | Rapor | Web sayfası (Önerilen) · PDF · İkisi de | Hayır |
| Render sonrası manipülasyona izin var mı? | Son işlem | Gerekirse evet (Önerilen) · Yalnızca renk ve ton · Hayır | Hayır |
| Ücretli model, doku ya da üretim kredisi için bütçe? | Bütçe | Harcama yok (Önerilen) · Her harcamada sor · Belirli bir üst sınır | Hayır |

- Donanım sorusu yalnızca sunum modu ya da dijital ikiz seçildiyse sorulur.
- Manipülasyon sorusu giriş kapısında cevaplandıysa sorulmaz.
- "Belirli bir üst sınır" seçilirse tutarı düz mesajla iste.

## Akışın sonunda

1. Kartın tamamını kısa bir özetle göster ve "Bu bilgilerle başlayalım mı?" diye sor.
2. Bu projede hangi kapıların açık, hangilerinin atlanacağını karta yaz:
   - Performans: yalnızca sunum modu ya da dijital ikiz varsa açık.
   - Yapay ışıklandırma: "Kurma" seçildiyse ve hiçbir profil gece ya da blue hour değilse hafif geçilir.
   - Son işlem: manipülasyon "Hayır" ise yalnızca ölçüm yapılır.
3. Unreal sürümünü MCP üzerinden oku ve karta yaz.
4. İş günlüğüne "Proje kartı tamamlandı" yaz ve seçilen yola gir: A için Kapı 1, B için `flow/analiz.md`, C için `flow/render-yolu.md`.
