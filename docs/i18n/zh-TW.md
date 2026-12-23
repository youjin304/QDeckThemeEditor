# QDeck 主題編輯器

[简体中文](../../README.md) · [English](en.md) · [日本語](ja.md) · [한국어](ko.md) · [Deutsch](de.md) · [Français](fr.md) · [Español](es.md) · [Português (Brasil)](pt-BR.md) · [Italiano](it.md) · [Русский](ru.md) · [Türkçe](tr.md) · [Bahasa Indonesia](id.md) · [Tiếng Việt](vi.md) · [Polski](pl.md)

> 機器翻譯，請以簡體中文原文為準。


在右上角選擇界面語言。排版、控件和狀態圖標請使用 QDeck 5.37 及以上版本。

當前源碼版本爲 **主題編輯器 1.1.0**。[排版、圖標與狀態表情 v3](zh-TW/docs/Theme-v3.md) · [圖層主題製作與兼容指南](zh-TW/docs/Theme-v2.md) · 下載頁版本以 Release 標記爲準。

爲 [QDeck](https://github.com/youjin304/QDeck) 5.36.9 及更高版本製作主題。編輯器可獨立運行，支持 Windows x64。圖片僅在本機取色。

[下載編輯器](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeckThemeEditor.exe) · [下載六套模板](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeck-Themes-v1.zip) · [製作教程與圖標清單](zh-TW/docs/README.md) · [版本與校驗值](https://github.com/youjin304/QDeckThemeEditor/releases/latest)

![松林主題的淺色預覽](../preview.png)

## [愛音的聖誕節 · v3 演示模板](zh-TW/templates/anon-christmas/README.md)

下載標準版、呼吸版或純圖標版，導入後體驗卡片排版、角色圖標替換、狀態表情和雪花控制點。需使用支持 v3 的編輯器與主程序。示例爲非官方同人作品，角色美術不適用倉庫的 MIT 源碼許可。

## 製作第一個主題

1. 打開 QDeckThemeEditor.exe，點擊「從圖片取色」或選擇預設。
2. 切換淺色和深色預覽。可修改每種模式的 19 項顏色，替換 16 個位置的 PNG 圖標，設置彈窗、圓角、間距、標題和導航動效。
3. 填寫主題名稱，點擊「導出主題」，保存爲 .theme.json。編輯器關閉後，導出的文件可重新打開修改。
4. 在 QDeck 的「設置 → 主題與配色 → 導入主題」選擇該文件。分享時只需發送這個文件。

## 選一份模板

| [模板](../../templates) | 導航效果 |
|---|---|
| 我的主題 | 默認配色與靜態圖標 |
| 松林 | 呼吸 |
| 鳶尾 | 輕浮動 |
| 晚櫻、海灣、焦糖 | 靜態 |

主題格式 v1 至 v3 只包含數據。動態效果由 QDeck 播放，主題無法加載腳本或訪問硬件。關閉 QDeck 界面動效即可暫停。

## 從源碼運行

使用 Windows x64 和 Python 3.13，在倉庫根目錄運行以下命令。

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m unittest discover -s tests
python -m PyInstaller QDeckThemeEditor.spec
```

可執行文件生成在 `dist/QDeckThemeEditor.exe`。歡迎通過 Pull Request 分享模板，請附上淺深預覽、適用版本和素材授權說明。

## 許可證

項目源碼採用 [MIT](../../LICENSE)。測試圖標遵循 [Lucide 許可](../../data/icons/lucide/LICENSE.txt)。[第三方組件說明](zh-TW/THIRD_PARTY.md)。
