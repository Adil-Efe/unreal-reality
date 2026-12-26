# Kapı 1: Aktarım

**Katman:** doğruluk. **Soru:** sahne referansla aynı mı?

Bu kapı geçilmeden hiçbir görsel iş (malzeme, ışık, kamera) yapılmaz. Burada kaçan bir ölçek ya da konum hatası sonraki her kapıyı boşa çıkarır.

## Giriş koşulu

- Proje kartı tamamlanmış.
- Karttaki `model_kaynagi` `cizimden` ya da `tariften` ise hazırlıktan sonra "Model yoksa" bölümü yürür; sonraki adımlar ve kontroller kurulan yapıya uygulanır.

## Hazırlık

1. **Tek listede iste:** Unreal projesi yoksa boş bir proje ve aşağıdaki dosyalar; proje başında istendiyse yalnızca gelmeyeni sor. Max'ten dışa aktarımı stüdyo yapar, dosya gelince sen devralırsın.
2. **Bağlantıyla oku:** ışın izleme, render kuyruğu, aktarım eklentisi ve depodaki zorunlu ürünler hazır mı? Eksikleri tek listede ver (`recipes/render.md`, "Gerekenler").
3. **Çalışılacak seviyeyi** karttaki `calisma_seviyesi` alanına yaz.

### Kullanıcıdan istenecek dosyalar

| Dosya | Nasıl olmalı |
|---|---|
| Max'ten dışa aktarılmış model | Blok blok, birimi yazılı |
| Nesne dökümü | Blok başına nesne ve örnek (instance) sayısı |
| Ölçekli çizim | AutoCAD; yoksa ölçeği yazılı PDF |
| Vaziyet planı | Kuzeyi belli, yapı köşeleri okunuyor |
| Bilinen üç ölçü | İki nokta arası, metre |
| Varsa eski render, malzeme listesi, saha fotoğrafı | Özgün dosya |

## Model yoksa

1. **Tarifi al.** Tek düz mesajla sor: kat sayısı, taban ölçüleri, kat yüksekliği, çatı, cephe başına pencere ve kapı düzeni. Çizimden okunanı sorma, teyit ettir. Karttaki sayım tablosuna, kaynağı "onaylı tarif" olarak yaz; kontrollerin referansı budur.
2. **Hedef görseli onaylat** (`policies/sadakat.md`, "Zor görev").
3. **Basit yapıyı sen kur** (Blender ya da Unreal içinde). Eğri yüzeyli ya da ayrıntılı cepheli yapının modelini stüdyodan iste.
4. **Önce kütle:** ölçü, kat ve zemine oturma denetlenir. **Sonra boşluk, doğrama, korkuluk:** sayım ve insan ölçeği denetlenir. Kapı bu ikinci aşamadan sonra geçilir.

## Yapılacaklar

1. **Aktarmadan önce say.** Referans dosyadan (Max sahnesi, AutoCAD, vaziyet planı) şunları çıkar ve karta yaz: blok sayısı, her bloğun kat sayısı, cephe başına pencere ve kapı sayısı, parsel ölçüleri, bilinen iki nokta arası en az üç ölçü. Sayım kaynağı dosyadan okunamıyorsa kullanıcıdan iste; gelmezse tahmin etme, ÖLÇÜLEMEDİ yaz.
2. **Çelişkileri şimdi çöz.** Dosyalar arasında fark varsa `policies/sadakat.md` içindeki sırayla sor; aktarımdan sonraya bırakma.
3. **Parçalı aktar.** Datasmith ya da kullanılan yolla; büyük sahnede blok blok. Her parçadan önce kaydet (`policies/cokme-korumasi.md`).
4. **Katman düzeni kur.** Yapı (gövde, cephe, doğrama, korkuluk) `REF_Mimari`, aktarılan öteki her şey `REF_Diger` katmanında durur; ikisi de kilitli sayılır. Skill'in ekleyeceği her şey ayrı katmanlara gider: `UR_Cevre`, `UR_Peyzaj`, `UR_Eskitme`, `UR_Isik`, `UR_Yasam`, `UR_Kamera`; gizlenen eski haller `UR_Arsiv` katmanına. Bu ayrım kapsam kilidinin temelidir.
5. **Kuzeyi ve konumu ayarla.** Kuzey okunu plandan oku, sahnenin +X ekseniyle arasındaki açıyı derece olarak karttaki `kuzey` alanına yaz; güneş hesabı buna dayanır. Karttaki `ana_cephe` boşsa üstten görüntüyü göster ve sor: "Ana cephe hangisi?" (şıklar görüntüdeki cepheler). Karta blok ve derece olarak yaz.

## Otomatik kontrol

| Kontrol | Nasıl | Geçme koşulu |
|---|---|---|
| Birim ve ölçek | Bilinen üç ölçüyü sahnede ölç | Her biri referansla en fazla %0,5 fark |
| İnsan ölçeği | Kapı yüksekliği, kat yüksekliği, korkuluk yüksekliği | Kapı 2,0 ile 2,4 m, giriş ve vitrin kapısı 3,0 m'ye kadar; konut katı 2,7 ile 3,6 m, ticari zemin kat 5,5 m'ye kadar; korkuluk 1,1 ile 1,3 m. Dışındaysa sor, düzeltme. Yönetmelik karşılığı doğrulanmadı |
| Sayım | Blok, kat, pencere, kapı, örnek sayısı | Referansla aynı |
| Eksik parça | Referanstaki nesne listesi ile sahnedeki liste | Eksik yok; varsa adlarıyla listele |
| Vaziyet uyumu | Köşe ölçümü (aşağıda) | GEÇTİ |
| Pivot ve eksen | Nesnelerin dönüş merkezi ve yönü | Sahne orijininden çok uzakta ya da ters dönmüş nesne yok |
| Ters yüzey | Normal yönü | Görünen ters yüzey yok |
| Çakışan ve kopya nesne | Aynı konumda aynı nesne; üst üste binen yüzey | Yok; kopyalar silinmez, gizlenir ve raporlanır |
| Zemine oturma | Yapının zemin kotu | Havada ya da gömülü değil |

