# QDeck 主题编辑器

[繁體中文](i18n/zh-TW/docs/README.md) · [English](i18n/en/docs/README.md) · [日本語](i18n/ja/docs/README.md) · [한국어](i18n/ko/docs/README.md) · [Deutsch](i18n/de/docs/README.md) · [Français](i18n/fr/docs/README.md) · [Español](i18n/es/docs/README.md) · [Português (Brasil)](i18n/pt-BR/docs/README.md) · [Italiano](i18n/it/docs/README.md) · [Русский](i18n/ru/docs/README.md) · [Türkçe](i18n/tr/docs/README.md) · [Bahasa Indonesia](i18n/id/docs/README.md) · [Tiếng Việt](i18n/vi/docs/README.md) · [Polski](i18n/pl/docs/README.md)

适用于 QDeck 5.36.9 及以上版本的主题格式 v1。编辑器独立运行，制作完成后可关闭。

![主题编辑器](preview.png)

## 第一次制作

1. 运行 QDeckThemeEditor.exe，选择「从图片取色」或点击一套预设。可用 PNG、JPG、BMP，最多 3200 万像素。图片仅在本机取色，原图不会写入主题。
2. 切换浅色与深色预览。选择主色会重新生成两套配色，建议先定主色，再单独调色。调整间距、标题、圆角和动态效果时，两种模式一起更新。
3. 「图标与弹窗」可以替换单个 PNG，调整弹窗背景、边框和圆角。「完成」返回编辑器。重置会清除草稿中的所有替换，请先导出要保留的版本。
4. 改名后点击「导出主题」，保存为 .theme.json。在 QDeck 的设置 → 主题与配色 → 导入主题中打开。将来可在编辑器中重新导入该文件继续修改。关闭编辑器前请导出，草稿不会自动保存。
5. 点击 QDeck 顶部的浅深切换可以查看同一作品的两个版本。选择内置浅色、深色或跟随系统可以退出主题。导入时如果出现同名替换或低对比度提示，请先检查预览。

## 示例和分享

「我的主题」是基础模板。「松林」使用呼吸，「鸢尾」使用轻浮动，其余预设为静态。发布作品时建议附上浅深两张截图、适用版本、动态效果说明、作者、素材来源和许可。请只分享你有权使用的图标。用户只需要主题 JSON 文件。

## 制作接口 v1

UTF-8 JSON 文件上限 256 KiB。必填字段为 version（整数 1）、name（1 到 24 个可打印字符）、light、dark、style 和 icons。未知字段或脚本不会被加载。可直接使用[基础模板](../templates/我的主题.theme.json)。

style 中 corners、density、type、popup 的数字 0、1、2 对应各自从小到大的三个档位。motion 用 0 表示静态，1 表示选中的导航图标呼吸，2 表示轻浮动。动画每 50 毫秒更新一次，约 3.2 秒一个周期。收进托盘或关闭界面动效会暂停。主题不支持脚本、视频和外部资源引用。

浅色和深色各包含下面的颜色，格式为 #RRGGBB。弹窗指 QDeck 自绘弹窗与提示条，Windows 系统窗口由系统管理。

| 字段 | 用途 |
|---|---|
| popup_bg | 弹窗背景 |
| popup_line | 弹窗边框 |
| bg | 页面 |
| card | 卡片 |
| soft | 控件 |
| line | 分隔线 |
| text | 正文 |
| muted | 辅助文字 |
| accent | 强调色 |
| on_accent | 按钮文字 |
| selection | 选中背景 |
| warning | 警告 |
| cpu | CPU 曲线 |
| gpu | GPU 与显存 |
| ram | 物理内存 |
| pagefile | 虚拟内存 |
| ram_track | 内存底槽 |
| pagefile_track | 虚拟底槽 |
| gpu_track | 显存底槽 |

## 可选按钮图标

icons 可以是空对象。下列每项都可以独立替换，未指定的图标使用默认样式。建议使用带透明背景的正方形 PNG，宽高不能超过 4096 像素。图标按比例缩放居中，导出为 48 × 48、逐行 RGBA8888 原始像素的 Base64 字符串。浅深共用图标，建议检查两种背景下的辨识度。

| 字段 | 位置 |
|---|---|
| layout-dashboard | 概览 |
| fan | 风扇 |
| keyboard | 外设 |
| chart-no-axes-combined | 历史 |
| settings | 设置 |
| circle-question-mark | 说明 |
| search | 搜索 |
| sun | 切换到浅色 |
| moon | 切换到深色 |
| fullscreen | 全屏 |
| compact | 小窗 |
| model | 设备详情 |
| ec | EC 诊断 |
| disclosure | 风扇方案 |
| touchpad | 触摸板 |
| camera | 摄像头 |

## 独立构建

在 Windows x64 使用 Python 3.13、PySide6 和 PyInstaller 6。运行以下命令。

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m PyInstaller QDeckThemeEditor.spec
```

生成的 dist/QDeckThemeEditor.exe 可以单独运行。源代码遵循随附的 MIT 许可。分发成品时请同时留意 Qt、PySide6 和其他第三方组件的许可。
