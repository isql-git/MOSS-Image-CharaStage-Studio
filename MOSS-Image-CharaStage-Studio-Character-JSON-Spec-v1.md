# MOSS-Image CharaStage Studio — キャラクター単体 JSON 仕様 v1

対象：MOSS-Image CharaStage Studio v0.7.0（キャラクターエディタの「キャラファイル読込」）。
このファイルは画像を別のチャットのAIに渡す際、画像と一緒に渡すための仕様書です。
AIは下記形式のUTF-8 JSONを1ファイル出力してください。解説やMarkdownのコードフェンスはJSONファイルに含めません。

## ルール

- ルートの `format` は必ず `"moss-character"`、`version` は整数 `1`。
- `character.name` は日本語のキャラクター名。 `attrs` は外見の指定、`wardrobe` はデフォルト衣装アイテムの配列。
- 画像から確認できる内容だけを登録する。確認できない外見や年齢などは空欄またはキーごと省略する。表情・ポーズ・場所別の行動・背景・人物同士の動作・シーン限定の状態（汗、汚れ、疲労等）は登録しない。
- 名前以外の描写は自然な英文または短い英語句にする。属性欄は「has ...」に続く名詞句を使用する。ただし gender / age は「is ...」に続く名詞句。
- 衣装の種類 `en` は冠詞なし、原則単数の名詞句（例 `"thigh-high stocking"`）。色・素材・位置・柄は別欄に分離する。
- 複数の装飾品は別アイテムで登録。数量は1〜99。左右同じものを着用する場合は数量2で登録し、左右非対称の場合は `split: true` と `sides.left/right` を指定する。
- 衣装を着用しない場合は `enabled: false`。着用状態を保持したままOFFになる。OFFの項目は出力から完全に除外し、否定文や代替文も生成しない。部分的に脱いだ状態は `condition: "half"` 等で指定する。
- ネガティブプロンプトは不要。
- IDはインポート時に自動で再発行される。既存キャラクターは上書きされず、同名の場合も別名で追加される。
- キャラクターJSONは全体設定バックアップJSONとは異なる。
- 色は色名または `RGB(192, 192, 192)` 形式（各値0〜255）。髪、肌、瞳、衣装、柄、ペイントで使用できる。髪色などはRGB形式だけで記述する。
- `character.portrait` は任意の画像データURL（PNG/JPEG/WebP、100万文字未満）。省略可能。プロンプトには含まれない。画像からJSONを作る場合は通常省略する。

## プロフィール（profile）
任意のオブジェクト。年齢や誕生日などの設定資料用であり、全項目は生成プロンプトに反映されません。年齢や身長の描写を生成する場合は別途 attrs を指定します。画像から不明な情報は推測せず、空欄にするか省略してください。

キー（すべて日本語等の自由記述文字列）： age（年齢）、birthday（誕生日）、height（身長）、weight（体重）、personality（性格）、likes（趣味・好物）、notes（自由記述）。

## 外見属性 (`attrs`)

以下のキーのみ対応（すべて文字列、任意、未確認なら省略）。

| キー | 意味 |
|---|---|
| gender | 性別（例 an anime-style female character） |
| age | 年齢の描写 |
| apparentAge | 見た目の年齢 |
| height | 身長・背丈 |
| build | 体格 |
| proportion | 身体の比率 |
| muscle | 筋肉量 |
| headSize | 頭の大きさ |
| neckLength | 首の長さ |
| neckWidth | 首の太さ |
| shoulderWidth | 肩幅 |
| shoulderShape | 肩形状 |
| torsoLength | 胴の長さ |
| torsoWidth | 胴体の厚み |
| chestCircumference | 胸囲 |
| bustSize | 胸部の大きさ |
| bustShape | 胸部の形状 |
| bustFirmness | 胸部の張り |
| bustPosition | 胸部の位置 |
| waistWidth | ウエスト |
| pelvisWidth | 骨盤幅 |
| hipShape | 腰・ヒップ形状 |
| armLength | 腕の長さ |
| armWidth | 腕の太さ |
| handSize | 手の大きさ |
| fingerLength | 指の長さ |
| legLength | 脚の長さ |
| thighWidth | 太ももの太さ |
| calfWidth | ふくらはぎの太さ |
| footSize | 足の大きさ |
| skin | 肌 |
| face | 輪郭 |
| nose | 鼻 |
| mouth | 口 |
| brows | 眉毛 |
| mark | ほくろ・傷等 |
| eyeShape | 目の形 |
| eyeSize | 目の大きさ |
| eyeColor | 瞳の色 |
| leftEyeColor | 左目の色（色名またはRGB） |
| rightEyeColor | 右目の色（色名またはRGB） |
| leftEye | 左目の特徴 |
| rightEye | 右目の特徴 |
| hairColor | 髪色 |
| hairLength | 髪の長さ |
| hairTexture | 髪質 |
| hairstyle | 髪型 |
| bangs | 前髪 |
| leftHairColor | 左側の髪色（色名またはRGB） |
| rightHairColor | 右側の髪色（色名またはRGB） |
| leftHair | 左側の髪 |
| rightHair | 右側の髪 |
| backHair | 後ろ髪 |
| ears | 耳 |
| tail | 尻尾 |
| horns | 角 |
| wings | 翼 |
| other | その他 |

左右色が異なる場合は個別色を指定する。左右両方を指定した場合は共通色より優先される。

## 衣装アイテム (`wardrobe[]`)

| キー | 型 | 説明 |
|---|---|---|
| region | string | 必須。下記の部位キー |
| name | string | 必須。日本語名称 |
| en | string | 必須。冠詞なしの英文種類 |
| color | string | 色 |
| location | string | 位置（例 on the left side of the bangs） |
| qty | integer | 数量。既定1 |
| shape | object | 形状・着こなし（任意。下記参照） |
| detail | string | 形状・装飾の英文（例 with frilled edges） |
| material | string | 素材 |
| enabled | boolean | 既定true |
| condition | string | 既定normal、下記状態キー |
| stateExtra | string | 状態の追加英文 |
| pattern | object | 柄（下記） |
| paints | array | ペイント（下記） |
| damages | array | 損傷（下記） |
| split | boolean | 左右独立設定。既定false |
| sides | object | split=true かつ qty=2 の場合、left/rightに独立設定を保持する |

### 部位キー

head 頭部 / neck 首・胸元 / top 上半身 / outer 上着 / bottom 腰・下半身 / overlay 胴・腰の装飾（アクセサリー側、ベルト・エプロン等） / arms 腕・手 / legs 靴下・パンスト / legAccessory 脚・足の装飾（アンクレット等） / innerTop インナー上（ワンピース水着を含む） / innerBottom インナー下（セパレート水着の下） / feet 足元 / accessory その他

### 着用状態キー

normal 通常 / half 半脱ぎ / heel かかとだけ脱ぐ（靴） / open 前を開ける / closed 閉じる / rolled 袖まくり / loose 緩める / unfastened 留め具を外す / shoulder 肩からずらす / held 手に持つ / custom 自由設定。
完全に脱いだ状態は enabled=false。OFFでも状態・色などは保存される。

### 形状・着こなし（shape）
各キーは任意の英文文字列。複数指定可能。detail は従来どおり自由記述。左右別アイテムでは sides.left/right にそれぞれ shape を保存可能。
neckline 首元、collar 襟、sleeve 袖丈、sleeveShape 袖形状、length 丈、fit シルエット、waist 腰位置、strap 肩紐、back 背面、surface 質感、toe つま先、heel ヒール形、heelHeight 高さ、sole 靴底、shoeFastening 留め具・装飾、sockLength 靴下丈、leftSleeveState 左袖状態、rightSleeveState 右袖状態。
英文は衣服の後に続く修飾句（例 "with a round neckline"）。追加の状態キー：untied（靴紐をほどく）、tucked（裾を入れる）、untucked（裾を出す）、fronttuck（前だけ裾を入れる）、draped（袖を通さず羽織る）、cuffed（裾を折り返す）、insideboots（裾をブーツに入れる）、unbuttonedcuff（袖口を開ける）。

### 柄、ペイント、損傷

- pattern: `{"type":"horizontal stripe","color":"black","size":"small","direction":"","location":""}`。未指定なら type を空欄にする。type は英語の柄名（plaid, checkerboard, polka dot, floral, houndstooth など）。
- paints: `[{"motif":"star","color":"red","size":"small","location":"on the outer side","count":1,"text":""}]`。motif は英語、text は印刷する文字そのもの（日本語・英語とも翻訳しない）。任意の font（英語の書体、例: bold sans-serif lettering）と direction（horizontal left-to-right / vertical top-to-bottom）を指定できる。複数の paints を登録可能。
- damages: `[{"type":"small hole","size":"","location":"near the cuff","count":1}]`。type は英語（tear, rip, frayed edge 等）。
- 空の配列は設定なし。各文字列は未指定なら省略可能。

### 左右独立設定（head / arms / legs / feet の数量2のみ）

`split: true`、`sides: {"left": {...}, "right": {...}}` を指定する。左右それぞれに name, en, color, location, detail, material, enabled, condition, stateExtra, pattern, paints, damages を指定できる。親アイテムの region と数量は共通で、左右はそれぞれ数量1として生成される。各側の location を空欄にすると自動的に左／右の部位を指定する。省略したフィールドは親から引き継ぐ。

## JSON例

