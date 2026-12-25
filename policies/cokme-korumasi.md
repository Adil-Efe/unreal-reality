# Çökme koruması

Bir kapı değildir; tüm kapıların altında sürekli çalışır. Amaç: Unreal çöktüğünde iş kaybı olmasın, nerede kalındığı bilinsin ve aynı çökme tekrarlanmasın.

## 1. Önleme

- **Ağır işlemden önce kaydet.** Ağır işlem: aktarım, toplu malzeme atama, toplu yerleştirme (bitki, nesne), ışık ya da gölge sistemini değiştirme, render, büyük dosya içeri alma.
- **Büyük işi parçala.** Çok sayıda nesne ya da doku tek seferde değil, küçük gruplar halinde işlenir. Başlangıç grup boyutu: 200 nesne ya da 20 doku; çökme olursa yarıya indir.
- **Kaynak durumunu kontrol et.** Ağır işlemden önce ekran kartı belleğinin ve sistem belleğinin dolmak üzere olmadığına bak; doluysa önce kullanılmayanları boşalt.
- **Arka plan derlemesini bekle.** Gölgelendirici derlemesi ya da varlık işleme sürerken yeni ağır işe başlama.
- **Bilinen tetikleyicilerden kaçın.** İşe başlamadan `catalog/hata-katalogu.md` içindeki çökme kayıtlarına bak.

## 2. Kontrol noktası

- Her kapı geçildiğinde adlandırılmış bir kontrol noktası al: `KN-<kapı no>-<kapı adı>-<tarih>`.
- Kartın kapı tablosundaki "kontrol noktası" sütununa ve iş günlüğüne `kontrol-noktasi` olarak yaz.
- Kontrol noktasının nasıl alınacağı (sürüm denetimi, seviyenin adlandırılmış kopyası ya da proje kopyası) projede ilk kapıdan önce kullanıcıya bir kez sorulur ve karta yazılır.
- Kontrol noktası silinmez.

## 3. İş günlüğü

`<proje>/unreal-reality/is-gunlugu.md`.

- Her adım **başlamadan önce** `basladi` olarak yazılır: ne yapılacağı, hangi nesneler, hangi grup.
- Bitince aynı adım için `bitti` satırı eklenir.
- Günlük dosyası Unreal'den bağımsız olarak diske yazılır; Unreal çökse de kalır.

## 4. Algılama

Şunlardan biri olursa çökme say:

- Unreal bağlantısı kopar ve yeniden kurulamaz.
- Unreal bir işleme makul süreyi çok aşacak kadar yanıt vermez (başlangıç eşiği: hafif işlem 2 dakika, ağır işlem 15 dakika, render hariç).
- Unreal süreci kapanmıştır.

Oturum başında da kontrol et: günlükteki son satır `basladi` ise ve karşılığı `bitti` yoksa, önceki oturum o adımda çökmüş olabilir.

## 5. Kurtarma

1. Günlüğe o adım için `coktu` yaz.
2. Çökme kaydını oku (projenin `Saved/Crashes` ve `Saved/Logs` klasörleri); tetikleyiciyi bulmaya çalış.
3. Unreal'i yeniden aç. Kendin açamıyorsan kullanıcıdan iste; tam otomatikte açamıyorsan dur ve dönüş özetini yaz.
4. Kaydedilmemiş değişiklikleri geri yükleme teklifini **kabul etme**; son kayıttan ya da son kontrol noktasından devam et. Yarım kalmış bir işlemin kalıntısı sahneyi bozabilir.
5. Açılan sahneyi hafif taramayla doğrula: son `bitti` satırındaki iş gerçekten sahnede mi?
6. Günlükten kalınan adıma dön.

## 6. Tekrar deneme

Çöken adımı **aynı şekilde tekrarlama.**

| Deneme | Yaklaşım |
|---|---|
| 1. çökmeden sonra | Aynı iş, yarı boyutta gruplarla |
| 2. çökmeden sonra | Farklı yöntem (örneğin toplu işlem yerine tek tek, farklı içeri alma yolu, ilgili özelliği geçici kapatma) |
| 3. çökmeden sonra | Adımı durdur, kullanıcıya bildir; tam otomatikte `insan-gozu-gerekli` işaretle ve bağımsız işlere geç |

## 7. Kayıt

Her çökme `catalog/hata-katalogu.md` dosyasına yazılır: tarih, Unreal sürümü, hangi adım, tetikleyici (biliniyorsa), işe yarayan çözüm. Aynı tetikleyici ikinci kez görülürse bu politikanın "bilinen tetikleyiciler" kontrolü onu yakalar.

Raporda çökmeler ayrı bir satırda bildirilir: kaç kez, hangi adımda, nasıl aşıldı.
