# MOSS-Image CharaStage Studio — 言語ファイル仕様 v1

## 利用方法 / Usage

設定 → 表示言語 → 言語ファイル読込で lang/en.json などを選択します。選択した言語はブラウザに保存されます。ファイルがなくても日本語は常に利用可能です。エラーは右上の通知ログに出力されます。HTML単独起動時も同じ方法で利用できます。

Settings → Display language → Import language file. Choose a JSON file. It is saved in the browser independently of character and scene data. Missing or untranslated entries fall back to Japanese.

## JSON 形式

UTF-8 の JSON ファイル（上限 5 MiB）。

    {
      "format": "moss-language",
      "version": 1,
      "locale": "fr",
      "name": "Français",
      "strings": {
        "ui.0001": "Traduction"
      }
    }

上のIDは形式を説明するための例です。実際の翻訳は必ず同梱の lang/template.json またはアプリで出力したテンプレートを使い、各IDの日本語を確認してから行ってください。locale を言語タグ（fr, en, zh-CN 等）に、name を表示名に変更します。ja は内蔵言語のため登録不可、xx はテンプレート用のため登録不可です。

- format / version は固定。locale と name は文字列。
- strings はIDをキー、翻訳を値とするオブジェクト。翻訳値は最大4000文字の文字列です。
- 未翻訳のキーは省略または空文字にできます。日本語が表示されます。
- 不明なキーは無視し、有効な翻訳が1件もなければエラーになります。型不正はファイル全体を拒否します。
- IDの変更・翻訳用テンプレートのIDの再番号付けは禁止です。追加時には新規IDを割り当ててください。
- scene は既存選択肢ID、attr / wear 等は既存英語識別子に由来するキーです。英語識別子の変更時は既存IDを引き継ぐ対応が必要です。
- UI表示用の翻訳データです。HTMLタグ・JavaScriptや生成指示の埋め込みは不要です。キャラクター・シーン・プロンプトの元データには反映しません。
- 日本語UIの文言・英語プロンプトが変更された場合は、テンプレートと既存ファイルの対応を確認してください。手入力した定義や画像内文字、生成プロンプトは翻訳されません。
- 固定表示や標準カタログを中心とした試験実装です。一部の動的文字列、エラー詳細、画像内表示、取扱説明書、外部・ユーザー定義の項目は日本語のままになることがあります。

## 初期同梱ファイル

- en.json — 主な画面項目とカタログ。カタログ名称には既存英文を利用するため、長い表記があります。
- zh-CN.json — 試訳版。主要UIと一部の選択肢を収録。全カタログの翻訳は未完了です。
- template.json — 日本語の原文を保持した全登録キーのテンプレート。新しい言語の作成時にコピーして使用します。

表示言語データは全データバックアップに含まれません。ブラウザやPCを変更する際は言語ファイルを再度読み込んでください。
