# QDeckテーマエディター

[简体中文](../../README.md) · [繁體中文](zh-TW.md) · [English](en.md) · [한국어](ko.md) · [Deutsch](de.md) · [Français](fr.md) · [Español](es.md) · [Português (Brasil)](pt-BR.md) · [Italiano](it.md) · [Русский](ru.md) · [Türkçe](tr.md) · [Bahasa Indonesia](id.md) · [Tiếng Việt](vi.md) · [Polski](pl.md)

> 機械翻訳です。詳細は中国語の原文をご確認ください。


右上隅でインターフェース言語を選択します。レイアウト、コントロール、ステータスアイコンには QDeck 5.37 以降を使用してください。

現在のソースコードのバージョンは、 **テーマエディター 1.1.0**。[タイポグラフィ、アイコン、ステータス絵文字 v3](ja/docs/Theme-v3.md) · [レイヤーテーマの作成と互換性ガイド](ja/docs/Theme-v2.md) ・ダウンロードページに記載されているバージョンにはリリースマークが付いております。

のために [QDeck](https://github.com/youjin304/QDeck) バージョン 5.36.9 以降のテーマを作成します。エディターはスタンドアロンで実行され、Windows x64 をサポートします。写真はローカルのみに着色されています。

[ダウンロードエディター](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeckThemeEditor.exe) · [6 セットのテンプレートをダウンロードする](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeck-Themes-v1.zip) · [チュートリアルとアイコンリストの作成](ja/docs/README.md) · [バージョンとチェックサム](https://github.com/youjin304/QDeckThemeEditor/releases/latest)

![パイン フォレスト テーマのライト プレビュー](../preview.png)

## [Aiyin のクリスマス · v3 プレゼンテーション テンプレート](ja/templates/anon-christmas/README.md)

通常版、呼吸版、ピュアアイコン版をダウンロードしてインポートし、カードレイアウト、キャラクターアイコンの置き換え、ステータス表現、雪の結晶のコントロールポイントを体験してください。 v3に対応したエディタとメインプログラムが必要です。サンプルは非公式のファン作品であり、キャラクター アートにはリポジトリの MIT ソース コード ライセンスは適用されません。

## 最初のテーマを作成する

1. QDeckThemeEditor.exe を開き、「画像から色を選択」をクリックするか、プリセットを選択します。
2. 明るいプレビューと暗いプレビューを切り替えます。各モードの 19 色を変更し、16 位置の PNG アイコンを置き換え、ポップアップ ウィンドウ、角丸、間隔、タイトル、ナビゲーション アニメーションを設定できます。
3. テーマ名を入力し、「テーマをエクスポート」をクリックして、.theme.json として保存します。エディターを閉じた後、エクスポートされたファイルを再度開いて変更できます。
4. QDeckの「設定→テーマとカラー→テーマのインポート」でファイルを選択します。共有する場合はこのファイルを送信するだけです。

## テンプレートを選択してください

| [テンプレート](../../templates) | ナビゲーション効果 |
|---|---|
| 私の話題 | デフォルトの色と静的アイコン |
| 松林 | 呼吸する |
| アイリス | 軽く浮く |
| 夕桜、ベイ、キャラメル | 静的 |

トピック形式 v1 ～ v3 にはデータのみが含まれます。ダイナミック エフェクトは QDeck によって再生され、テーマはスクリプトをロードしたりハードウェアにアクセスしたりできません。 QDeck インターフェースのアニメーションをオフにして一時停止します。

## ソースから実行

Windows x64 および Python 3.13 を使用して、リポジトリのルートで次のコマンドを実行します。

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m unittest discover -s tests
python -m PyInstaller QDeckThemeEditor.spec
```

実行可能ファイルは次の場所で生成されます。 `dist/QDeckThemeEditor.exe`。プル リクエストを通じてテンプレートを共有することを歓迎します。浅くて暗いプレビュー、該当するバージョン、素材の認証手順を添付してください。

## ライセンス

プロジェクトのソースコードを採用 [MIT](../../LICENSE)。テストアイコンフォロー [ルシードライセンス](../../data/icons/lucide/LICENSE.txt)。[サードパーティコンポーネントの説明](ja/THIRD_PARTY.md)。