```json
{
  "format": "moss-character",
  "version": 1,
  "character": {
    "name": "サンプル",
    "attrs": {
      "gender": "an anime-style female character",
      "hairColor": "silver hair",
      "hairstyle": "a short bob haircut",
      "eyeColor": "amber irises"
    },
    "wardrobe": [
      {
        "region": "top",
        "name": "ブラウス",
        "en": "round-collar blouse",
        "color": "white",
        "qty": 1,
        "enabled": true,
        "condition": "normal",
        "detail": "with long sleeves",
        "material": "cotton",
        "pattern": {"type": "", "color": "", "size": "", "direction": "", "location": ""},
        "paints": [],
        "damages": []
      },
      {
        "region": "legs",
        "name": "靴下",
        "en": "sock",
        "qty": 2,
        "enabled": true,
        "condition": "normal",
        "split": true,
        "sides": {
          "left": {
            "name": "白ニーハイ",
            "en": "thigh-high stocking",
            "color": "white",
            "enabled": true,
            "condition": "normal",
            "pattern": {"type": "", "color": "", "size": "", "direction": "", "location": ""},
            "paints": [],
            "damages": []
          },
          "right": {
            "name": "黒ショートソックス",
            "en": "ankle sock",
            "color": "black",
            "enabled": true,
            "condition": "normal",
            "pattern": {"type": "horizontal stripe", "color": "white"},
            "paints": [{"motif": "star", "color": "red", "size": "small", "location": "on the outer side", "count": 1}],
            "damages": []
          }
        }
      }
    ]
  }
}
```

この仕様書（アプリv0.7.0対応）はキャラクター単体ファイル形式v1の定義であり、アプリ自体のバージョンとは別に管理されます。今後の仕様変更はファイル形式のバージョンに反映します。


## 現在の標準カタログ
完全一致を優先。十分に類似する場合は色・詳細で補う。明らかな類似項目がない場合は空欄または不採用。未知のIDやキー、パーツを作らないこと。
表記：日本語 | 英文。固定IDがあるものは併記。衣装と属性の選択肢は英文が値でありIDは不要。
bodyPaints は character の任意配列。各要素は motif, location, text, color, outline, size, font, direction, mirror（none/horizontal/vertical）, rotation（度、数値）。IDは省略可能。サイズは small/medium/large/very large。
### 髪色の詳細（attrs の任意キー）
hairColorUnified: yes / no。未指定なら従来の個別色を維持。bangsColor / leftHairColor / rightHairColor / backHairColor は英文色またはRGB。詳細色は次のキーと、対応する Enabled 接尾辞のキー（yes / no）を使用する。
hairSubColor | サブカラー
hairRootColor | 根元の色
hairTipColor | 毛先の色
hairGradientColor | グラデーション
hairHighlightColor | ハイライト
hairMeshColor | メッシュ
hairInnerColor | インナーカラー
hairOutlineColor | アウトラインの色
hairShadowColor | 影の色
### gender 性別
女性 | an anime-style female character
男性 | an anime-style male character
### age 年齢
幼児 | a young child
小学生くらい | an elementary-school-aged child
中学生くらい | a middle-school-aged teen
高校生くらい | a high-school-aged teen
成人 | an adult character
20代 | an adult in their twenties
30代 | an adult in their thirties
40代 | an adult in their forties
50代 | an adult in their fifties
60代 | an adult in their sixties
70代以上 | an elderly adult
### apparentAge 見た目の年齢
幼い印象 | a youthful appearance
若々しい | a youthful adult appearance
落ち着いた印象 | a mature appearance
年配 | an elderly appearance
### height 身長
小柄 | short stature
中程度 | medium height
長身 | tall stature
非常に小柄 | very short stature
やや長身 | slightly above-average height
非常に長身 | very tall stature
### build 体格
痩せ型 | a lean build
細身 | a slender build
標準 | an average build
ややふくよか | a slightly fuller build
ふくよか | a full-figured build
大柄 | a large build
がっしり | a sturdy build
筋肉質 | a muscular build
華奢 | a delicate build
細身で筋肉質 | a lean athletic build
丸みのある体格 | a rounded body silhouette
幅広の体格 | a broad build
### proportion 頭身・身体の比率
低頭身 | short body proportions
標準 | balanced body proportions
高頭身 | long body proportions
デフォルメ | stylized compact proportions
自然な人体比率 | natural human proportions
### muscle 筋肉量
少なめ | subtle muscle definition
標準 | moderate muscle definition
多め | well-defined muscles
### skin 肌
色白 | fair skin
褐色 | tanned skin
標準 | a natural medium skin tone
オリーブ | olive-toned skin
濃い褐色 | deep brown skin
そばかす | freckled skin
### face 輪郭
丸顔 | a softly rounded face
面長 | an elongated face
卵型 | an oval face
逆三角形 | a heart-shaped face
四角型 | a square face
丸みのある顎 | a rounded chin
シャープな顎 | a defined pointed chin
### nose 鼻
小さめ | a small nose
高め | a prominent nose bridge
低め | a low nose bridge
丸い鼻 | a rounded nose tip
直線的 | a straight nose
### mouth 口
小さい | a small mouth
大きい | a wide mouth
薄い唇 | thin lips
ふっくらした唇 | full lips
### brows 眉毛
細い | thin eyebrows
太い | thick eyebrows
直線 | straight eyebrows
アーチ | arched eyebrows
下がり眉 | downward-sloping eyebrows
引眉 | traditional hikimayu eyebrows
### mark ほくろ・傷など
そばかす | freckles across the cheeks
泣きぼくろ | a beauty mark beneath one eye
頬のほくろ | a beauty mark on the cheek
頬の傷跡 | a small scar on the cheek
### eyeShape 目の形
つり目 | upturned eyes
たれ目 | downturned eyes
三白眼 | eyes with visible white beneath the irises
切れ長 | elongated almond-shaped eyes
丸い | round eyes
半開き | half-lidded eyes
奥二重 | subtly hooded double eyelids
一重 | monolid eyes
### eyeSize 目の大きさ
大きい | large eyes
小さい | small eyes
標準 | medium-sized eyes
細い | narrow eyes
### eyeColor 瞳の色
赤 | vivid crimson-red irises
琥珀 | amber irises
紫 | violet irises
青緑 | turquoise-green irises
青 | blue irises
緑 | green irises
灰 | gray irises
茶 | brown irises
金 | golden irises
ピンク | pink irises
ヘーゼル | hazel irises
### leftEyeColor 左目の色
赤 | vivid crimson-red
琥珀 | amber
紫 | violet
青緑 | turquoise-green
青 | blue
緑 | green
灰 | gray
茶 | brown
金 | golden
ピンク | pink
ヘーゼル | hazel
### rightEyeColor 右目の色
赤 | vivid crimson-red
琥珀 | amber
紫 | violet
青緑 | turquoise-green
青 | blue
緑 | green
灰 | gray
茶 | brown
金 | golden
ピンク | pink
ヘーゼル | hazel
### leftEye 左目の特徴

### rightEye 右目の特徴

