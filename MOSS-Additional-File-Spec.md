# MOSS-Image CharaStage Studio 追加ファイル仕様 v2

HTMLと同じ階層の additional フォルダへ追加ファイルを置いてください。WanGP版は起動時に自動読込、変更時は設定 → 追加データ再読込。HTML単体版はブラウザの制約により再読込時にフォルダ選択が必要です。

## CSV
UTF-8推奨、Shift_JISも可。日本語,英語の2列（ヘッダー任意）。カンマを含む値は二重引用符で囲みます。
ファイル名は「分類ID__自由な名前.csv」。分類IDは以下を参照。旧版の分類IDなしのCSVは「複数人行動 → 追加ファイル」に表示されます。

例：attr.hairstyle__my-hair.csv
日本語,英語
横編みアップ,a side-braided updo

例：wear.top__clothes.csv
日本語,英語
ラグランブラウス,raglan blouse

## 分類ID
- attr. に続けて外見の内部ID（例 hairLength, hairTexture, hairstyle, bangs, leftHair, rightHair, backHair）。キャラ作成仕様書の全外見IDに対応。
- wear.head / wear.neck / wear.top / wear.outer / wear.bottom / wear.overlay / wear.arms / wear.legs / wear.innerTop / wear.innerBottom / wear.legAccessory / wear.feet / wear.accessory
- scene.expression / scene.pose / scene.position / scene.locationAction / scene.status / scene.special / scene.camera / scene.framing / scene.background / scene.time / scene.lighting / scene.style / scene.effect / scene.detail
- decor.pattern / decor.paint / decor.material

外見は自然な英文句、衣服は品名、表情・ポーズ・行動は Character A に続く動詞句、背景などは全文。複数人行動では {A} と {B} を使用。CSVの複数人行動は2人用です。場所別行動の背景との紐付けはJSON形式を使用。

## JSON 形式（複数分類を1ファイルで登録）
{"format":"moss-additional","version":2,"items":[{"target":"wear.top","name":"ラグランブラウス","en":"raglan blouse"},{"target":"scene.special","name":"一緒に手を振る","en":"{ALL} wave together.","people":3},{"target":"scene.locationAction","name":"読書する","en":"is reading a book","backgroundIds":["library"]}]}
- target は上記分類ID。name と en は必須。people は scene.special のみ、2〜26人。3人以上には {ALL} または {A}, {B}, {C}…を使用。backgroundIds は scene.locationAction のみ（既存の背景ID、任意）。
- 外部アイテム一覧には「？」のサムネイルを表示します。追加は分類フィルター「外部アイテム」で表示されます。
- 追加ファイルの削除・修正結果は再読み込み時に反映。既に登録した衣装や保存済みキャラクター・シーンのスナップショットは独立したデータとして保持します。
- 既存の名称または英文が同じ場合は重複登録しません。ファイル不正はログ欄にファイル名と理由を表示します。他の正常ファイルは読み込みます。
- 本体HTML・既存キャラクター・追加ファイルを書き換えません。
