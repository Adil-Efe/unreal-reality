# Kapı 1: Aktarım

**Katman:** doğruluk. **Soru:** sahne referansla aynı mı?

Bu kapı geçilmeden hiçbir görsel iş (malzeme, ışık, kamera) yapılmaz. Burada kaçan bir ölçek ya da konum hatası sonraki her kapıyı boşa çıkarır.

## Giriş koşulu

- Proje kartı tamamlanmış.
- Kontrol noktası yöntemi kartta yazıyor; yazmıyorsa şimdi sor: seviyenin adlandırılmış kopyası (Önerilen), sürüm denetimi, tüm projenin kopyası.
- Senaryo `sifirdan` ise bu kapı aktarım yerine **kütle kurulumunu** denetler: tarif ve onaylı hedef görsele göre kurulan kaba kütle aşağıdaki kontrollerden geçer; "referans" olarak onaylı tarif kullanılır.

## Yapılacaklar

1. **Aktarmadan önce say.** Referans dosyadan (Max sahnesi, AutoCAD, vaziyet planı) şunları çıkar ve karta yaz: blok sayısı, her bloğun kat sayısı, cephe başına pencere ve kapı sayısı, parsel ölçüleri, bilinen iki nokta arası en az üç ölçü. Sayım kaynağı dosyadan okunamıyorsa kullanıcıdan iste.
2. **Çelişkileri şimdi çöz.** Dosyalar arasında fark varsa `policies/sadakat.md` içindeki sırayla sor; aktarımdan sonraya bırakma.
3. **Parçalı aktar.** Datasmith ya da kullanılan yolla; büyük sahnede blok blok. Her parçadan önce kaydet (`policies/cokme-korumasi.md`).
4. **Katman düzeni kur.** Aktarılan her şey `REF_` önekli bir klasör ya da katmanda durur ve kilitli sayılır. Skill'in ekleyeceği her şey ayrı katmanlara gider: `UR_Cevre`, `UR_Peyzaj`, `UR_Isik`, `UR_Yasam`, `UR_Kamera`. Bu ayrım kapsam kilidinin temelidir.
5. **Kuzeyi ve konumu ayarla.** Sahnenin kuzeyi kartla aynı olmalı; güneş hesabı buna dayanır.

## Otomatik kontrol

| Kontrol | Nasıl | Geçme koşulu |
|---|---|---|
| Birim ve ölçek | Bilinen üç ölçüyü sahnede ölç | Her biri referansla en fazla %0,5 fark |
| İnsan ölçeği | Kapı yüksekliği, kat yüksekliği, korkuluk yüksekliği | Kapı 2,0 ile 2,4 m; kat 2,7 ile 3,6 m; korkuluk 0,9 ile 1,2 m. Dışındaysa sor, düzeltme |
| Sayım | Blok, kat, pencere, kapı | Referansla aynı |
| Eksik parça | Referanstaki nesne listesi ile sahnedeki liste | Eksik yok; varsa adlarıyla listele |
| Üstten bindirme | Tam tepeden dik görüntü al, vaziyet planıyla `tools/overlay_check.py` | Puan 0,85 ve üstü; ayrıca bindirme görselini gözle kontrol et |
| Pivot ve eksen | Nesnelerin dönüş merkezi ve yönü | Sahne orijininden çok uzakta ya da ters dönmüş nesne yok |
| Ters yüzey | Normal yönü | Görünen ters yüzey yok |
| Çakışan ve kopya nesne | Aynı konumda aynı nesne; üst üste binen yüzey | Yok; kopyalar silinmez, gizlenir ve raporlanır |
| Zemine oturma | Yapının zemin kotu | Havada ya da gömülü değil |

Vaziyet planı yoksa üstten bindirme atlanır ve rapora yazılır. Üstten bindirmede plan ile görüntü aynı kadraja getirilmelidir: planın köşe noktalarını sahnede bul, kamerayı ona göre kur.

Kalan kontrolü kendin düzelt; düzeltme kilitli öğeye dokunuyorsa sadakat politikasındaki 1 cm kuralı geçerlidir.

## Referans kıyası

- Üstten bindirme görseli (`kiyas/01-ustten-bindirme.png`).
- Sayım tablosu: referans ve sahne yan yana.
- Müşterinin eski render'ı varsa aynı açıdan nötr, malzemesiz bir kare.

## Soru

Kıyasları göster ve sor: "Sahne referansla örtüşüyor mu?" (Evet / Hayır, şurası / Kısmen). Bu kapıda "gerçeklik seviyesi" değil doğruluk sorulur.

## Kayıt

- Kartta kapı durumu, tarih, kontrol noktası adı.
- Sayım tablosu ve bilinen ölçüler karta.
- Yapılan her teknik düzeltme varsayım defterine.
- Rapor: `raporlar/01-aktarim`.

## Sık hatalar

- Birim farkı (santimetre yerine milimetre ya da metre): her şey 10 ya da 100 kat hatalı çıkar; insan ölçeği kontrolü bunu yakalar.
- Aynı nesnenin iki kez aktarılması: titremenin ilk nedeni.
- Max'teki örneklerin (instance) tek tek ağlara dönüşmesi: sahneyi ağırlaştırır; aktarım ayarında örnekleri koru.
- Kuzeyin çizimde yukarı olduğunu varsaymak: vaziyet planındaki kuzey okunu oku.
