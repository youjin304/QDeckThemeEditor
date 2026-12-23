# QDeck 主题编辑器

简体中文 · [繁體中文](docs/i18n/zh-TW.md) · [English](docs/i18n/en.md) · [日本語](docs/i18n/ja.md) · [한국어](docs/i18n/ko.md) · [Deutsch](docs/i18n/de.md) · [Français](docs/i18n/fr.md) · [Español](docs/i18n/es.md) · [Português (Brasil)](docs/i18n/pt-BR.md) · [Italiano](docs/i18n/it.md) · [Русский](docs/i18n/ru.md) · [Türkçe](docs/i18n/tr.md) · [Bahasa Indonesia](docs/i18n/id.md) · [Tiếng Việt](docs/i18n/vi.md) · [Polski](docs/i18n/pl.md)

在右上角选择界面语言。排版、控件和状态图标请使用 QDeck 5.37 及以上版本。

当前源码版本为 **主题编辑器 1.1.0**。[排版、图标与状态表情 v3](docs/Theme-v3.md) · [图层主题制作与兼容指南](docs/Theme-v2.md) · 下载页版本以 Release 标记为准。

为 [QDeck](https://github.com/youjin304/QDeck) 5.36.9 及更高版本制作主题。编辑器可独立运行，支持 Windows x64。图片仅在本机取色。

[下载编辑器](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeckThemeEditor.exe) · [下载六套模板](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeck-Themes-v1.zip) · [制作教程与图标清单](docs/README.md) · [版本与校验值](https://github.com/youjin304/QDeckThemeEditor/releases/latest)

![松林主题的浅色预览](docs/preview.png)

## [爱音的圣诞节 · v3 演示模板](templates/anon-christmas/)

下载标准版、呼吸版或纯图标版，导入后体验卡片排版、角色图标替换、状态表情和雪花控制点。需使用支持 v3 的编辑器与主程序。示例为非官方同人作品，角色美术不适用仓库的 MIT 源码许可。

## 制作第一个主题

1. 打开 QDeckThemeEditor.exe，点击「从图片取色」或选择预设。
2. 切换浅色和深色预览。可修改每种模式的 19 项颜色，替换 16 个位置的 PNG 图标，设置弹窗、圆角、间距、标题和导航动效。
3. 填写主题名称，点击「导出主题」，保存为 .theme.json。编辑器关闭后，导出的文件可重新打开修改。
4. 在 QDeck 的「设置 → 主题与配色 → 导入主题」选择该文件。分享时只需发送这个文件。

## 选一份模板

| [模板](templates/) | 导航效果 |
|---|---|
| 我的主题 | 默认配色与静态图标 |
| 松林 | 呼吸 |
| 鸢尾 | 轻浮动 |
| 晚樱、海湾、焦糖 | 静态 |

主题格式 v1 至 v3 只包含数据。动态效果由 QDeck 播放，主题无法加载脚本或访问硬件。关闭 QDeck 界面动效即可暂停。

## 从源码运行

使用 Windows x64 和 Python 3.13，在仓库根目录运行以下命令。

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m unittest discover -s tests
python -m PyInstaller QDeckThemeEditor.spec
```

可执行文件生成在 `dist/QDeckThemeEditor.exe`。欢迎通过 Pull Request 分享模板，请附上浅深预览、适用版本和素材授权说明。

## 许可证

项目源码采用 [MIT](LICENSE)。测试图标遵循 [Lucide 许可](data/icons/lucide/LICENSE.txt)。[第三方组件说明](THIRD_PARTY.md)。