### hairColor 髪色
黒 | jet-black hair
銀 | silver hair
赤 | red hair
茶 | chestnut-brown hair
金 | golden-blonde hair
白 | white hair
紫 | purple hair
青 | blue hair
緑 | green hair
ピンク | pink hair
灰 | gray hair
オレンジ | orange hair
栗色 | auburn hair
### hairLength 長さ
ショート | short hair
肩まで | shoulder-length hair
ロング | long hair
腰まで | waist-length hair
ベリーショート | very short hair
顎まで | chin-length hair
胸まで | chest-length hair
膝まで | knee-length hair
首までの髪 | neck-length hair
背中の中ほどまで | mid-back-length hair
太ももまで | thigh-length hair
地面まで | floor-length hair
### hairTexture 髪質
直毛 | straight hair
ウェーブ | softly wavy hair
巻き髪 | defined curls
細い | fine hair
太い | thick hair strands
ふわふわ | fluffy hair
くせ毛 | naturally tousled hair
強いカール | tight curls
外はね | outward-flipped hair ends
縦ロール | ringlet curls
大きなウェーブ | voluminous waves
強いウェーブ | deeply wavy hair
大きなカール | large loose curls
艶のある髪 | glossy hair
乾燥した髪 | dry textured hair
硬い髪 | coarse hair
### hairstyle 髪型
ツインテール | twin ponytails
ツーサイドアップ | two side ponytails with loose hair at the back
ボブ | a bob haircut
編み込みアップ | a braided updo
ポニーテール | a single ponytail
お団子 | hair in a high bun
ダブルお団子 | hair in two buns
三つ編み | a single braid
左右三つ編み | twin braids
ハーフアップ | a half-up hairstyle
低いポニーテール | a low ponytail
サイドポニー | a side ponytail
ウルフカット | a layered wolf haircut
ストレートロング | long straight loose hair
ショートボブ | a short bob haircut
外はねボブ | a bob with outward-curled ends
シニヨン | a low braided bun
アシンメトリー | an asymmetrical haircut
高いポニーテール | a high ponytail
折り返しポニーテール | a looped ponytail
編み込みポニーテール | a braided ponytail
高いツインテール | high twin ponytails
四つ結び | hair tied into four ponytails
低いお団子 | a low bun
横のお団子 | a side bun
ツーブロック | an undercut hairstyle
丸刈り | a buzz cut
ツンツン頭 | spiked hair
リーゼント | a pompadour hairstyle
前下がりボブ | an angled bob
ロブヘア | a long bob
切りそろえたボブ | a blunt bob
段の入ったボブ | a layered bob
ウェーブボブ | a wavy bob
左右非対称のボブ | an asymmetrical bob
マッシュ | a mushroom cut
姫カット | a hime cut
ピクシーカット | a pixie cut
シャギーカット | a shag haircut
マレットヘア | a mullet
クラゲカット | a jellyfish cut
クルーカット | a crew cut
フェードカット | a fade haircut
片側の刈り上げ | hair shaved on one side
モヒカン | a mohawk
前髪を立ち上げたクイフ | a quiff
アフロヘア | an afro
左右のドリル状の巻き髪 | twin spiral drill curls
左右で長さの違うツインテール | a twin ponytails of unequal length
毛束を段々に結んだ髪 | multi-tied hair
ハーフアップのお団子 | a half-up bun
編み込んだお団子 | a braided bun
フレンチツイスト | a French twist hairstyle
髪で作ったリボン形 | bow-shaped hair
複数の編み髪 | multiple braids
前に垂らした編み髪 | a front braid
フィッシュボーン編み | a fishtail braid
クラウンブレイド | a crown braid
フレンチブレイド | a French braid
短いポニーテール | a short ponytail
低いツインテール | low twin ponytails
サイドツインテール | side twin ponytails
短いツインテール | short twin ponytails
オールバック | slicked-back hair
三つ結び | three ponytails
### bangs 前髪
ぱっつん | straight blunt bangs
右目隠れ | side-swept bangs covering the right eye
左目隠れ | side-swept bangs covering the left eye
センター分け | center-parted bangs
横分け | side-parted bangs
シースルー | wispy see-through bangs
短い前髪 | short bangs above the eyebrows
長い前髪 | long bangs reaching the eyes
流し前髪 | side-swept bangs
前髪なし | hair swept away from the forehead
斜めの前髪 | diagonal bangs
アーチ状の前髪 | arched bangs
左右非対称の前髪 | asymmetrical bangs
交差した前髪 | crossed bangs
はねた前髪 | flipped bangs
ギザギザの前髪 | choppy bangs
二箇所で分けた前髪 | bangs parted in two places
目の間の長い前髪 | a long strand of bangs between the eyes
中央だけ垂れる前髪 | center-flap bangs
カーテンバング | curtain bangs
ピン留め前髪 | bangs pinned back from the forehead
目にかかる前髪 | bangs over the eyes
両目の間の毛束 | a lock of hair between the eyes
ほつれ毛 | loose wisps at the hairline
### leftHair 左側の髪
耳かけ | hair tucked behind the left ear
長い横髪 | long face-framing hair on the left
巻いた横髪 | a curled lock on the left
一本の横髪 | a single side lock on the left side
縦ロールの横髪 | a curled drill-shaped side lock on the left side
切り揃えた横髪 | a blunt-cut side lock on the left side
結んだ横髪 | a side lock tied near the end on the left side
横に張り出した毛束 | a side lock flaring outward on the left side
内巻きの横髪 | face-framing hair curling inward toward the cheek on the left side
外はねの横髪 | face-framing hair with outward-flipped ends on the left side
姫カットの横髪 | a blunt cheek-length side lock in a hime cut on the left side
編み込みの横髪 | a thin braid framing the side of the face on the left side
耳を覆う横髪 | side hair loosely covering the ear on the left side
もみあげ | sideburns
### rightHair 右側の髪
耳かけ | hair tucked behind the right ear
長い横髪 | long face-framing hair on the right
巻いた横髪 | a curled lock on the right
一本の横髪 | a single side lock on the right side
縦ロールの横髪 | a curled drill-shaped side lock on the right side
切り揃えた横髪 | a blunt-cut side lock on the right side
結んだ横髪 | a side lock tied near the end on the right side
横に張り出した毛束 | a side lock flaring outward on the right side
内巻きの横髪 | face-framing hair curling inward toward the cheek on the right side
外はねの横髪 | face-framing hair with outward-flipped ends on the right side
姫カットの横髪 | a blunt cheek-length side lock in a hime cut on the right side
編み込みの横髪 | a thin braid framing the side of the face on the right side
耳を覆う横髪 | side hair loosely covering the ear on the right side
もみあげ | sideburns
### leftHairColor 左側の髪色
黒 | jet-black
銀 | silver
赤 | red
茶 | chestnut-brown
金 | golden-blonde
白 | white
紫 | purple
青 | blue
緑 | green
ピンク | pink
灰 | gray
オレンジ | orange
栗色 | auburn
### rightHairColor 右側の髪色
黒 | jet-black
銀 | silver
赤 | red
茶 | chestnut-brown
金 | golden-blonde
白 | white
紫 | purple
青 | blue
緑 | green
ピンク | pink
灰 | gray
オレンジ | orange
栗色 | auburn
### backHair 後ろの髪
ストレート | straight hair down the back
ウェーブ | wavy hair down the back
外はね | outward-curled hair ends at the back
後ろで一本の三つ編み | hair gathered into a single braid down the back
後ろで二本の三つ編み | hair gathered into two braids down the back
低い位置のひとつ結び | hair tied low at the nape of the neck
高い位置のひとつ結び | hair tied high at the back of the head
後頭部のシニヨン | hair twisted into a chignon at the back
ハーフアップ | upper layers tied back with the lower layers hanging loose
毛先だけ内巻き | hair at the back with the ends curled inward
段差のある後ろ髪 | layered hair down the back with staggered ends
切り揃えた毛先 | hair down the back with an evenly cut straight edge
V字の毛先 | back hair tapering into a V-shaped outline
U字の毛先 | back hair forming a softly rounded U-shaped outline
後ろに流した髪 | hair combed back and away from the face
フィッシュボーン編み | a fishtail braid down the back
フレンチブレイド | a French braid secured along the back of the head
### ears 耳
人間の耳 | human ears
猫耳 | cat ears
狐耳 | fox ears
エルフ耳 | pointed elf ears
犬耳 | dog ears
うさ耳 | rabbit ears
丸耳 | round animal ears
### tail 尻尾
猫の尻尾 | a cat tail
狐の尻尾 | a fox tail
犬の尻尾 | a dog tail
うさぎの尻尾 | a rabbit tail
竜の尻尾 | a dragon tail
### horns 角
短い角 | short horns
曲がった角 | curved horns
一本角 | a single horn
### wings 翼
羽毛の翼 | feathered wings
コウモリの翼 | bat-like wings
透明な翼 | translucent wings
### other その他・自由指定

