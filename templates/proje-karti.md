# Proje kartı

Bu dosya projenin tek doğruluk kaynağıdır. Skill her oturumda önce burayı okur; burada cevabı olan hiçbir şeyi yeniden sormaz. Boş alan `-`, ertelenen alan `bekliyor` olarak yazılır; ikisi de o bilgiyi isteyen ilk kapıda sorulur.

Oluşturulma: {{TARIH}}

## Kimlik

- proje_adi: -
- proje_kodu: -
- musteri: -
- sehir: -
- konum: -
- kuzey: -
- ana_cephe: -
- unreal_projesi: {{PROJE_YOLU}}
- unreal_surumu: -
- calisma_seviyesi: -
- skill_surumu: {{SKILL_SURUMU}}

<!--
proje_kodu: skill'in ortak tablolarında (depo, katalog) proje adı yerine geçen kısa iç kod.
kuzey: sahnenin +X ekseninden gerçek kuzeye açı (derece) ve kaynağı; açı Kapı 1'de ölçülüp yazılır.
ana_cephe: blok ve kuzeyden saat yönünde derece; örnek "A blok, 200".
calisma_seviyesi: üzerinde çalışılan seviyenin içerik yolu. Kontrol noktası kopyası buraya yazılmaz.
-->

## Niyet

- yollar: -
- derinlik: -
- ciktilar: -
- ayar: -
- calisma_bicimi: -
- render_yolu: -

<!--
yollar: A, B, E, C, D · derinlik: hizli | dengeli | tam
ciktilar: duragan-kare, film, sunum-modu, dijital-ikiz (birden çok olabilir)
ayar: gercekci | sunum | ikisi · calisma_bicimi: adim-adim | kapi-onayli | tam-otomatik
render_yolu: path-tracer | lumen | karsilastir
-->

## Envanter

- model_kaynagi: -
- referans_durumu: -

<!--
model_kaynagi: max | cizimden | tariften | mevcut-sahne
referans_durumu: dosya-var | sahne-referans | tarif-referans (yalnızca neyle kıyaslanacağını söyler)
-->

| Tür | Yol | Not |
|---|---|---|

Sayım ve bilinen ölçüler:

| Ne | Referansta | Sahnede | Kaynak |
|---|---|---|---|

## Referans

- kaynak: -

| Referans | Tür | Çözümleme (ışık, ton, kamera) | Bağlandığı profil ya da reçete |
|---|---|---|---|

## Hava profilleri

- mevsim: -

| Profil | Ayar | Mevsim | Güneş (tarih, saat) | Cephe uyumu | Işık durumu | Durum |
|---|---|---|---|---|---|---|

<!-- Işık durumu: kayıtlı ön ayarın adı, örnek UR_Isik_P01. Durum: kapı durumlarından biri ya da isik-bekliyor (gökyüzü hazır, lambalar Kapı 8'de yanacak). -->

## İçerik

- eskitme: -
- peyzaj: -
- yasam_izleri: -
- yapay_isik: -

## Teslim

- teslim_olcusu: -
- film: -
- sure_siniri: -
- musteri_donanimi: -
- rapor_bicimi: -
- manipulasyon: -
- dis_servis_izni: -

<!--
teslim_olcusu: uzun kenar ve oranlar; örnek "3840; yatay 16:9, dikey 4:5"
film: süre ve kare hızı; örnek "45 sn, 25 kare" · sure_siniri: saat ve bitiş anı ya da yok; örnek "10 saat, 2026-12-27 08:00'e kadar"
manipulasyon: evet | yalnizca-renk-ton | hayir | - (render yoksa)
dis_servis_izni: hepsi | adobe | hayir (alan boşsa hiçbir görsel yüklenmez, sorulur)
-->

## İşler

Kart her zaman etkin işi anlatır. Yeni iş açılınca kartın o günkü hali `kart-is-<no>.md` olarak saklanır.

| İş no | Tarih | Teslim klasörü |
|---|---|---|

## Kapılar

Durum: `bekliyor`, `suruyor`, `gecti`, `kismen`, `denetlendi`, `atlandi` (nedeni notta), `insan-gozu-gerekli`, `yeniden-acildi`.

| # | Kapı | Durum | Tarih | Kontrol noktası | Not |
|---|---|---|---|---|---|
| 1 | Aktarım | bekliyor | | | |
| 2 | Envanter | bekliyor | | | |
| 3 | Çevre ve bağlam | bekliyor | | | |
| 4 | Malzeme | bekliyor | | | |
| 5 | Eskitme | bekliyor | | | |
| 6 | Peyzaj | bekliyor | | | |
| 7 | Doğal ışık ve atmosfer | bekliyor | | | |
| 8 | Yapay ışıklandırma | bekliyor | | | |
| 9 | Yaşam izleri | bekliyor | | | |
| 10 | Kamera | bekliyor | | | |
| 11 | Teknik sağlık | bekliyor | | | |
| 12 | Performans | bekliyor | | | |
| 13 | Render | bekliyor | | | |
| 14 | Son işlem | bekliyor | | | |
| 15 | Teslim | bekliyor | | | |

## Kameralar

Durum: `kiyas` (KK1 ile KK5; yeri proje boyunca değişmez), `taslak` (kadraj seçmek için), `kilitli` (Kapı 10'da onaylandı).

| Kod | Reçete | Format | Odak | Yükseklik | Konum | Işıklar | Durum |
|---|---|---|---|---|---|---|---|

<!-- Işıklar: bu kameranın hangi hava profillerinde isteneceği; örnek "P01, P05". Çekim listesi bu sütundan çıkar. -->

## Kapılarda verilen "hayır" ve "kısmen" cevapları

| Tarih | Kapı | Cevap | Gerekçe | Ne yapıldı |
|---|---|---|---|---|

## Render kayıtları

Durum: `onaylandi`, `goz-onayi-bekliyor`, `insan-gozu-gerekli`, `taslak`, `eskidi`.

| Tarih | Kamera | Profil | Yol | Ayar şablonu | Süre | Ölçüm sonucu | Klasör | Durum |
|---|---|---|---|---|---|---|---|---|

## Manipülasyon kayıtları

| Tarih | Kare | Basamak | Araç | Neden | Hangi kapıya iş olarak döndü | Maske | Puan |
|---|---|---|---|---|---|---|---|
