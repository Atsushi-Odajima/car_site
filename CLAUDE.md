# Claude への指示（このリポジトリで作業するとき）

- 回答・途中経過・報告はすべて日本語で書いてください（英語で返さないでください）。
- アプリ開発などの作業中の経過説明も日本語でお願いします。
- 言葉遣いは丁寧語（です・ます）でお願いします。
- サイト本体の UI 文言は英国の顧客向けなので英語のままにしてください。コミットメッセージとコード内コメントは英語で構いません。

## プロジェクト概要

- 日本の中古車を英国へ輸出するサービス「Samurai Auto Export」の静的サイト（ポートフォリオ／面接デモ用、私的利用）。
- ビルド工程なし。`index.html` + `css/style.css` + `js/*.js`、ハッシュルーティング、GitHub Pages で公開。
- 英語（`/`）と日本語（`/ja/`）の2言語。`index.html`（英語）が原本で、日本語は `tools/i18n_ja.py` の辞書から `python3 tools/build_site.py` で生成します（`ja/index.html`、`js/i18n-ja.js`、Dealer Guide、`sitemap.xml`、`404.html`）。`index.html` や `js/*.js` の文言を変えたら辞書を更新してビルドし、生成物も一緒にコミットしてください（詳細は README「Languages」）。
- カタログは `tools/catalog_scrape.py` が生成する `js/catalog-data.js` を表示します（詳細は README「Catalogue mirror」）。
- 変更後は `main` にプッシュし、プレビュー用アーティファクトも更新してください。