Kalan kontrolü kendin düzelt; düzeltme kilitli öğeye dokunuyorsa sadakat politikasındaki 1 cm kuralı geçerlidir.

### Köşe ölçümü

Planda yeri bilinen en az dört, mümkünse sekiz yapı köşesinin plandaki ve sahnedeki yerini metre olarak yaz. Köşeler birbirinden uzak olsun, tek doğru üzerinde durmasın. Unreal santimetre verir, 100'e böl; işarete dokunma, y eksenini araç çevirir.

```
nokta;plan_x;plan_y;sahne_x;sahne_y
A1;0;0;10;5
A2;24;0;34,01;5
A3;24;14;34;-9,01
A4;0;14;10;-9
```

```
python "<skill>/tools/overlay_check.py" --koseler "<veri>/kiyas/01-koseler.csv" --tolerans-cm 5
```

- AutoCAD çiziminde tolerans 5 cm'dir. Yalnızca PDF ya da tarama varsa `--tolerans-yuzde 0.5`: noktalar arası en uzun mesafenin %0,5'i. İkisi de ilk projede doğrulanır.
- KALDI ise önce köşelerin doğru eşlendiğine, sonra aracın yazdığı nedene (ölçek, birim, ayna) bak; aktarımı düzelt, yapıyı elle kaydırma.
- Vaziyet planı yoksa ölçüm atlanır ve rapora yazılır.

Üstten bindirme görseli yalnızca gözle bakmak içindir; kapıyı açmaz, kapatmaz. Tam tepeden dik görüntü al. Plan ile görüntü aynı kadraja getirilmelidir: planın köşe noktalarını sahnede bul, kamerayı ona göre kur.

```
python "<skill>/tools/overlay_check.py" "<plan>" "<üstten görüntü>" "<veri>/kiyas/01-ustten-bindirme.png" --yalniz-gorsel
```

## Referans kıyası

Bu kapıda önce karesi yoktur; sahne referansla kıyaslanır.

- Üstten bindirme görseli ve köşe farkları.
- Sayım tablosu: referans ve sahne yan yana.
- Müşterinin eski render'ı varsa aynı açıdan nötr, malzemesiz bir kare.

## Soru

Kıyasları göster ve sor. Bu kapıda "gerçeklik seviyesi" değil doğruluk sorulur.

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Sahne referansla örtüşüyor mu? | Aktarım | Evet · Hayır, şurası | Hayır |

## Kapı geçilince

B ve C yollarında ilk ikisi denetimin başında yapılır.

1. **Yapının ilk halini kaydet:** `REF_` katmanlarındaki her nesnenin adı, konumu, dönüşü, ölçeği ve sınır kutusu `<veri>/ref-dokum.json` dosyasına. Sonraki kapılar yapıya dokunulmadığını bununla denetler.
2. **Kıyas kameralarını kur:** `UR_Kamera` içinde göz hizasından (1,6 m) dört yön `KK1` ile `KK4`, kuşbakışı `KK5`. Karta `kiyas` durumuyla yaz. (B ve C'de denetim kopyasında kurulur: `flow/analiz.md`, "2. Kare al".)
3. **Taslak kareleri seçtir** (`ciktilar` içinde `duragan-kare` varsa). Önce seti sor; adaylar yalnızca o set için üretilir (`gates/10-kamera.md`, "Taslak kareler"). Seçilenler karta `taslak` durumuyla yazılır, Kapı 10'da kilitlenir.

| Soru | Başlık | Şıklar | Çoklu |
|---|---|---|---|
| Hangi kareleri hazırlayalım? | Set | Tek yapı (5 kare) · Çok bloklu site (5 kare) · Tam set (10 kare) | Hayır |

Blok sayısına uyan set ilk sıraya, "(Önerilen)" etiketiyle gelir; içerikleri `recipes/kamera.md` içindedir.

## Kayıt

- Kartta kapı durumu, tarih, kontrol noktası adı.
- Sayım tablosu ve bilinen ölçüler karta.
- Yapılan her teknik düzeltme varsayım defterine.
- Rapor: `raporlar/01-aktarim-<tarih>.md`.

## Sık hatalar

- Birim farkı (santimetre yerine milimetre ya da metre): her şey 10 ya da 100 kat hatalı çıkar; insan ölçeği kontrolü bunu yakalar.
- Aynı nesnenin iki kez aktarılması: titremenin ilk nedeni.
- Max'teki örneklerin (instance) tek tek ağlara dönüşmesi: sahneyi ağırlaştırır. Örnek sayısı dökümle aynı mı bak; değilse kaynak sahnede dönüşümleri sıfırlatıp yeniden aktar.
- Kuzeyin çizimde yukarı olduğunu varsaymak: vaziyet planındaki kuzey okunu oku.
