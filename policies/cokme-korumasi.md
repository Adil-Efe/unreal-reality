# Çökme koruması

Bir kapı değildir; tüm kapıların altında sürekli çalışır. Amaç: Unreal çöktüğünde iş kaybı olmasın, nerede kalındığı bilinsin ve aynı çökme tekrarlanmasın.

## 1. Önleme

- **Ağır işlemden önce ve sonra kaydet.** Ağır işlem: aktarım, toplu malzeme atama, toplu yerleştirme (bitki, nesne), ışık ya da gölge sistemini değiştirme, render, büyük dosya içeri alma. Değişen her şeyi (seviye ve varlıklar) kaydet; her kayıt günlüğe `kaydedildi` satırı olur. Denetimde yalnızca `UR_Denetim_<tarih>` kopyası kaydedilir.
- **Büyük işi parçala.** Çok sayıda nesne ya da doku tek seferde değil, küçük gruplar halinde işlenir. Başlangıç grup boyutu: 200 nesne ya da 20 doku; çökme olursa yarıya indir.
- **Kaynak durumunu kontrol et.** Ağır işlemden önce ekran kartı belleğinin ve sistem belleğinin dolmak üzere olmadığına bak; doluysa önce kullanılmayanları boşalt.
- **Disk alanına bak.** Kontrol noktasından ve uzun render'dan önce gereken yeri hesapla (render: `recipes/render.md`, "Süre tahmini"). Boş alan bunun iki katından azsa başlama, söyle; tam otomatikte özete yaz, başka işe geç.
- **Arka plan derlemesini bekle.** Gölgelendirici derlemesi ya da varlık işleme sürerken yeni ağır işe başlama.
- **Bilinen tetikleyicilerden kaçın.** İşe başlamadan `catalog/hata-katalogu.md` içindeki çökme kayıtlarına ve bu projenin günlüğündeki `coktu` satırlarına bak.

## 2. Kontrol noktası

Sahnenin bütün dosyaları (alt seviyeler ve ayrı nesne dosyaları dahil) ile son noktadan beri değişen varlık (malzeme, doku, ayar) dosyalarının proje dışındaki kopyasıdır. Yöntem projede sorulmaz. Her kapının sonunda, onaylanan her hava profilinden sonra ve mevcut sahneye ilk dokunuştan önce al.

**Ad:** `KN-<kapı no>-<kapı adı>[-<profil>]-<tarih>-<saat>`; mevcut sahnede ilk nokta `KN-00-denetim-oncesi-<tarih>-<saat>` (yalnızca sahne ve ayar dosyaları).

**Alma:**

1. Mevcut sahnenin ilk noktasında kaydedilmemiş değişikliği sor (`policies/sadakat.md`, "Mevcut sahne"). Sonra tümünü kaydet.
2. Dosyaları klasör yapısıyla `<proje>-kontrol-noktalari/<ad>/` içine kopyala (projenin yanına).
3. Girmeyenler: `<veri>` altındaki `render/`, `kiyas/`, `teslim/`; Unreal'in `Saved`, `Intermediate`, `DerivedDataCache` klasörleri.
4. Günlüğe `kontrol-noktasi` satırını, kartın "Kontrol noktası" hücresine sonuncunun adını yaz.
5. Kopyanın üzerinde çalışma: açık seviyenin karttaki `calisma_seviyesi` olduğunu doğrula.

**Dönüş:** son çaredir. Tek kararı defterden geri al (`policies/tam-otomatik.md`, "Dönüşte"); bozuk sahnede önce son kaydı dene.

1. Unreal'i kapat, şimdiki dosyaları kenara kopyala, noktadakileri koy. Sonradan değişmiş ama o noktada olmayan dosyayı, onu taşıyan en yeni önceki noktadan al. `<veri>` geri yüklenmez.
2. Aç, hafif taramayla doğrula.
3. Günlüğe `geri-yuklendi`, sonraki kapılara `yeniden-acildi`, ilgili defter satırlarına `geri-alindi` yaz.

**Arşiv:** kontrol noktası silinmez. Teslimde hepsini boyutuyla listele, arşive taşımayı öner.

## 3. İş günlüğü

`<veri>/is-gunlugu.md`.

- Her adım **başlamadan önce** `basladi` olarak yazılır: ne yapılacağı, hangi nesneler, hangi grup.
- Bitince aynı adım için `bitti` satırı eklenir.
- Günlük dosyası Unreal'den bağımsız olarak diske yazılır; Unreal çökse de kalır.

## 4. Algılama

Şunlardan biri olursa işi durdur, bölüm 5'e geç:

