# QDeck tema düzenleyicisi

[简体中文](../../../README.md) · [繁體中文](../../zh-TW/docs/README.md) · [English](../../en/docs/README.md) · [日本語](../../ja/docs/README.md) · [한국어](../../ko/docs/README.md) · [Deutsch](../../de/docs/README.md) · [Français](../../fr/docs/README.md) · [Español](../../es/docs/README.md) · [Português (Brasil)](../../pt-BR/docs/README.md) · [Italiano](../../it/docs/README.md) · [Русский](../../ru/docs/README.md) · [Bahasa Indonesia](../../id/docs/README.md) · [Tiếng Việt](../../vi/docs/README.md) · [Polski](../../pl/docs/README.md)

> Makine çevirisi. Çince asıl metne bakın.

QDeck 5.36.9 ve üzeri için tema formatı v1. Editör bağımsız olarak çalışır ve tamamlandıktan sonra kapatılabilir.

![tema editörü](../../../preview.png)

## İlk kez yapılıyor

1. QDeckThemeEditor.exe'yi çalıştırın ve "Görüntüden Renk Al" seçeneğini seçin veya bir dizi ön ayara tıklayın. 32 milyon piksele kadar PNG, JPG, BMP formatlarında mevcuttur. Resim yalnızca yerel olarak renklendirilir ve orijinal resim temaya yazılmaz.
2. Açık ve koyu önizlemeyi değiştirin. Ana rengin seçilmesi iki grup renk eşleşmesini yeniden oluşturacaktır. Önce ana renge karar verilmesi, ardından renklerin ayrı ayrı ayarlanması önerilir. Aralığı, başlıkları, yuvarlatılmış köşeleri ve dinamik efektleri ayarladığınızda her iki mod da birlikte güncellenir.
3. "Simge ve Açılır Pencere" tek bir PNG'nin yerini alabilir ve açılır pencerenin arka planını, kenarlığını ve yuvarlatılmış köşelerini ayarlayabilir. "Bitti" düzenleyiciye geri döner. Sıfırlama, taslaktaki tüm değişiklikleri temizleyecektir; lütfen önce saklamak istediğiniz sürümü dışa aktarın.
4. Adı değiştirdikten sonra "Temayı Dışa Aktar"a tıklayın ve .theme.json olarak kaydedin. QDeck'in Ayarlar → Tema ve Renk Eşleştirme → Temayı İçe Aktar bölümünde açın. Değişikliklere devam etmek için dosya gelecekte editöre yeniden aktarılabilir. Lütfen düzenleyiciyi kapatmadan önce dışa aktarın; taslak otomatik olarak kaydedilmeyecektir.
5. Aynı çalışmanın iki versiyonunu görüntülemek için QDeck'in üst kısmındaki açıktan karanlığa geçişine tıklayın. Temadan çıkmak için yerleşik açık rengi, koyu rengi seçin veya sistemi takip edin. İçe aktarma sırasında aynı adın değiştirilmesi veya düşük kontrastlı bir istem görüntülenirse lütfen önce önizlemeyi kontrol edin.

## Örnekler ve paylaşım

"Temam" temel şablondur. "Çam Ormanı" nefes almayı kullanır, "İris" hafif süzülmeyi kullanır ve geri kalanı varsayılan olarak statiktir. Çalışmanızı yayınlarken sığ ve koyu olmak üzere iki ekran görüntüsü, uygulanabilir versiyonlar, dinamik efekt açıklaması, yazar, materyal kaynağı ve lisans eklemeniz önerilir. Lütfen yalnızca kullanma izniniz olan simgeleri paylaşın. Kullanıcıların yalnızca tema JSON dosyasına ihtiyacı vardır.

## Arayüz v1 yapma

UTF-8 JSON dosya sınırı 256 KiB'dir. Gerekli alanlar sürüm (tamsayı 1), ad (1 ila 24 yazdırılabilir karakter), açık, koyu, stil ve simgelerdir. Bilinmeyen alanlar veya komut dosyaları yüklenmeyecek. Doğrudan kullanılabilir[Temel şablon](../../../../templates/我的主题.theme.json)。

Köşelerdeki 0, 1 ve 2 sayıları, yoğunluk, tür ve açılır pencere, küçükten büyüğe üç vitese karşılık gelir. Hareket, statiği temsil etmek için 0'ı, seçilen gezinme simgesinin nefes almasını temsil etmek için 1'i ve ışık süzülmesini temsil etmek için 2'yi kullanır. Animasyon, yaklaşık 3,2 saniyelik bir döngüyle her 50 milisaniyede bir güncellenir. Tepsi geri çekildiğinde veya arayüz kapatıldığında animasyon duraklatılacaktır. Tema; komut dosyalarını, videoları ve harici kaynak referanslarını desteklemez.

Açık ve koyu renklerin her biri aşağıdaki renkleri #RRGGBB formatında içerir. Açılır pencereler, QDeck'in kendi kendine çizilen açılır pencerelerini ve bilgi çubuklarını ifade eder. Windows sistem pencereleri sistem tarafından yönetilir.

| Alan | Amaç |
|---|---|
| popup_bg | Açılır arka plan |
| popup_line | Açılır pencere kenarlığı |
| bg | Sayfa |
| card | kart |
| soft | Kontrol |
| line | bölücü |
| text | Metin |
| muted | Yardımcı metin |
| accent | vurgu rengi |
| on_accent | düğme metni |
| selection | Arka planı seçin |
| warning | uyarı |
| cpu | CPU eğrisi |
| gpu | GPU ve video belleği |
| ram | fiziksel hafıza |
| pagefile | sanal bellek |
| ram_track | Bellek alt yuvası |
| pagefile_track | sanal çukur |
| gpu_track | Bellek alt yuvası |

## İsteğe bağlı düğme simgesi

simgeler boş bir nesne olabilir. Aşağıdaki öğelerin her biri bağımsız olarak değiştirilebilir. Belirtilmemiş simgeler varsayılan stili kullanır. Şeffaf arka plana ve maksimum 4096 piksel genişlik ve yüksekliğe sahip kare PNG kullanılması önerilir. Simge ölçeklendirilir, ortalanır ve 48 × 48, satır satır Base64 RGBA8888 ham piksel dizisi olarak dışa aktarılır. Açık ve koyu paylaşılan simgeler, her iki arka planda da görünürlüğün kontrol edilmesi önerilir.

| Alan | konum |
|---|---|
| layout-dashboard | Genel Bakış |
| fan | hayran |
| keyboard | çevre birimleri |
| chart-no-axes-combined | tarih |
| settings | ayarlar |
| circle-question-mark | Açıklama |
| search | Ara |
| sun | açık renge geç |
| moon | karanlığa geç |
| fullscreen | tam ekran |
| compact | küçük pencere |
| model | Cihaz ayrıntıları |
| ec | EC tanısı |
| disclosure | Fan çözümü |
| touchpad | dokunmatik yüzey |
| camera | kamera |

## Bağımsız yapı

Windows x64'te Python 3.13, PySide6 ve PyInstaller 6'yı kullanma. Aşağıdaki komutu çalıştırın.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m PyInstaller QDeckThemeEditor.spec
```

Oluşturulan dist/QDeckThemeEditor.exe bağımsız olarak çalıştırılabilir. Kaynak kodu, beraberindeki MIT lisansı kapsamında lisanslanmıştır. Bitmiş ürünü dağıtırken lütfen Qt, PySide6 ve diğer üçüncü taraf bileşenlerine ilişkin lisanslara da dikkat edin.
