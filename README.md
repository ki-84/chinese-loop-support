# Chinese Loop

中国語学習アプリ「Chinese Loop」の紹介サイトです。物語「小港日和」の挿絵・アプリ画面・ロンロンの音声は、アプリの素材を使っています。

[公開サイト](https://ki-84.github.io/chinese-loop-support/)

## 更新

紹介ページは33言語に対応しています。`tools/promo.html` と `tools/promo-*.txt`、`tools/promo-copy.json` を編集してから `python3 tools/build-promo.py` を実行します。日本語の `index.html` と各言語の `l/<言語>/index.html` が生成されます。言語別の画面写真は各言語のディレクトリにあり、各ページが共通の `style.css` と `sample.js` を使います。

ローカルでは、このディレクトリで `python3 -m http.server 8000` を実行します。GitHub Pages は `main` のルートを配信します。ビルドや外部パッケージのインストールは不要です。
