# QDeck 主題編輯器

[简体中文](../../../README.md) · [English](../../en/docs/README.md) · [日本語](../../ja/docs/README.md) · [한국어](../../ko/docs/README.md) · [Deutsch](../../de/docs/README.md) · [Français](../../fr/docs/README.md) · [Español](../../es/docs/README.md) · [Português (Brasil)](../../pt-BR/docs/README.md) · [Italiano](../../it/docs/README.md) · [Русский](../../ru/docs/README.md) · [Türkçe](../../tr/docs/README.md) · [Bahasa Indonesia](../../id/docs/README.md) · [Tiếng Việt](../../vi/docs/README.md) · [Polski](../../pl/docs/README.md)

> 機器翻譯，請以簡體中文原文為準。

適用於 QDeck 5.36.9 及以上版本的主題格式 v1。編輯器獨立運行，製作完成後可關閉。

![主題編輯器](../../../preview.png)

## 第一次製作

1. 運行 QDeckThemeEditor.exe，選擇「從圖片取色」或點擊一套預設。可用 PNG、JPG、BMP，最多 3200 萬像素。圖片僅在本機取色，原圖不會寫入主題。
2. 切換淺色與深色預覽。選擇主色會重新生成兩套配色，建議先定主色，再單獨調色。調整間距、標題、圓角和動態效果時，兩種模式一起更新。
3. 「圖標與彈窗」可以替換單個 PNG，調整彈窗背景、邊框和圓角。「完成」返回編輯器。重置會清除草稿中的所有替換，請先導出要保留的版本。
4. 改名後點擊「導出主題」，保存爲 .theme.json。在 QDeck 的設置 → 主題與配色 → 導入主題中打開。將來可在編輯器中重新導入該文件繼續修改。關閉編輯器前請導出，草稿不會自動保存。
5. 點擊 QDeck 頂部的淺深切換可以查看同一作品的兩個版本。選擇內置淺色、深色或跟隨系統可以退出主題。導入時如果出現同名替換或低對比度提示，請先檢查預覽。

## 示例和分享

「我的主題」是基礎模板。「松林」使用呼吸，「鳶尾」使用輕浮動，其餘預設爲靜態。發佈作品時建議附上淺深兩張截圖、適用版本、動態效果說明、作者、素材來源和許可。請只分享你有權使用的圖標。用戶只需要主題 JSON 文件。

## 製作接口 v1

UTF-8 JSON 文件上限 256 KiB。必填字段爲 version（整數 1）、name（1 到 24 個可打印字符）、light、dark、style 和 icons。未知字段或腳本不會被加載。可直接使用[基礎模板](../../../../templates/我的主题.theme.json)。

style 中 corners、density、type、popup 的數字 0、1、2 對應各自從小到大的三個檔位。motion 用 0 表示靜態，1 表示選中的導航圖標呼吸，2 表示輕浮動。動畫每 50 毫秒更新一次，約 3.2 秒一個週期。收進托盤或關閉界面動效會暫停。主題不支持腳本、視頻和外部資源引用。

淺色和深色各包含下面的顏色，格式爲 #RRGGBB。彈窗指 QDeck 自繪彈窗與提示條，Windows 系統窗口由系統管理。

| 字段 | 用途 |
|---|---|
| popup_bg | 彈窗背景 |
| popup_line | 彈窗邊框 |
| bg | 頁面 |
| card | 卡片 |
| soft | 控件 |
| line | 分隔線 |
| text | 正文 |
| muted | 輔助文字 |
| accent | 強調色 |
| on_accent | 按鈕文字 |
| selection | 選中背景 |
| warning | 警告 |
| cpu | CPU 曲線 |
| gpu | GPU 與顯存 |
| ram | 物理內存 |
| pagefile | 虛擬內存 |
| ram_track | 內存底槽 |
| pagefile_track | 虛擬底槽 |
| gpu_track | 顯存底槽 |

## 可選按鈕圖標

icons 可以是空對象。下列每項都可以獨立替換，未指定的圖標使用默認樣式。建議使用帶透明背景的正方形 PNG，寬高不能超過 4096 像素。圖標按比例縮放居中，導出爲 48 × 48、逐行 RGBA8888 原始像素的 Base64 字符串。淺深共用圖標，建議檢查兩種背景下的辨識度。

| 字段 | 位置 |
|---|---|
| layout-dashboard | 概覽 |
| fan | 風扇 |
| keyboard | 外設 |
| chart-no-axes-combined | 歷史 |
| settings | 設置 |
| circle-question-mark | 說明 |
| search | 搜索 |
| sun | 切換到淺色 |
| moon | 切換到深色 |
| fullscreen | 全屏 |
| compact | 小窗 |
| model | 設備詳情 |
| ec | EC 診斷 |
| disclosure | 風扇方案 |
| touchpad | 觸摸板 |
| camera | 攝像頭 |

## 獨立構建

在 Windows x64 使用 Python 3.13、PySide6 和 PyInstaller 6。運行以下命令。

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m PyInstaller QDeckThemeEditor.spec
```

生成的 dist/QDeckThemeEditor.exe 可以單獨運行。源代碼遵循隨附的 MIT 許可。分發成品時請同時留意 Qt、PySide6 和其他第三方組件的許可。