- Unreal bağlantısı kopar ve yeniden kurulamaz.
- Unreal bir işleme makul süreyi çok aşacak kadar yanıt vermez (başlangıç eşiği: hafif işlem 2 dakika, ağır işlem 15 dakika). Arka plan derlemesi sürerken bu süre işlemez; render'ın ölçütü bölüm 5'tedir.
- Unreal süreci kapanmıştır.
- Oturum başında günlükte karşılığı olmayan bir `basladi` vardır.

## 5. Kurtarma

### Önce ayırt et

Unreal süreci çalışıyor mu, bağlantı gerçek bir çağrıya cevap veriyor mu, `Saved/Crashes` içinde `basladi` saatinden yeni kayıt var mı?

| Durum | Ne yaparsın |
|---|---|
| Süreç canlı, cevap veriyor, yeni kayıt yok | `kesildi` yaz; çökme kaydı ve yöntem değişikliği yok |
| Süreç canlı, cevap yok | Derleme ya da yükleme olabilir: bekle, yeniden dene; ikinci bir Unreal açma. Bağlantı adımlarını denetle (`SKILL.md`, "Unreal ile çalışma"). Bölüm 4'teki 15 dakika dolarsa Unreal'i kullanıcıya kapattır, tam otomatikte yalnızca bu projenin sürecini sen kapat; sonra `coktu` yaz |
| Yeni kayıt var ya da süreç sen çalışırken kendiliğinden kapandı | `coktu` yaz |
| Oturum başında süreç de yeni kayıt da yok | `kesildi` yaz |

Çöktüyse çökme kaydını oku (projenin `Saved/Crashes` ve `Saved/Logs` klasörleri); tetikleyiciyi bulmaya çalış, bölüm 6'yı uygula. Unreal kapalıysa "Yeniden açma", sonra her durumda "Yarım adım" yürür.

### Yeniden açma

1. Unreal'i karttaki `unreal_projesi` ve `calisma_seviyesi` ile başlat, bağlantıyı aralıklı yokla. 15 dakikada kurulmazsa dur: kullanıcıdan açmasını iste, tam otomatikte dönüş özetini tamamla.
2. Kaydedilmemiş değişiklikleri geri yükleme teklifini **kabul etme**; yarım işlemin kalıntısı sahneyi bozabilir. Pencerenin nasıl geçileceği denenmedi; Unreal'i kullanıcı açacaksa reddetmesini söyle. Çökme, sahnenin değişmediği bir inceleme adımında olduysa kararı kullanıcı verir (tam otomatikte yine kabul etme).
3. Doğru seviyenin açıldığını doğrula, sahneyi hafif taramadan geçir; bozuksa son kontrol noktasına dön.

### Yarım adım

1. Unreal yeniden açıldıysa son `kaydedildi` satırından sonraki bütün `bitti` adımlarını sahnede doğrula; olmayanı yeniden yap.
2. Yarım adımın eklediği nesneleri say, yalnızca eksik kalanı yap. Sonra günlükten kalınan adıma dön.

### Render donması

İlerlemeyi (yeni kare dosyası ya da kuyruk durumu) arka plan göreviyle, aralıklı yokla. Tahmini kare süresinin üç katı, en az 20 dakika boyunca ilerleme yoksa ve arka plan derlemesi sürmüyorsa render asılıdır. Durdur; kaldığı kareden, son kareyi yeniden alarak sürdür (`gates/13-render.md`, kural 8). Unreal cevap vermiyorsa tabloya dön. Asılma bölüm 6'daki sayaca işler.

## 6. Tekrar deneme

Çöken adımı **aynı şekilde tekrarlama.**

| Deneme | Yaklaşım |
|---|---|
| 1. çökmeden sonra | Aynı iş, yarı boyutta gruplarla |
| 2. çökmeden sonra | Farklı yöntem (örneğin toplu işlem yerine tek tek, farklı içeri alma yolu, ilgili özelliği geçici kapatma) |
| 3. çökmeden sonra | Adımı durdur, kullanıcıya bildir; tam otomatikte `insan-gozu-gerekli` işaretle ve bağımsız işlere geç |

Grup küçültülse de sayaç aynı adıma işler. Bir çalışmada toplam 5 çökme olursa tamamen dur ve bildir; tam otomatikte dönüş özetini tamamla.

## 7. Kayıt

Her çökme `catalog/hata-katalogu.md` dosyasına, tam otomatikte iç raporun "Skill için öneriler" bölümüne yazılır: tarih, Unreal sürümü, hangi adım, tetikleyici (biliniyorsa), işe yarayan çözüm. Aynı tetikleyici ikinci kez görülürse bu politikanın "bilinen tetikleyiciler" kontrolü onu yakalar.

Raporda çökmeler ayrı bir satırda bildirilir: kaç kez, hangi adımda, nasıl aşıldı.
