# QDeck tema düzenleyicisi

[简体中文](../../README.md) · [繁體中文](zh-TW.md) · [English](en.md) · [日本語](ja.md) · [한국어](ko.md) · [Deutsch](de.md) · [Français](fr.md) · [Español](es.md) · [Português (Brasil)](pt-BR.md) · [Italiano](it.md) · [Русский](ru.md) · [Bahasa Indonesia](id.md) · [Tiếng Việt](vi.md) · [Polski](pl.md)

> Makine çevirisi. Çince asıl metne bakın.


Sağ üst köşeden arayüz dilini seçin. Düzen, kontroller ve durum simgeleri için lütfen QDeck 5.37 ve üzerini kullanın.

Geçerli kaynak kodu sürümü: **Tema Düzenleyici 1.1.0**。[Tipografi, simgeler ve durum ifadeleri v3](tr/docs/Theme-v3.md) · [Katman Teması Oluşturma ve Uyumluluk Kılavuzu](tr/docs/Theme-v2.md) · İndirme sayfasındaki sürüm Sürüm işaretine tabidir.

için [QDeck](https://github.com/youjin304/QDeck) 5.36.9 sürümü ve üzeri için temalar oluşturun. Düzenleyici bağımsız olarak çalışır ve Windows x64'ü destekler. Resimler yalnızca yerel olarak renklendirilmiştir.

[Düzenleyiciyi indir](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeckThemeEditor.exe) · [Altı şablon kümesini indirin](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeck-Themes-v1.zip) · [Öğreticiler ve Simge Listeleri Oluşturma](tr/docs/README.md) · [Sürüm ve sağlama toplamı](https://github.com/youjin304/QDeckThemeEditor/releases/latest)

![Çam Ormanı temasının ışıklı önizlemesi](../preview.png)

## [Aiyin'in Noeli · v3 sunum şablonu](tr/templates/anon-christmas/README.md)

Standart sürümü, nefes alan sürümü veya saf simge sürümünü indirin ve ardından kart düzenini, karakter simgesi değiştirmeyi, durum ifadelerini ve kar tanesi kontrol noktalarını deneyimlemek için içe aktarın. v3'ü destekleyen bir editör ve ana program gereklidir. Örnekler resmi olmayan hayran çalışmalarıdır ve karakter çizimleri, veri havuzunun MIT kaynak kodu lisansı için geçerli değildir.

## İlk temanızı yapın

1. QDeckThemeEditor.exe'yi açın, "Görüntüden Renk Seç"e tıklayın veya bir ön ayar seçin.
2. Açık ve koyu önizlemeyi değiştirin. Her modun 19 rengini değiştirebilir, 16 konumdaki PNG simgelerini değiştirebilir ve açılır pencereleri, yuvarlatılmış köşeleri, aralıkları, başlıkları ve gezinme animasyonlarını ayarlayabilirsiniz.
3. Tema adını girin, "Temayı Dışa Aktar"a tıklayın ve .theme.json olarak kaydedin. Düzenleyici kapatıldıktan sonra dışa aktarılan dosya değişiklik için yeniden açılabilir.
4. QDeck'te "Ayarlar → Tema ve Renk → Temayı İçe Aktar" bölümünde dosyayı seçin. Paylaşırken bu dosyayı göndermeniz yeterli.

## Bir şablon seçin

| [Şablon](../../templates) | Gezinme efekti |
|---|---|
| benim konumum | Varsayılan renkler ve statik simgeler |
| çam ormanı | Nefes al |
| iris | hafifçe süzülmek |
| Akşam Sakura, Körfez, Karamel | statik |

v1'den v3'e kadar olan konu biçimleri yalnızca verileri içerir. Dinamik efektler QDeck tarafından oynatılır ve tema, komut dosyalarını yükleyemez veya donanıma erişemez. Duraklatmak için QDeck arayüzü animasyonunu kapatın.

## Kaynaktan çalıştır

Windows x64 ve Python 3.13 kullanarak, deponun kökünde aşağıdaki komutu çalıştırın.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m unittest discover -s tests
python -m PyInstaller QDeckThemeEditor.spec
```

Yürütülebilir dosya şurada oluşturulur: `dist/QDeckThemeEditor.exe`. Çekme İsteği aracılığıyla şablonları paylaşmaya hoş geldiniz. Lütfen yüzeysel ve karanlık bir ön izleme, geçerli sürüm ve materyal yetkilendirme talimatlarını ekleyin.

## lisans

Proje kaynak kodu kabul edildi [MIT](../../LICENSE). test simgesi takip et [Lucide Lisansı](../../data/icons/lucide/LICENSE.txt)。[Üçüncü taraf bileşen açıklaması](tr/THIRD_PARTY.md)。