### headSize 頭の大きさ
小・細め | a narrow head
標準 | an average-sized head
大・太め | a broad head
### neckLength 首の長さ
短め | a short neck
標準 | an average-length neck
長め | a long neck
### neckWidth 首の太さ
小・細め | a narrow neck
標準 | an average-sized neck
大・太め | a broad neck
### shoulderWidth 肩幅
小・細め | slender shoulders
標準 | average-sized shoulders
大・太め | broad shoulders
### shoulderShape 肩の形
なで肩 | sloping shoulders
標準 | naturally shaped shoulders
いかり肩 | square shoulders
### torsoLength 胴の長さ
短め | a short torso
標準 | an average-length torso
長め | a long torso
### torsoWidth 胴体の厚み
小・細め | a narrow torso
標準 | an average-sized torso
大・太め | a broad torso
### chestCircumference 胸囲
小・細め | a narrow chest
標準 | an average-sized chest
大・太め | a broad chest
### bustSize 胸部の大きさ
平坦 | a flat chest
小さめ | a small bust
標準 | a medium-sized bust
大きめ | a full bust
非常に大きい | a very full bust
### bustShape 胸部の形状
丸型 | a rounded bust silhouette
円錐型 | a conical bust silhouette
下垂型 | a naturally downward-sloping bust silhouette
### bustFirmness 胸部の張り
張りのある | a firm bust silhouette
自然な柔らかさ | a softly contoured bust silhouette
### bustPosition 胸部の位置
高め | a high-set bust
標準 | a naturally positioned bust
低め | a low-set bust
### waistWidth ウエスト
小・細め | a narrow waist
標準 | an average-sized waist
大・太め | a broad waist
### pelvisWidth 骨盤幅
小・細め | a narrow pelvis
標準 | an average-sized pelvis
大・太め | a broad pelvis
### hipShape 腰・ヒップ形状
直線的 | straight hip contours
丸み | rounded hip contours
骨格が広い | wide hip contours
### armLength 腕の長さ
短め | short arms
標準 | average-length arms
長め | long arms
### armWidth 腕の太さ
小・細め | slender arms
標準 | average-sized arms
大・太め | broad arms
### handSize 手の大きさ
小・細め | slender hands
標準 | average-sized hands
大・太め | broad hands
### fingerLength 指の長さ
短め | short fingers
標準 | average-length fingers
長め | long fingers
### legLength 脚の長さ
短め | short legs
標準 | average-length legs
長め | long legs
### thighWidth 太ももの太さ
小・細め | slender thighs
標準 | average-sized thighs
大・太め | broad thighs
### calfWidth ふくらはぎ
小・細め | slender calves
標準 | average-sized calves
大・太め | broad calves
### footSize 足の大きさ
小・細め | slender feet
標準 | average-sized feet
大・太め | broad feet
### head 頭部
ヘッドドレス | frilled maid headdress
ヘアクリップ | hair clip
ヘアリボン | ribbon bow
帽子 | hat
カチューシャ | headband
眼鏡 | glasses
イヤリング | earring
ヘアピン | hairpin
レース付きリボン | lace-trimmed ribbon bow
リボンフラワー | ribbon flower
リボンバレッタ | ribbon barrette
髪留めリボン | hair ribbon tie
巫女髪飾り | shrine maiden hair ornament
巫女花飾り | shrine maiden flower hair ornament
ヘアクリップ（パール） | pearl hair clip
ヘアクリップ（スター） | star hair clip
バッテン髪留め | crossed hairpins
手裏剣 | shuriken-shaped hair ornament
鈴髪飾り | bell hair ornament
花のヘアピン | flower hairpin
シニヨンカバー(右) | bun cover
シニヨンカバー(左) | bun cover
小悪魔リボン | devil-themed hair ribbon
ホリデークリップ(右) | holiday hair clip
ホリデークリップ(左) | holiday hair clip
宝石リボン | jeweled ribbon bow
花飾り | floral hair ornament
向日葵 | sunflower hair ornament
蝶の髪飾り | butterfly hair ornament
うさ耳リボン | bunny-ear ribbon
ボールヘアゴム（左） | ball hair tie
ボールヘアゴム（右） | ball hair tie
鬼の面 | oni mask
ボタン | button hair ornament
絆創膏 | adhesive bandage
ハイビスカス | hibiscus hair ornament
桜ヘアクリップ(左) | cherry blossom hair clip
桜ヘアクリップ(右) | cherry blossom hair clip
ロングリボン | long ribbon bow
キャスケット | newsboy cap
ヘッドホン | headphones
一本角 | single horn
リボンカチューシャ | ribbon headband
うさ耳Rカチューシャ | bunny-ear headband
猫耳 | cat ear
ナースハット | nurse cap
サンバイザー | sun visor
フリルカチューシャ | frilled headband
警備帽 | security guard cap
鉢金 | metal forehead protector
猫耳ヘッドホン | cat-ear headphones
ウエスタンハット | western hat
ナースカチューシャ | nurse headband
猫耳フリースハット | cat-ear fleece hat
サイバーホーン(右) | cybernetic horn
サイバーホーン(左) | cybernetic horn
小悪魔角(左) | little devil horn
小悪魔角(右) | little devil horn
狼耳 | wolf ear
マミーハット | mummy-themed hat
包帯のかけら | bandage strip
ガーデニングボンネット | gardening bonnet
コック帽 | chef hat
ホイップクリーム | whipped cream head decoration
牛のカチューシャ | cow-themed headband
テニスサンバイザー | tennis sun visor
アイドルカチューシャ | idol-style headband
麦わら帽子 | straw hat
ラメバニーカチューシャ | glittery bunny-ear headband
ベレー帽 | beret
王冠 | crown
コンシェルジュキャップ | concierge cap
バニーカチューシャ | bunny-ear headband
ウィッチハット | witch hat
ハロウィンパンプキン | pumpkin head ornament
クリスマスキャップ | Christmas hat
人魚のティアラ | mermaid tiara
虎耳 | tiger ear
ウェディンヴェール | wedding veil
海賊帽 | pirate hat
トナカイカチューシャ | reindeer-antler headband
ホワイトブリム | white maid headdress
タオル | towel
アヒルのおもちゃ | rubber duck ornament
ケモノ垂れ耳 | floppy animal ear
三角巾 | triangular headscarf
シスターヴェール | nun veil
羊角(左) | ram horn
羊角(右) | ram horn
ボールアンテナ | ball-tipped antenna
ドラゴンの角(左) | dragon horn
ドラゴンの角(右) | dragon horn
輝石のクラウン | gemstone crown
ケーキハット | cake-shaped hat
スクエア | square-framed glasses
ボストン | round Boston-style glasses
ウェリントン | Wellington-style glasses
アンダーリム | under-rim glasses
丸眼鏡 | round glasses
スポーツグラス | sports glasses
瓶底眼鏡 | thick-lensed glasses
モノクル（右） | monocle
モノクル（左） | monocle
医療用眼帯(左) | medical eye patch
医療用眼帯(右) | medical eye patch
パイロットゴーグル | aviator goggles
ハートイヤリング | heart-shaped earring
フラワーイヤリング | flower earring
ループイヤリング | hoop earring
スターイヤリング | star earring
ストーンイヤリング | gemstone earring
マスク | face mask
付けヒゲA | false mustache
マミーアイパッチ(左) | bandage eye patch
マミーアイパッチ(右) | bandage eye patch
チョコスティック | chocolate-coated biscuit stick
星のピアス(右) | star stud earring
星のピアス(左) | star stud earring
スティックキャンディ | stick candy
海賊の眼帯(右) | pirate eye patch
海賊の眼帯(左) | pirate eye patch
海と星のイヤリング | sea-and-star themed earring
ドミノマスク | domino mask
猫の面 | cat mask
アイマスク | sleep mask
ハートサングラス | heart-shaped sunglasses
輝石のピアス(右) | gemstone stud earring
輝石のピアス(左) | gemstone stud earring
ベール | veil
ヘアバンド | hair headband
シュシュ | hair scrunchie
バレッタ | barrette
サングラス | sunglasses
ヘアバンド（布） | fabric hairband
ニット帽 | knitted beanie
バケットハット | bucket hat
野球帽 | baseball cap
フェルト帽 | felt hat
キャペリン帽 | wide-brimmed hat
ヘアネット | hair net
バンスクリップ | claw hair clip
ミニ王冠 | mini crown
ティアラ | tiara
ダイアデム | diadem
月桂冠 | laurel crown
花冠 | head wreath
サークレット | circlet
ヘッドチェーン | head chain
鳳冠 | fengguan
角のリボン | horn ribbon
頭に巻くスカーフ | headscarf
ヒジャブ | hijab
コイフ（頭巾） | coif
付け角 | fake horn
付け耳 | fake animal ear
鉢巻き | hachimaki
イヤホン | earphone
ヘッドセット | headset
狐面 | fox mask
ペスト医師マスク | plague doctor mask
イヤーカフ | ear cuff
スタッドピアス | stud earring
球形イヤリング | spherical earring
タッセルピアス | tassel earring
十字架ピアス | cross earring
花の髪飾り | flower hair ornament
星の髪飾り | star hair ornament
獣耳ヘッドフォン | animal-ear headphones
リボンヘアバンド | bow headband
### neck 首・胸元
リボン | ribbon bow
ネクタイ | necktie
チョーカー | choker
ネックレス | necklace
スカーフ | scarf
ハートペンダント | heart pendant
リボンネクタイ | ribbon necktie
ロングリボン | long ribbon bow
風呂敷スカーフ | furoshiki scarf
猫チョーカー | cat-themed choker
リボンチョーカー | ribbon choker
聴診器 | stethoscope
レース付重ねリボン | layered lace-trimmed ribbon
ネックスカーフ | neck scarf
ネックホイッスル | whistle necklace
エスニックネックレス | folk-style necklace
リングネックレス | ring pendant necklace
チェーンネックレス | chain necklace
スカーフリングネックレス | scarf-ring necklace
スティックネックレス | bar pendant necklace
ウッドネックレス | wooden necklace
Sチェーンネックレス | S-shaped chain necklace
忍びマフラー | ninja scarf
荒野のスカーフ | western-style scarf
スターチョーカー | star choker
サイバーネックガード | futuristic neck guard
小悪魔チョーカー | devil-themed choker
カウベルチョーカー | cowbell choker
マミーマフラー | bandage scarf
セーラーリボンタイ | sailor ribbon tie
スリムネクタイ | slim necktie
スカーフタイ | scarf tie
首掛け名札 | lanyard ID badge
アイドルリボン | idol-style neck ribbon
スパークルチョーカー | sparkling choker
月のネックレス | crescent moon necklace
セーラーリボン | sailor ribbon
コンシェルジュネクタイ | concierge necktie
付け襟 | detachable collar
蝶ネクタイ | bow tie
ミニケープ | short cape
レザーチョーカー | leather choker
数珠の首飾り | prayer bead necklace
人魚のネックレス | mermaid-themed necklace
毛皮の襟巻 | fur scarf
スパイダーネックレス | spider necklace
宝石チョーカー | gemstone choker
フラワーレイ | flower lei
付けフード | detachable hood
輝石のマント | gemstone-decorated cloak
リボンマフラー | ribbon scarf
桜のネックレス | cherry blossom necklace
タートルネック付け襟 | detachable turtleneck collar
ネックスヌード | neck warmer
ペンダント | pendant
首掛けヘッドホン | headphones
クロスタイ | cross tie
アスコットタイ | ascot
ネッカチーフ | neckerchief
タイピン | tie clip
フリルチョーカー | frilled choker
ハートのチョーカー | heart choker
Oリングチョーカー | o-ring choker
ペンダントチョーカー | pendant choker
ベルト型チョーカー | belt-style choker
スパイク付き首輪 | spiked collar
金属の首輪 | metal collar
ネックリング | neck ring
鈴付き首輪 | collar with a bell
チェーン付きチョーカー | choker with a decorative chain
十字架のネックレス | cross necklace
ドッグタグ | dog tags
ビーズのネックレス | bead necklace
勾玉 | magatama
フェザーボア | feather boa
首掛けタオル | towel
ブートニア | boutonniere
コサージュ | corsage
ラペルピン | lapel pin
名札 | name tag
鈴付きチョーカー | bell choker
ベルトチョーカー | belt choker
ハートのネックレス | heart necklace
パールネックレス | pearl necklace
首にかけたタオル | towel around the neck
ストール | stole
### top 上半身（インナー）
丸襟ブラウス | round-collar blouse
立ち襟ブラウス | stand-collar blouse
フリルブラウス | frilled blouse
パフスリーブブラウス | puff-sleeve blouse
ブラウス | blouse
シャツ | shirt
Tシャツ | T-shirt
セーラーブラウス | sailor blouse
セーラー服 | sailor top
ベスト | vest
セーター | sweater
ワンピース | dress
長袖Tシャツ | long-sleeved T-shirt
ポロシャツ | polo shirt
タンクトップ | tank top
キャミソール | camisole
タートルネック | turtleneck sweater
ノースリーブブラウス | sleeveless blouse
オフショルダートップス | off-shoulder top
ニットベスト | knitted vest
チュニック | tunic
チャイナドレス | cheongsam dress
ロングドレス | long dress
サマードレス | sundress
着物 | kimono
浴衣 | yukata
オーバーオール | overalls
ジャンパースカート | pinafore dress
ノースリーブニット | sleeveless knit top
Vネックシャツ | V-neck shirt
Uネックシャツ | scoop-neck shirt
ヘンリーネックシャツ | Henley shirt
ボートネックシャツ | boat-neck shirt
ラグランTシャツ | raglan-sleeve T-shirt
七分袖シャツ | three-quarter-sleeve shirt
ワイシャツ | button-front dress shirt
オックスフォードシャツ | Oxford shirt
デニムシャツ | denim shirt
フランネルシャツ | flannel shirt
アロハシャツ | Hawaiian shirt
スモックブラウス | loose smock blouse
ボウタイブラウス | bow-neck blouse
フリル襟ブラウス | ruffle-collar blouse
レースブラウス | lace blouse
ピンタックブラウス | pin-tucked blouse
ギャザーブラウス | gathered blouse
ゆったりブラウス | loose-fitting blouse
ベル袖ブラウス | bell-sleeve blouse
ハイネックブラウス | high-neck blouse
カシュクールトップス | wrap top
ペプラムトップス | peplum top
スウェット | sweatshirt
ケーブル編みセーター | cable-knit sweater
ハイネックセーター | high-neck sweater
Vネックセーター | V-neck sweater
チューブトップ | tube top
スーツベスト | tailored waistcoat
ニットチュニック | knitted tunic
作業着（上） | work shirt
パジャマ（上） | pajama top
甚平（上） | jinbei top
シャツワンピース | shirt dress
ニットワンピース | knitted dress
ラップワンピース | wrap dress
Aラインワンピース | A-line dress
ティアードワンピース | tiered dress
フレアワンピース | flared dress
ジャンプスーツ | jumpsuit
つなぎ | coveralls
ウェディングドレス | wedding dress
イブニングドレス | evening gown
ドレス（マーメイド型） | mermaid gown
チャイナ風上着 | mandarin-collar top
道着（上） | martial arts jacket
白衣 | white lab coat
クロップド丈トップス | cropped top
スウェットベスト | sleeveless sweatshirt vest
カフタン | kaftan
チョゴリ | jeogori jacket
アオザイ | ao dai tunic
クルタ | kurta tunic
サリーブラウス | sari blouse
ディアンドルブラウス | dirndl blouse
チュチュ付きバレエ衣装 | ballet costume with a tutu
体操用レオタード | gymnastics leotard
サッカーユニフォーム（上） | soccer jersey
野球ユニフォーム（上） | button-front baseball jersey
バスケットボールユニフォーム（上） | basketball jersey
サイクリングジャージ | cycling jersey
アメフトユニフォーム（上） | American football jersey
シェフコックコート | double-breasted chef's coat
医療用スクラブ（上） | medical scrub top
巫女の白衣 | white shrine maiden kimono top
振袖 | furisode kimono
訪問着 | homongi kimono
十二単 | juunihitoe layered court robe
修道服 | nun's habit
僧衣 | Buddhist monk's robe
ナイトガウン（寝間着） | nightgown
ロンパース | romper
リブシャツ | ribbed shirt
ノースリーブシャツ | sleeveless shirt
ホルターネックトップス | halter-neck top
クロスホルタートップス | crisscross halter-neck top
身体にフィットするシャツ | fitted shirt
肩出しセーター | off-the-shoulder sweater
アーマードドレス | armored dress
セーラーワンピース | sailor dress
襟付きシャツ | collared shirt
ラグランシャツ | raglan shirt
クロップドシャツ | cropped shirt
フリルシャツ | frilled shirt
クロスホルターネック | cross halter top
オフショルダーシャツ | off-shoulder shirt
ワッフルシャツ | waffle-knit shirt
### outer 上半身（アウター）
ジャケット | jacket
カーディガン | cardigan
コート | coat
パーカー | hoodie
ブレザー | blazer
海賊のコート | pirate-style coat
サイバーアーマー | futuristic armor
ロングコート | long coat
トレンチコート | trench coat
ダッフルコート | duffle coat
デニムジャケット | denim jacket
ライダース | leather jacket
ダウンジャケット | puffer jacket
ボレロ | bolero jacket
ウインドブレーカー | windbreaker jacket
ケープ | cape
マント | cloak
羽織 | haori jacket
ジャージ上 | track jacket
テーラードジャケット | tailored jacket
ダブルジャケット | double-breasted jacket
シングルジャケット | single-breasted jacket
スタジアムジャンパー | varsity jacket
スカジャン | embroidered souvenir jacket
MA-1風ブルゾン | bomber jacket
フリースジャケット | fleece jacket
キルティングジャケット | quilted jacket
ノーカラージャケット | collarless jacket
サファリジャケット | safari jacket
モッズコート | fishtail parka
ピーコート | pea coat
チェスターコート（襟付きロングコート） | Chesterfield coat
ステンカラーコート（折り襟コート） | balmacaan coat
レインコート | raincoat
ファーコート | faux fur coat
ポンチョ（袖なしの羽織り） | poncho
ショール | shawl
ストール | stole
ロングカーディガン | long cardigan
半纏 | hanten jacket
法被 | happi coat
スーツジャケット | suit jacket
コーチジャケット | coach jacket
アノラック | pullover hooded anorak
ハリントンジャケット | Harrington jacket
中綿ベスト | padded vest
ダウンベスト | down-filled vest
フィッシングベスト | fishing vest
ハンティングジャケット | hunting jacket
スキージャケット | ski jacket
スノーボードの上着 | snowboard jacket
フロックコート | frock coat
燕尾服（上着） | tailcoat
インバネスコート | Inverness cape coat
トゥルマギ | durumagi Korean overcoat
バスローブ | bathrobe
ドレッシングガウン | dressing gown
消防服（上） | firefighter turnout coat
ニットカーディガンベスト | sleeveless button-front cardigan
フード付きコート | hooded coat
ファートリムコート | fur-trimmed coat
クロップドジャケット | cropped jacket
ジップパーカー | zip-up hoodie
猫耳パーカー | cat-ear hoodie
うさ耳パーカー | rabbit-ear hoodie
ローブ | robe
フード付きローブ | hooded robe
サーコート | surcoat
蓑 | straw cape
サイドケープ | side cape
フード付きマント | hooded cloak
フード付きケープ | hooded cape
襟付きケープ | collared cape
ケープレット | capelet
ファー付きケープレット | fur-trimmed capelet
フリルケープレット | frilled capelet
フード付きケープレット | hooded capelet
襟付きケープレット | collared capelet
タバード | tabard
オーバーコート | overcoat
ダウンコート | puffer coat
カエル型レインコート | frog-themed raincoat
ノースリーブコート | sleeveless coat
オフショルダーコート | off-shoulder coat
羽根のコート | feather coat
フリルコート | frilled coat
オーバーサイズパーカー | oversized hoodie
腰マント | waist-length cape
毛皮のマント | fur cloak
ファー付きケープ | fur-trimmed cape
ノーカラーコート | collarless coat
キルティングコート | quilted coat
ムートンコート | shearling coat
ライダースジャケット | motorcycle jacket
ボアブルゾン | fleece blouson
中綿ブルゾン | padded blouson
ウィンドブレーカー | windbreaker
マウンテンパーカー | mountain parka
### bottom 下半身
スカート | skirt
プリーツスカート | pleated skirt
ロングスカート | long skirt
ショートパンツ | shorts
ズボン | trousers
タイトスカート | pencil skirt
フレアスカート | flared skirt
ミニスカート | mini skirt
ミディスカート | midi skirt
マキシスカート | maxi skirt
デニムスカート | denim skirt
チュールスカート | tulle skirt
キュロット | culotte shorts
ジーンズ | jeans
スキニーパンツ | skinny trousers
ワイドパンツ | wide-leg trousers
カーゴパンツ | cargo trousers
ジョガーパンツ | jogger trousers
袴 | hakama trousers
レギンス | leggings
Aラインスカート | A-line skirt
台形スカート | trapezoid skirt
マーメイドスカート | mermaid skirt
巻きスカート | wrap skirt
ティアードスカート | tiered skirt
サーキュラースカート | circle skirt
ギャザースカート | gathered skirt
バルーンスカート | balloon skirt
サスペンダースカート | suspender skirt
スリットスカート | slit skirt
アシンメトリースカート | asymmetrical skirt
スラックス | slacks
チノパン | chinos
ストレートパンツ | straight-leg trousers
テーパードパンツ | tapered trousers
フレアパンツ | flared trousers
クロップドパンツ | cropped trousers
ガウチョパンツ | gaucho trousers
サルエルパンツ | harem trousers
バミューダパンツ | Bermuda shorts
デニムショートパンツ | denim shorts
ハーフパンツ | knee-length shorts
ジャージ（下） | track pants
パジャマ（下） | pajama trousers
甚平（下） | jinbei shorts
道着（下） | martial arts trousers
ペインターパンツ | painter trousers with tool pockets
パラシュートパンツ | parachute trousers with gathered cuffs
セーラーパンツ | sailor trousers with front buttons
ジョッパーズ | jodhpur riding trousers
チマ | chima Korean skirt
パジ | baji Korean trousers
サロン（巻き布） | sarong
キルト（民族衣装） | Scottish kilt
テニススコート | tennis skort
バスケットボールショーツ | basketball shorts
サッカーパンツ | soccer shorts
野球ユニフォーム（下） | baseball uniform trousers
スノーパンツ | insulated snow trousers
医療用スクラブ（下） | medical scrub trousers
シェフパンツ | chef trousers
消防服（下） | firefighter turnout trousers
ディアンドルスカート | dirndl skirt
ローライズパンツ | low-rise pants
ハイウエストのズボン | high-waist pants
ヨガパンツ | yoga pants
スウェットパンツ | sweatpants
切りっぱなしデニムショーツ | cutoff denim shorts
ローライズショートパンツ | low-rise shorts
ハイウエストショートパンツ | high-waist shorts
ドルフィンショーツ | dolphin shorts
ジムショーツ | gym shorts
体操用ブルマー | athletic bloomers
かぼちゃパンツ | puffed bloomers
ハイウエストスカート | high-waist skirt
七分丈パンツ | capri pants
ベルボトム | bell-bottom pants
バギーパンツ | baggy pants
デタッチドパンツ | detachable-leg pants
カットオフジーンズ | cutoff jeans
バレルパンツ | barrel-leg pants
スティックパンツ | slim straight pants
ニットパンツ | knit pants
アンクルパンツ | ankle-length pants
キュロットパンツ | culotte pants
ミモレ丈スカート | mid-calf skirt
ベロアスカート | velour skirt
オーガンジースカート | organza skirt
ツイードスカート | tweed skirt
シャギースカート | shaggy fabric skirt
サテンスカート | satin skirt
### overlay 胴・腰の装飾
エプロン | apron
フリルエプロン | frilled apron
腰巻き | waist wrap
帯 | obi sash
コルセット | corset
腰布 | waist cloth
ウェストでかリボン | oversized waist bow
猫しっぽ | cat tail
ウェストポーチ | waist pouch
ウェストベルト | waist belt
ガンベルト | holster belt
工具入れ | tool pouch
サイバーベルト | futuristic belt
サイバーテール | mechanical tail
小悪魔しっぽ | devil tail
狼しっぽ | wolf tail
牛のしっぽ | cow tail
バニーテール | bunny tail
注連縄結び | shimenawa rope bow
不死鳥の尾羽 | phoenix tail feather
虎のしっぽ | tiger tail
武者草摺 | samurai waist armor
刀の鞘 | sword scabbard
腰巻セーター | sweater tied around the waist
ドラゴンの尻尾 | dragon tail
腰チェーン | waist chain
飾り帯 | decorative obi sash
サッシュ | waist sash
ウエストニッパー | waist cincher
ガーターベルト | garter belt
補正コルセット | shaping corset
飾りベルト | decorative belt
サスペンダーベルト | suspender belt
腰エプロン | waist apron
ベルト | belt
腰リボン | ribbon bow
へそピアス | navel piercing
アンダーバストコルセット | underbust corset
斜め掛けベルト | belt with a diagonal shoulder strap
チェストハーネス | chest harness
カマーバンド | pleated formal cummerbund
帯締め | decorative cord tied around an obi
帯留め | ornamental clasp attached to an obi cord
腰紐 | traditional kimono waist cord
角帯 | wide stiff kaku obi sash
帯揚げ | decorative obiage silk cloth above the obi
チェーン付き懐中時計 | pocket watch suspended from a waist chain
腰下げタッセル | decorative tassel hanging from the waist
ベルトチェーン | belt chain
ベルトポーチ | belt pouch
### arms 腕・手
手袋 | glove
腕時計 | wristwatch
ブレスレット | bracelet
アームカバー | arm warmer
指輪 | ring
袖リボン | ribbon bow
シュシュ | scrunchie
リストバンド(左) | wristband
リストバンド(右) | wristband
カービングブレスレット | engraved bracelet
チェーンブレスレット | chain bracelet
チャームブレスレット | charm bracelet
ワイドバングル | wide bangle
シンプルバングル | simple bangle
ストーンバングル | gemstone bangle
サイバーショルダー(右) | futuristic shoulder guard
サイバーショルダー(左) | futuristic shoulder guard
リボンループ | ribbon loop
ビーズブレスレット | beaded bracelet
パールブレスレット | pearl bracelet
四角い腕時計 | square-faced wristwatch
バニーカフス(左) | bunny-style wrist cuff
バニーカフス(右) | bunny-style wrist cuff
不死鳥の肩当(左) | phoenix-themed shoulder guard
不死鳥の肩当(右) | phoenix-themed shoulder guard
武者大袖 | samurai shoulder armor
輝石のプロテクター | gemstone-decorated arm guard
桜の付け袖(左) | cherry blossom detachable sleeve
桜の付け袖(右) | cherry blossom detachable sleeve
シンプル指輪 | simple ring
宝石指輪 | gemstone ring
蔦柄指輪 | ivy-patterned ring
ジョウロ | watering can
巾着袋 | drawstring pouch
ミトン | mitten glove
指なし手袋 | fingerless glove
長手袋 | long glove
リストカフス | wrist cuff
オペラ丈手袋 | opera-length glove
肘までの手袋 | elbow-length glove
作業手袋 | work glove
革手袋 | leather glove
防寒手袋 | winter glove
レース手袋 | lace glove
手甲 | hand guard
ブライダルガントレット | bridal gauntlet
籠手 | armored gauntlet
ゴム手袋 | rubber glove
肉球手袋 | paw glove
付け袖 | detached sleeve
アームガード | arm guard
アームベルト | arm belt
腕章 | armband
アームレット | armlet
アームガーター | arm garter
ブレイサー（腕当て） | archery bracer
飾緒 | aiguillette
フリル付きカフス | frilled wrist cuff
ハンドチェーン | hand chain
結婚指輪 | wedding ring
指抜きグローブ | fingerless gloves
オペラグローブ | elbow-length gloves
ファー付き手袋 | fur-trimmed gloves
フリル手袋 | frilled gloves
デタッチドスリーブ | detached sleeves
片腕デタッチドスリーブ | a single detached sleeve
腕のリボン | arm ribbon
手首のシュシュ | wrist scrunchie
手首のリボン | wrist ribbon
バングル | bangle
### legs 靴下・パンスト
ショートソックス | ankle sock
ハイソックス | knee-high sock
ニーハイ | thigh-high stocking
ストッキング | stockings
タイツ | tights
靴下 | sock
クルーソックス | crew sock
ルーズソックス | loose sock
足袋 | tabi sock
フットカバー | no-show sock
レッグウォーマー | leg warmer
パンスト | pantyhose
網タイツ | fishnet tights
不透明タイツ | opaque tights
シアータイツ | sheer tights
トレンカ | stirrup tights
リブ靴下 | ribbed sock
レース靴下 | lace-trimmed sock
五本指靴下 | five-toe sock
くるぶしの下の靴下 | low-cut sock
ふくらはぎ丈ソックス | mid-calf sock
オーバーニーソックス | over-the-knee sock
着圧ソックス | compression sock
リブタイツ | ribbed tights
ウールタイツ | wool tights
足先なしタイツ | footless tights
スポーツソックス | athletic sock
シーム入りストッキング | seamed stockings
足袋型ソックス | split-toe sock
登山用厚手ソックス | thick hiking sock
サッカーストッキング | soccer sock with shin guard
スキー用ソックス | ski sock
滑り止め付きソックス | grip sock with rubberized sole
足先の開いた靴下 | open-toe sock
太もも丈ソックス | thigh-high sock
ドレスソックス | fine dress sock
折り返しソックス | turn-down cuff sock
インナーソックス | thin liner sock
履き口ゆったりソックス | non-binding loose-cuff sock
フリル履き口ソックス | ruffled cuff sock
透かし編みソックス | openwork knitted sock
オーバーソックス | oversock
### innerTop インナー上
肌着シャツ | undershirt
タンクトップ型肌着 | tank top undershirt
インナーキャミソール | camisole
スポーツブラ | sports bra
ブラジャー | bra
ワンピース水着 | one-piece swimsuit
競泳水着 | competition swimsuit
ワンピース型ラッシュガード | one-piece rash guard swimsuit
セパレート水着・上 | swim top
ラッシュガード | rash guard top
半袖肌着 | short-sleeve undershirt
長袖肌着 | long-sleeve undershirt
あったかインナー | thermal undershirt
カップ付き肌着 | padded camisole
ノンワイヤーブラ | wireless bra
ビスチェ（補正トップス） | supportive bustier
ロングラインブラ | longline bra
補正ブラ | support bra
肩紐なしブラ | strapless bra
首掛けブラ | halter-neck bra
補正下着（上） | shaping camisole
補正ボディスーツ | shaping bodysuit
スリップ | full slip
ブラトップ | bra top
バンドゥ水着（上） | bandeau swim top
三角ビキニ（上） | triangle swim top
ホルターネック水着（上） | halter-neck swim top
ハイネック水着（上） | high-neck swim top
タンキニ（上） | tankini swim top
フリル水着（上） | ruffled swim top
ワンショルダー水着 | one-shoulder swimsuit
スクール水着（ワンピース） | one-piece school swimsuit
競泳水着（レーサーバック） | racerback competition swimsuit
ファスナー付き競泳水着 | zip-front competition swimsuit
長袖ラッシュガード | long-sleeve rash guard top
ウェットスーツ | wetsuit
スイムドレス | swim dress
ヘンリーネック肌着 | Henley undershirt
ハーフトップ型インナー | half-length cotton undershirt
着物用肌襦袢 | hadajuban kimono undergarment
和装用長襦袢 | nagajuban kimono under-robe
半袖ラッシュガード | short-sleeve rash guard
スイムTシャツ | loose-fitting swim shirt
丸首コンプレッションインナー | crewneck compression base-layer shirt
ハイネックコンプレッションインナー | high-neck compression base-layer shirt
メッシュインナーシャツ | breathable mesh undershirt
Vネック肌着 | V-neck undershirt
### innerBottom インナー下
ショーツ | briefs
ボクサータイプ | boxer shorts
インナーパンツ | underwear shorts
ペチパンツ | slip shorts
ペチコート | petticoat skirt
セパレート水着・下 | swim bottoms
水泳パンツ | swim shorts
スタンダードショーツ | standard briefs
ハイウエストショーツ | high-waisted briefs
ボーイレッグショーツ | boyshort briefs
ロングインナー | thermal leggings
ガードル | shaping shorts
ロングガードル | long shaping shorts
ビキニボトム | bikini bottoms
ハイウエスト水着（下） | high-waisted swim bottoms
ボクサー型水着（下） | boxer-style swim shorts
サーフパンツ | board shorts
スカート型水着（下） | swim skirt
水泳用レギンス | swim leggings
競泳用ハーフパンツ | swim jammers
セミロング丈インナーパンツ | mid-thigh undershorts
コンプレッションショーツ | athletic compression shorts
七分丈インナー | calf-length base-layer leggings
ステテコ | loose knee-length Japanese undershorts
### legAccessory 脚・足の装飾
アンクレット | anklet
ミサンガ | friendship bracelet
ガーター | garter
レースガーターリング（左） | lace garter ring
レースガーターリング（右） | lace garter ring
ミサンガA | friendship bracelet
ガーターポーチ(左) | garter pouch
ガーターポーチ(右) | garter pouch
ホリデーアンクレット(左) | festive anklet
ホリデーアンクレット(右) | festive anklet
裸足用足飾り | barefoot sandal jewelry
サテンの足首リボン | satin bow tied around the ankle
ビーズアンクレット | beaded ankle bracelet
チャーム付きアンクレット | ankle chain with dangling charms
足首バングル | rigid ankle bangle
足指リング | toe ring
ゲイター | protective lower-leg gaiter
スパッツ（靴覆い） | short fabric spats covering the shoe instep
足首サポーター | ankle support brace
脚のリボン | leg ribbon
足首のバングル | ankle bangle
太もものバンド | thigh band
脚のレース飾り | lace leg ornament
足首のレース飾り | lace ankle ornament
脚のチェーン | decorative leg chain
脚のベルト | decorative leg belt
脚用シュシュ | leg scrunchie
脚のファー飾り | fur leg cuff
### feet 靴
ローファー | loafer
編み上げブーツ | lace-up boot
パンプス | pump
メリージェーン | Mary Jane shoe
スニーカー | sneaker
スリッパ | slipper
サンダル | sandal
厚底靴 | platform shoe
バレエシューズ | ballet flat shoe
ハイヒール | high-heeled shoe
ショートブーツ | ankle boot
ロングブーツ | knee-high boot
レインブーツ | rain boot
トレッキングシューズ | hiking shoe
上履き | indoor shoe
ミュール | mule shoe
下駄 | geta sandal
草履 | zori sandal
ランニングシューズ | running shoe
ハイカットスニーカー | high-top sneaker
スリッポン | slip-on shoe
オックスフォード靴 | Oxford shoe
ダービー靴 | Derby shoe
モンクストラップ靴 | monk-strap shoe
タッセルローファー | tassel loafer
デッキシューズ | boat shoe
モカシン | moccasin
フラットパンプス | flat pump
ポインテッドトゥパンプス | pointed-toe pump
ピンヒール | stiletto heel
ウェッジヒール | wedge heel
チャンキーヒール | block-heeled shoe
ストラップパンプス | ankle-strap pump
バックストラップ靴 | slingback shoe
チェルシーブーツ | Chelsea boot
サイドゴアブーツ | elastic-sided boot
乗馬ブーツ | riding boot
編み上げロングブーツ | lace-up knee-high boot
ムートンブーツ | shearling boot
ウエスタンブーツ | cowboy boot
ワークブーツ | work boot
ニーハイブーツ | over-the-knee boot
スポーツサンダル | sport sandal
グラディエーターサンダル | gladiator sandal
ビーチサンダル | flip-flop
クロッグ | clog
ルームシューズ | house slipper
足袋靴 | tabi shoe
フィギュアスケート靴 | figure skate
ローラースケート靴 | roller skate
エスパドリーユ | espadrille
オペラシューズ | opera pump
ブローグシューズ | brogue shoe
チャッカブーツ | chukka boot
エンジニアブーツ | engineer boot
タップダンスシューズ | tap dance shoe
トゥシューズ | ballet pointe shoe
ジャズダンスシューズ | jazz dance shoe
テニスシューズ | tennis shoe
バスケットボールシューズ | basketball shoe
サッカースパイク | soccer cleat
野球スパイク | baseball cleat
ゴルフシューズ | golf shoe
ボウリングシューズ | bowling shoe
クライミングシューズ | rock climbing shoe
スキーブーツ | ski boot
スノーボードブーツ | snowboard boot
ウォーターシューズ | water shoe
安全靴 | steel-toe safety shoe
ナースシューズ | nursing shoe
雪駄 | setta sandal
ペニーローファー | penny loafer
折り返しブーツ | fold-over boot
厚底ブーツ | platform boot
コンバットブーツ | combat boot
ベルト付きブーツ | buckled boot
鎧のブーツ | armored boot
厚底サンダル | platform sandal
ヒールサンダル | high-heeled sandal
天狗下駄 | tengu-geta
おこぼ | okobo
インラインスケート | inline skate
オープントゥブーツ | open-toe boot
拍車 | spur
ドレスシューズ | dress shoes
オックスフォードシューズ | Oxford shoes
ヒールスニーカー | high-heeled sneakers
ストラップ付きハイヒール | strappy high heels
厚底ヒール | platform heels
ファー付きブーツ | fur-trimmed boots
ゴム長靴 | rubber boots
カウボーイブーツ | cowboy boots
レースアップブーツ | lace-up boots
アニマルスリッパ | animal slippers
うさぎのスリッパ | rabbit slippers
猫のスリッパ | cat slippers
犬のスリッパ | dog slippers
熊のスリッパ | bear slippers
ローラースケート | roller skates
アイススケート靴 | ice skates
ポインテッドトゥブーツ | pointed-toe boots
リボン付きの靴 | shoes with decorative bows
### accessory その他の装飾品
ブローチ | brooch
バッグ | bag
ポーチ | pouch
チャーム | charm
装飾リボン | ribbon bow
リュックサック | backpack
天使の翼 | angel wing
片方の翼 | single wing
背負いカバン | backpack
星型バッジ | star-shaped badge
小悪魔ウィング | devil wing
ホリデーテープ | festive ribbon decoration
龍のぬいぐるみ | dragon plush toy
スポーツバッグ | sports bag
アクセサリー付きスポーツバッグ | sports bag with charms
アイドルバストリボン | large chest ribbon bow
フリルリュック | frilled backpack
ボストンバッグ | duffel bag
羽衣 | flowing celestial shawl
風袋 | wind bag
不死鳥の翼 | phoenix wing
ゼンマイ | wind-up key
蝶の羽 | butterfly wing
ドラゴンの翼 | dragon wing
魔法結晶 | magical crystal
大幣 | shrine purification wand
手持ちカバン | handbag
扇子 | folding fan
泡立て器 | whisk
ボウル | mixing bowl
スコップ | garden trowel
園芸ばさみ | garden shears
バスケット | basket
霧吹き | spray bottle
ペロペロキャンディー | lollipop
ビニール傘(開き) | open transparent umbrella
ビニール傘(閉じ) | closed transparent umbrella
ビニール袋 | plastic shopping bag
ホウキ | broom
雷小槌 | small thunder-themed mallet
風大扇 | large folding fan
人魚の竪琴 | mermaid-themed harp
刀の鞘 | sword scabbard
アンカー | anchor
輝石のハンマー | gemstone-decorated hammer
輝石のシールド | gemstone-decorated shield
ロングスプーン | long spoon
ショルダーバッグ | shoulder bag
トートバッグ | tote bag
バックパック | backpack bag
サスペンダー | suspenders
バッジ | badge
ストラップ | strap
ポケットチーフ | pocket square
ショルダーストラップ | shoulder strap
ストール留め | shawl clasp
バンダナ | bandana
ベルトポーチ | belt pouch
パスケース | pass holder
### 素材
綿 | cotton
革 | leather
絹 | silk
サテン | satin
ウール | wool
デニム | denim
レース | lace
ベルベット | velvet
金属 | metal
ポリエステル | polyester
ナイロン | nylon
リネン | linen
ニット | knit fabric
フリース | fleece
ゴム | rubber
エナメル革 | patent leather
合成皮革 | synthetic leather
スエード | suede
シフォン | chiffon
チュール | tulle
ネオプレン | neoprene
ポプリン | poplin
ギャバジン | gabardine
ジョーゼット | georgette
オーガンジー | organdy
オーガンザ | organza
タフタ | taffeta
サッカー生地 | seersucker
フランネル | flannel
ジャカード織 | jacquard fabric
ツイード | tweed
コーデュロイ | corduroy
モヘア | mohair
カシミヤ | cashmere
フェルト | felt
パイル地 | terry cloth
キャンバス地 | canvas
メッシュ生地 | mesh fabric
ブロケード | brocade
クレープ地 | crepe fabric
リップストップ | ripstop fabric
マイクロファイバー | microfiber
### 柄
無地 | 
横縞 | horizontal stripe
縦縞 | vertical stripe
斜め縞 | diagonal stripe
チェック | plaid
市松 | checkerboard
水玉 | polka dot
千鳥格子 | houndstooth
花柄 | floral
ハート柄 | heart
星柄 | star
迷彩 | camouflage
ヒョウ柄 | leopard print
アーガイル | argyle
波模様 | wave
桜柄 | cherry blossom pattern
梅柄 | plum blossom pattern
菊柄 | chrysanthemum pattern
牡丹柄 | peony pattern
椿柄 | camellia pattern
朝顔柄 | morning glory pattern
紅葉柄 | maple leaf pattern
鶴柄 | crane pattern
青海波 | seigaiha pattern
麻の葉 | asanoha pattern
絞り染め柄 | shibori tie-dye pattern
ペイズリー | paisley
ダマスク | damask pattern
ギンガムチェック | gingham
タータンチェック | tartan
グレンチェック | glen plaid
バッファローチェック | buffalo plaid
ウィンドウペン | windowpane check
ヘリンボーン | herringbone
シェブロン | chevron pattern
ゼブラ柄 | zebra print
ダルメシアン柄 | Dalmatian spot pattern
幾何学模様 | geometric pattern
アラベスク | arabesque pattern
トワル・ド・ジュイ | toile de Jouy pattern
雪輪 | yukiwa snow-circle pattern
### 衣服ペイント
星 | star
ハート | heart
十字架 | cross
月 | crescent moon
花 | flower
リボン | bow
校章 | school crest
ワッペン | embroidered patch
文字 | text print
数字 | number print
ロゴ | logo
丸 | circle
三角 | triangle
炎 | flame
雪の結晶 | snowflake
蝶 | butterfly motif
羽根 | feather motif
王冠 | crown motif
錨 | anchor motif
猫の足跡 | cat paw-print motif
薔薇 | rose motif
稲妻 | lightning-bolt motif
トランプのスペード | spade symbol
葉 | leaf motif
歯車 | gear motif
音符 | musical-note motif
太陽 | sun motif
蝶 | butterfly
葉 | leaf
太陽 | sun
稲妻 | lightning bolt
羽根 | feather
猫の足跡 | paw print
虎の縞 | tiger stripes
豹の斑点 | leopard spots
幾何学模様 | geometric pattern
渦巻き | spiral
波模様 | wave pattern
点模様 | dot pattern
縞模様 | stripes
格子模様 | checker pattern
迷彩 | camouflage pattern
花の蔓 | floral vine
レース模様 | lace motif
傷跡風ペイント | painted scar design
タトゥー風 | tattoo-style ornamental design
### ペイント位置
胸中央 | at the center of the chest
左胸 | on the left chest
右胸 | on the right chest
背中 | across the back
袖 | on the sleeve
裾 | along the hem
帽子の正面 | on the front of the hat
バッグの正面 | on the front of the bag
### 損傷
小さな穴 | small hole
破れ | tear
裂け目 | rip
ほつれ | frayed edge
擦り切れ | worn patch
大きな穴 | large hole
ボロボロ | ragged tear
### 大きさ
小 | small
中 | medium-sized
大 | large
### 書体
ゴシック体 | sans-serif lettering
太字ゴシック | bold sans-serif lettering
明朝体 | Mincho-style serif lettering
セリフ体 | serif lettering
手書き風 | handwritten lettering
筆文字 | brush calligraphy
丸文字 | rounded lettering
ドット文字 | pixel lettering
装飾文字 | decorative lettering
### 文字方向
横書き | horizontal left-to-right
縦書き | vertical top-to-bottom
### ボディペイント
星 | star
ハート | heart
花 | flower
蝶 | butterfly
葉 | leaf
月 | crescent moon
太陽 | sun
稲妻 | lightning bolt
炎 | flame
雪の結晶 | snowflake
羽根 | feather
猫の足跡 | paw print
虎の縞 | tiger stripes
豹の斑点 | leopard spots
幾何学模様 | geometric pattern
渦巻き | spiral
波模様 | wave pattern
点模様 | dot pattern
縞模様 | stripes
格子模様 | checker pattern
迷彩 | camouflage pattern
花の蔓 | floral vine
レース模様 | lace motif
傷跡風ペイント | painted scar design
タトゥー風 | tattoo-style ornamental design
文字・数字 | text print
### ボディペイント部位
額 | on the forehead
左頬 | on the left cheek
右頬 | on the right cheek
顔全体 | across the face
目の周囲 | around the eyes
首 | on the neck
肩 | on the shoulder
左上腕 | on the left upper arm
右上腕 | on the right upper arm
左前腕 | on the left forearm
右前腕 | on the right forearm
手の甲 | on the back of the hand
胸元 | on the upper chest
腹部 | on the abdomen
背中 | on the back
左脚 | on the left leg
右脚 | on the right leg
足首 | on the ankle
### 衣服形状 neckline 首元の開き
丸首 | with a round neckline
Vネック | with a V-shaped neckline
四角 | with a square neckline
ボートネック | with a wide boat neckline
ハイネック | with a high neckline
### 衣服形状 collar 襟の形
丸襟 | with a rounded collar
立ち襟 | with a stand collar
シャツ襟 | with a pointed shirt collar
セーラー襟 | with a sailor collar
フリル襟 | with a ruffled collar
開襟 | with an open collar
### 衣服形状 sleeve 袖丈
袖なし | sleeveless
半袖 | with short sleeves
五分袖 | with elbow-length sleeves
七分袖 | with three-quarter-length sleeves
長袖 | with long sleeves
手が隠れる長さ | with sleeves extending over the hands
### 衣服形状 sleeveShape 袖の形
細身 | with fitted sleeves
ふんわり（パフ袖） | with puffed sleeves
釣鐘型（ベル袖） | with bell-shaped sleeves
広がる袖 | with flared sleeves
ゆったり | with loose sleeves
袖口を絞る | with gathered cuffs
### 衣服形状 length 丈
短め | with a short hemline
腰丈 | ending at the hips
膝丈 | ending at the knees
ふくらはぎ丈 | ending at mid-calf
足首丈 | ending at the ankles
床丈 | reaching the floor
### 衣服形状 fit シルエット
ぴったり | closely fitted
標準 | regular-fitting
ゆったり | loosely fitted
オーバーサイズ | oversized
Aライン | with an A-line silhouette
フレア | with a flared silhouette
### 衣服形状 waist 腰の位置
高め | with a high waistline
標準 | with a mid-rise waistline
低め | with a low waistline
### 衣服形状 strap 肩紐・留め方
細い肩紐 | with thin shoulder straps
太い肩紐 | with wide shoulder straps
肩紐なし | with a strapless neckline
首掛け | with a halter-neck strap
背面交差 | with crossed back straps
レーサーバック | with a racerback
### 衣服形状 back 背面形状
標準 | with a regular back
背面にファスナー | with a rear zipper
交差ストラップ | with crossed straps at the back
低い背面 | with a low-cut back
### 衣服形状 surface 質感
つや消し | with a matte finish
控えめな光沢 | with a subtle sheen
光沢 | with a glossy finish
編み目 | with a visible knitted texture
起毛 | with a brushed texture
エナメル調 | with a patent-like finish
### 衣服形状 toe つま先
丸い | with rounded toes
四角い | with square toes
尖った | with pointed toes
開いている | with open toes
### 衣服形状 heel ヒール形状
平ら | with flat heels
太い | with block heels
細い | with slim heels
ピンヒール | with stiletto heels
ウェッジ | with wedge heels
### 衣服形状 heelHeight ヒール高さ
低い | with low heels
中くらい | with medium-height heels
高い | with high heels
### 衣服形状 sole 靴底
薄い | with thin soles
厚底 | with thick platform soles
ゴム底 | with rubber soles
凹凸のある底 | with treaded soles
### 衣服形状 shoeFastening 留め具・装飾
靴紐 | with laces
バックル | with buckle fastenings
面ファスナー | with hook-and-loop straps
ファスナー | with zippers
足首ストラップ | with ankle straps
飾りリボン | with decorative bows
### 衣服形状 sockLength 靴下・履き口の丈
くるぶし | ending at the ankles
ふくらはぎ | ending at mid-calf
膝下 | ending just below the knees
膝上 | ending above the knees
太もも | ending high on the thighs
### 衣服形状 leftSleeveState 左袖の状態
肘までまくる | with the left sleeve rolled up to the elbow
手首までまくる | with the left sleeve rolled toward the wrist
袖口を開ける | with the left cuff unbuttoned
手を隠す | with the left sleeve covering the hand
### 衣服形状 rightSleeveState 右袖の状態
肘までまくる | with the right sleeve rolled up to the elbow
手首までまくる | with the right sleeve rolled toward the wrist
袖口を開ける | with the right cuff unbuttoned
手を隠す | with the right sleeve covering the hand
### 着用状態（ID | 日本語）
normal | 通常着用
off | 脱いでいる
half | 半脱ぎ
heel | かかとだけ脱ぐ
open | 前を開ける
closed | 閉じる
rolled | 袖まくり
loose | 緩める
unfastened | 留め具を外す
shoulder | 肩からずらす
held | 手に持つ
untied | 靴紐をほどく
tucked | 裾を入れる
untucked | 裾を出す
fronttuck | 前だけ裾を入れる
draped | 袖を通さず羽織る
cuffed | 裾を折り返す
insideboots | 裾をブーツに入れる
unbuttonedcuff | 袖口を開ける
custom | 自由設定
### 装着位置 head
頭頂部 | on the crown
左前髪 | on the left side of the bangs
右前髪 | on the right side of the bangs
左側頭部 | on the left side of the head
右側頭部 | on the right side of the head
後頭部 | at the back of the head
左右の結び目 | at the base of each ponytail
左耳 | on the left ear
右耳 | on the right ear
両耳 | one on each ear
### 装着位置 neck
首元 | around the neck
胸元 | at the front of the collar
左側 | on the left side of the collar
右側 | on the right side of the collar
### 装着位置 top
上半身 | on the upper body
### 装着位置 outer
上半身 | over the upper body
肩掛け | draped over the shoulders
### 装着位置 bottom
腰 | at the waist
左腰 | on the left side of the waist
右腰 | on the right side of the waist
背面 | at the back of the waist
スカート左右 | on both sides of the skirt
### 装着位置 overlay
正面 | over the front of the skirt
腰 | at the waist
左腰 | on the left side of the waist
右腰 | on the right side of the waist
背面 | at the back of the waist
胸元 | on the chest
スカート左右 | on both sides of the skirt
### 装着位置 arms
左腕 | on the left arm
右腕 | on the right arm
両腕 | on both arms
左手首 | on the left wrist
右手首 | on the right wrist
両手首 | on both wrists
左手 | on the left hand
右手 | on the right hand
### 装着位置 legs
左脚 | on the left leg
右脚 | on the right leg
両脚 | on both legs
太もも | around the thigh
足首 | around the ankle
### 装着位置 feet
左足 | on the left foot
右足 | on the right foot
両足 | on both feet
### 装着位置 legAccessory
左足首 | around the left ankle
右足首 | around the right ankle
両足首 | around both ankles
左太もも | around the left thigh
右太もも | around the right thigh
### 装着位置 innerTop
上半身 | on the upper body
### 装着位置 innerBottom
下半身 | on the lower body
### 装着位置 accessory
左肩 | on the left shoulder
右肩 | on the right shoulder
胸元 | on the chest
腰 | at the waist
左手 | in the left hand
右手 | in the right hand

## v0.8.0 任意追加キー

character の extra（英文自由記述）、extraEnabled（boolean）、negative08（英文）、negativeEnabled08（boolean）、charUser08（配列: id, name, ja, en, enabled）。省略可。
