# MOSS-Image CharaStage Studio v0.7.0 (Beta)

**キャラクターを作って、シーンを選んで、画像を生成。**

MOSS-Image向けの非公式キャラクター・シーン作成ツールです。日本語の選択肢やサムネイルから、自然言語の画像生成プロンプトを組み立てられます。
HTML単体でも利用でき、WanGPに導入すれば同じ画面から画像を生成できます。

## 使用画面

### 生成予想図と生成結果

キャラクターの配置、髪型、衣装、背景、文字などを簡易プレビューで確認しながら設定できます。

![生成予想図](screenshots/01-preview.jpg)

WanGP連携では、生成結果を画面内に表示し、直近の画像をサムネイルで確認できます。

![WanGP連携による生成結果](screenshots/02-generated-result.jpg)

### ランダムシーン生成

お題に迷ったら、登録したキャラクターの外見・衣装を維持したまま、背景・場所に合った行動、表情、構図、カメラなどをランダムに組み合わせられます。変更する項目を選択し、自動で画像生成を開始することもできます。

![ランダムシーン生成の設定](screenshots/07-random-scene.jpg)

### 場所に合わせたアクション

選択中の場所に適した行動を優先表示します。もちろん、他の場所の行動も選択できます。

![場所別アクション](screenshots/06-location-actions.jpg)

### キャラクターエディタ

髪型、髪色、瞳、顔、体格などを設定し、キャラクターファイルとして保存・再利用できます。

![キャラクターエディタ](screenshots/04-character-editor.jpg)

### 衣装・アクセサリーの詳細設定

パーツごとに種類、色、素材、装着位置、形状、柄、ペイントなどを指定。着用状態のON/OFFや左右別設定、衣装ファイルの部分読込も可能です。

![衣装の詳細設定](screenshots/05-outfit-detail.jpg)

### 複数キャラクター

同じシーンに複数のキャラクターを配置し、それぞれの衣装・表情・ポーズ・行動を指定できます。

![複数キャラクターのプレビュー](screenshots/03-multiple-characters.jpg)

### カメラ角度・撮影方向

撮影方向と高さをグリッドで指定し、画面の傾きなども設定できます。

![カメラ角度の設定](screenshots/08-camera-angle.jpg)

### 文字・吹き出し

画面の描画領域、縦書き・横書き、吹き出しの形状、文字色、背景色、透過率などを指定できます。

![文字と吹き出しの設定](screenshots/09-text-bubble.jpg)

### 複数人行動

2人、3人、4人以上の行動を選択し、どのキャラクターが誰と行動するか指定できます。

![複数人行動の設定](screenshots/10-multi-character-actions.jpg)

※掲載画像はWanGP連携時の使用例です。簡易プレビューは構図と配色の目安であり、実際の生成結果を保証するものではありません。

## その他の主な機能

- キャラクター・衣装・シーンの独立したJSONファイル保存／読込
- AI用キャラクター作成・シーン作成仕様書の出力と、AIが作成したJSONのインポート
- 場所別アクション、ポーズ、表情、光源、画風、質感、描写補助
- お気に入り、最近使った選択肢、分類フィルター
- 外部追加ファイル（CSV／JSON）・ユーザー定義による選択肢の拡張
- MOSS-Image用自然文・Bounding Boxes形式、Stable Diffusion向けタグ風プロンプト出力
- WanGP連携によるサイズ・Seed・Step数・生成枚数の指定、連続ランダムシーン生成
- PNG／JPEGへのシーン・キャラクター設定とSeedの埋め込み（任意、初期設定OFF）
- 生成完了・エラーの通知（任意）

## 起動方法

### HTML単体で利用する場合

`MOSS-Image-CharaStage-Studio.html` をダウンロードし、ブラウザで開いてください。
生成されたプロンプトをコピーして、使用中の画像生成ツールに貼り付けられます。HTML単体では画像生成自体は行いません。

### WanGPと連携して利用する場合

1. リポジトリをZIPでダウンロードし、展開します。
2. 展開したファイルをWanGPの `plugins/wan2gp-moss-prompt-generator/` に配置します（HTML、plugin.py、plugin_info.json、__init__.py が同じ階層）。
3. WanGPを再起動し、必要に応じて Apps & PlugIn Manager からプラグインを有効化します。
4. MOSS-Image CharaStage Studio タブを開きます。画像生成時はWanGPの生成画面も開いておいてください。

旧版を更新する場合は、追加フォルダや個人データをバックアップし、同じプラグインフォルダに上書きしてください。

## 表示言語 / Display language / 界面语言

日本語はHTML本体に内蔵され、言語ファイルなしで起動できます。他言語は設定 → 表示言語 → 言語ファイル読込で読み込んでください。プロンプト・キャラクター・シーンの保存データは変わりません。

- [English](lang/en.json) — initial English pack; catalog labels reuse existing English prompt text.
- [简体中文](lang/zh-CN.json) — 试译版，主要界面及部分项目已翻译；未翻译项显示日语。
- [翻訳用テンプレート / Translation template](lang/template.json)
- [言語ファイル仕様書 / Language pack specification](MOSS-Language-File-Spec.md)

English: Open Settings → Display language → Import language file and choose the JSON. The Japanese UI is always available. Character/scene data and output prompts are unchanged. Untranslated labels fall back to Japanese. Bundled translations are preliminary.

中文：打开设置 → 界面语言 → 导入语言文件，选择 JSON。日语为内置默认语言。语言切换不影响角色、场景数据或提示词。简体中文为初步试译版本。

## 取扱説明書・仕様書

- [取扱説明書](MOSS-Image-CharaStage-Studio-Manual-v0.7.0.md)
- [キャラクターインポート用仕様書](MOSS-Image-CharaStage-Studio-Character-JSON-Spec-v1.md)
- [AI用シーン作成仕様書](MOSS-Scene-Plan-Spec.md)
- [外部追加ファイル仕様書](MOSS-Additional-File-Spec.md)

キャラクター・シーン作成仕様書はアプリ内からも出力できます。AI用シーン作成仕様書は、使用するキャラクターを選択した状態で出力することを推奨します。

## 注意事項

- 本ツールはベータ版です。日本語は標準対応、外部言語ファイルは試験対応です。未翻訳項目は日本語で表示されます。
- 本ツールはMOSS-ImageおよびWanGP本体とは独立した非公式ツールです。
- Stable Diffusion向け出力はポジティブプロンプトのたたき台を作るための補助機能です。タグやネガティブプロンプトは使用モデルに応じて調整してください。
- 画像生成モデルによっては、指定した左右や構図、文字などが意図どおりに表現されないことがあります。
- 画像にシーン情報を埋め込む設定は初期状態でOFFです。共有する場合は埋め込まれた設定情報にもご注意ください。
