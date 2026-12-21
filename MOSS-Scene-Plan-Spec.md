# MOSS-Image CharaStage Studio v0.7.0 — AI用シーン作成仕様書

## AIへの指示
ユーザーの希望するシーンを、以下のJSON形式で作成してください。説明やMarkdownを付けず、JSONだけ返してください。キャラクターの外見・衣装は変更せず、選択済みキャラクターに対してシーン指定のみを行います。下記の登録IDを使い、完全一致がなければ妥当な類似項目を、似た物がなければ空文字または空配列を使います。存在しないIDは生成しないでください。
現在の対象スロット：未選択（先にHTMLでキャラを選択してください。下例はAの例）
スロットは実際のA～Zに対応し、各対象を必ず1回指定します。登録名・衣装・設定・Seedなどは書き込まないでください。シーン選択を置換しますが、外部項目とユーザー定義の登録・選択は維持します。

## JSON形式
```json
{
  "format": "moss-scene-plan",
  "version": 1,
  "characters": [
    {
      "slot": "A",
      "expression": "",
      "pose": "",
      "position": "",
      "locationActions": [],
      "status": [],
      "extra": "",
      "extraEnabled": true
    }
  ],
  "scene": {
    "camera": [],
    "framing": "",
    "background": "",
    "time": "",
    "lighting": [],
    "style": [],
    "effect": [],
    "detail": []
  },
  "interactions": [],
  "imageTexts": [],
  "centerCharacter": false,
  "extra": "",
  "extraEnabled": true
}
```

## フィールド
- characters[].expression / pose / position：各ID1件（未指定は空文字）。locationActions：ID配列。status：[{"kind":"状態ID","degree":"mild|moderate|strong または空文字","location":"部位の英語","extra":"追加英文"}]。extra は任意の追加英文。
- scene.camera：方向・高さ・傾き・レンズ効果は各1件。v04cam_ の方向には高さも含まれるため旧高さ指定と併用しない。framing / background / time は各1件、style / effect / detail は複数可。
- lighting：[{"kind":"光源ID","direction":[x,y,z],"strength":"soft|moderate|strong または空文字","color":"RGB(255, 255, 255)"}]。directionはnullまたは各整数 -1/0/1。x正＝人物の左、y正＝上、z正＝正面。xとzを同時に0にはできません。
- interactions：[{"kind":"複数人行動ID","actor":"A","targets":["B"],"extra":""}]。必要人数を満たし、2・3人行動はその人数のみ。4人以上の項目は表の必要人数以上。
- centerCharacter：trueでAを中心人物に指定（3人以上）。
- imageTexts：[{"text":"実際に描く文字","cells":[3,7,11],"color":"RGB(0, 0, 0)","outline":"","size":"medium","font":"sans-serif lettering","direction":"vertical top-to-bottom","mirror":"none","bubble":"speech","speaker":"A","rotation":0,"bubbleFill":"RGB(255, 255, 255)","bubbleTransparency":0,"textTransparency":0,"outlineTransparency":0}]。cellsは左上0から行優先、隣接する0～15。speakerは対象スロット又は空文字。透過率0=不透明、100=透明。
- 文字サイズ：small, medium, large, very large
 - 書体：sans-serif lettering, bold sans-serif lettering, Mincho-style serif lettering, serif lettering, handwritten lettering, brush calligraphy, rounded lettering, pixel lettering, decorative lettering
 - 書字方向：horizontal left-to-right, vertical top-to-bottom
 - 反転：none, horizontal, vertical
 - 吹き出し：none=吹き出しなし, speech=楕円形, caption=長方形（説明枠）, rounded=角丸長方形, shout=ギザギザ（叫び）, burst=トゲトゲ（驚き）, thought=雲形（心の声）, wavy=波形（震え声）, whisper=破線（ささやき）, focus=集中線, dark=黒地・白文字, machine=機械音声風

## 登録ID一覧（ID | 日本語 | 英文）

### camera：カメラ角度
| ID | 日本語 | 英文 |
|---|---|---|
| eye | 目線の高さ | The camera is positioned at eye level. |
| low | 少し下から | The camera looks slightly upward from a low angle. |
| floor | 地面すれすれから | The camera is positioned at ground level and looks upward from below. |
| high | 少し上から | The camera looks downward from a slightly elevated angle. |
| overhead | 真上から | A top-down overhead view with the camera directly above the subject. |
| bird | 上空から | An elevated bird’s-eye view looking steeply downward. |
| diagonal | 斜めから | The camera views the subject from an oblique three-quarter angle. |
| dutch | 傾いた画面 | The camera is tilted to create a Dutch-angle composition. |
| front | 正面 | The camera faces the subject directly from the front. |
| profile | 真横 | The camera views the subject in profile. |
| rear | 背面 | The camera views the subject from behind. |
| rear3q | 斜め後ろ | The camera views the subject from a rear three-quarter angle. |
| tilt-left-15 | 左傾き 15° | The camera is rolled 15 degrees counterclockwise to create a tilted composition. |
| tilt-left-30 | 左傾き 30° | The camera is rolled 30 degrees counterclockwise to create a tilted composition. |
| tilt-left-45 | 左傾き 45° | The camera is rolled 45 degrees counterclockwise to create a tilted composition. |
| tilt-left-60 | 左傾き 60° | The camera is rolled 60 degrees counterclockwise to create a tilted composition. |
| tilt-right-15 | 右傾き 15° | The camera is rolled 15 degrees clockwise to create a tilted composition. |
| tilt-right-30 | 右傾き 30° | The camera is rolled 30 degrees clockwise to create a tilted composition. |
| tilt-right-45 | 右傾き 45° | The camera is rolled 45 degrees clockwise to create a tilted composition. |
| tilt-right-60 | 右傾き 60° | The camera is rolled 60 degrees clockwise to create a tilted composition. |
| sc104_over_shoulder | 肩越し | Frame the scene over the shoulder of a character in the foreground. |
| sc104_pov | 一人称視点 | Show the scene from the viewing character's own eye-level perspective. |
| sc104_underneath | 真下から | The camera looks straight upward from directly beneath the subject. |
| sc104_floor_side | 床の高さから横向き | The camera is positioned at floor level and points horizontally across the scene. |
| sc104_street_level_wide | 広角視点 | Use a wide-angle lens with a broad field of view and pronounced perspective. |
| sc104_telephoto | 望遠視点 | Use a long focal-length lens, compressing the apparent distance between subject and background. |
| sc104_fisheye | 魚眼視点 | Use an ultra-wide fisheye lens with conspicuous curved perspective distortion. |
| sc104_isometric | 等角投影風 | Use a fixed elevated diagonal viewpoint with nearly parallel perspective lines. |
| sc104_through_window | 窓越し | The viewpoint looks through a window into the scene. |
| v04cam_front_0_0 | 正面 左大きく斜め・非常に高い位置 | The camera views the character from the front, offset 45 degrees toward the left, from a very high angle, looking steeply downward. |
| v04cam_front_1_0 | 正面 左斜め・非常に高い位置 | The camera views the character from the front, offset 22.5 degrees toward the left, from a very high angle, looking steeply downward. |
| v04cam_front_2_0 | 正面 ・非常に高い位置 | The camera views the character from the front, from a very high angle, looking steeply downward. |
| v04cam_front_3_0 | 正面 右斜め・非常に高い位置 | The camera views the character from the front, offset 22.5 degrees toward the right, from a very high angle, looking steeply downward. |
| v04cam_front_4_0 | 正面 右大きく斜め・非常に高い位置 | The camera views the character from the front, offset 45 degrees toward the right, from a very high angle, looking steeply downward. |
| v04cam_front_0_1 | 正面 左大きく斜め・高い位置 | The camera views the character from the front, offset 45 degrees toward the left, from a high angle, looking downward. |
| v04cam_front_1_1 | 正面 左斜め・高い位置 | The camera views the character from the front, offset 22.5 degrees toward the left, from a high angle, looking downward. |
| v04cam_front_2_1 | 正面 ・高い位置 | The camera views the character from the front, from a high angle, looking downward. |
| v04cam_front_3_1 | 正面 右斜め・高い位置 | The camera views the character from the front, offset 22.5 degrees toward the right, from a high angle, looking downward. |
| v04cam_front_4_1 | 正面 右大きく斜め・高い位置 | The camera views the character from the front, offset 45 degrees toward the right, from a high angle, looking downward. |
| v04cam_front_0_2 | 正面 左大きく斜め・目線の高さ | The camera views the character from the front, offset 45 degrees toward the left, at eye level. |
| v04cam_front_1_2 | 正面 左斜め・目線の高さ | The camera views the character from the front, offset 22.5 degrees toward the left, at eye level. |
| v04cam_front_2_2 | 正面 ・目線の高さ | The camera views the character from the front, at eye level. |
| v04cam_front_3_2 | 正面 右斜め・目線の高さ | The camera views the character from the front, offset 22.5 degrees toward the right, at eye level. |
| v04cam_front_4_2 | 正面 右大きく斜め・目線の高さ | The camera views the character from the front, offset 45 degrees toward the right, at eye level. |
| v04cam_front_0_3 | 正面 左大きく斜め・低い位置 | The camera views the character from the front, offset 45 degrees toward the left, from a low angle, looking upward. |
| v04cam_front_1_3 | 正面 左斜め・低い位置 | The camera views the character from the front, offset 22.5 degrees toward the left, from a low angle, looking upward. |
| v04cam_front_2_3 | 正面 ・低い位置 | The camera views the character from the front, from a low angle, looking upward. |
| v04cam_front_3_3 | 正面 右斜め・低い位置 | The camera views the character from the front, offset 22.5 degrees toward the right, from a low angle, looking upward. |
| v04cam_front_4_3 | 正面 右大きく斜め・低い位置 | The camera views the character from the front, offset 45 degrees toward the right, from a low angle, looking upward. |
| v04cam_front_0_4 | 正面 左大きく斜め・地面すれすれ | The camera views the character from the front, offset 45 degrees toward the left, from near floor level, looking steeply upward. |
| v04cam_front_1_4 | 正面 左斜め・地面すれすれ | The camera views the character from the front, offset 22.5 degrees toward the left, from near floor level, looking steeply upward. |
| v04cam_front_2_4 | 正面 ・地面すれすれ | The camera views the character from the front, from near floor level, looking steeply upward. |
| v04cam_front_3_4 | 正面 右斜め・地面すれすれ | The camera views the character from the front, offset 22.5 degrees toward the right, from near floor level, looking steeply upward. |
| v04cam_front_4_4 | 正面 右大きく斜め・地面すれすれ | The camera views the character from the front, offset 45 degrees toward the right, from near floor level, looking steeply upward. |
| v04cam_rear_0_0 | 背面 左大きく斜め・非常に高い位置 | The camera views the character from behind, offset 45 degrees toward the left, from a very high angle, looking steeply downward. |
| v04cam_rear_1_0 | 背面 左斜め・非常に高い位置 | The camera views the character from behind, offset 22.5 degrees toward the left, from a very high angle, looking steeply downward. |
| v04cam_rear_2_0 | 背面 ・非常に高い位置 | The camera views the character from behind, from a very high angle, looking steeply downward. |
| v04cam_rear_3_0 | 背面 右斜め・非常に高い位置 | The camera views the character from behind, offset 22.5 degrees toward the right, from a very high angle, looking steeply downward. |
| v04cam_rear_4_0 | 背面 右大きく斜め・非常に高い位置 | The camera views the character from behind, offset 45 degrees toward the right, from a very high angle, looking steeply downward. |
| v04cam_rear_0_1 | 背面 左大きく斜め・高い位置 | The camera views the character from behind, offset 45 degrees toward the left, from a high angle, looking downward. |
| v04cam_rear_1_1 | 背面 左斜め・高い位置 | The camera views the character from behind, offset 22.5 degrees toward the left, from a high angle, looking downward. |
| v04cam_rear_2_1 | 背面 ・高い位置 | The camera views the character from behind, from a high angle, looking downward. |
| v04cam_rear_3_1 | 背面 右斜め・高い位置 | The camera views the character from behind, offset 22.5 degrees toward the right, from a high angle, looking downward. |
| v04cam_rear_4_1 | 背面 右大きく斜め・高い位置 | The camera views the character from behind, offset 45 degrees toward the right, from a high angle, looking downward. |
| v04cam_rear_0_2 | 背面 左大きく斜め・目線の高さ | The camera views the character from behind, offset 45 degrees toward the left, at eye level. |
| v04cam_rear_1_2 | 背面 左斜め・目線の高さ | The camera views the character from behind, offset 22.5 degrees toward the left, at eye level. |
| v04cam_rear_2_2 | 背面 ・目線の高さ | The camera views the character from behind, at eye level. |
| v04cam_rear_3_2 | 背面 右斜め・目線の高さ | The camera views the character from behind, offset 22.5 degrees toward the right, at eye level. |
| v04cam_rear_4_2 | 背面 右大きく斜め・目線の高さ | The camera views the character from behind, offset 45 degrees toward the right, at eye level. |
| v04cam_rear_0_3 | 背面 左大きく斜め・低い位置 | The camera views the character from behind, offset 45 degrees toward the left, from a low angle, looking upward. |
| v04cam_rear_1_3 | 背面 左斜め・低い位置 | The camera views the character from behind, offset 22.5 degrees toward the left, from a low angle, looking upward. |
| v04cam_rear_2_3 | 背面 ・低い位置 | The camera views the character from behind, from a low angle, looking upward. |
| v04cam_rear_3_3 | 背面 右斜め・低い位置 | The camera views the character from behind, offset 22.5 degrees toward the right, from a low angle, looking upward. |
| v04cam_rear_4_3 | 背面 右大きく斜め・低い位置 | The camera views the character from behind, offset 45 degrees toward the right, from a low angle, looking upward. |
| v04cam_rear_0_4 | 背面 左大きく斜め・地面すれすれ | The camera views the character from behind, offset 45 degrees toward the left, from near floor level, looking steeply upward. |
| v04cam_rear_1_4 | 背面 左斜め・地面すれすれ | The camera views the character from behind, offset 22.5 degrees toward the left, from near floor level, looking steeply upward. |
| v04cam_rear_2_4 | 背面 ・地面すれすれ | The camera views the character from behind, from near floor level, looking steeply upward. |
| v04cam_rear_3_4 | 背面 右斜め・地面すれすれ | The camera views the character from behind, offset 22.5 degrees toward the right, from near floor level, looking steeply upward. |
| v04cam_rear_4_4 | 背面 右大きく斜め・地面すれすれ | The camera views the character from behind, offset 45 degrees toward the right, from near floor level, looking steeply upward. |
| v04cam_left_0_0 | 左側 左大きく斜め・非常に高い位置 | The camera views the character from the character’s left side, offset 45 degrees toward the left, from a very high angle, looking steeply downward. |
| v04cam_left_1_0 | 左側 左斜め・非常に高い位置 | The camera views the character from the character’s left side, offset 22.5 degrees toward the left, from a very high angle, looking steeply downward. |
| v04cam_left_2_0 | 左側 ・非常に高い位置 | The camera views the character from the character’s left side, from a very high angle, looking steeply downward. |
| v04cam_left_3_0 | 左側 右斜め・非常に高い位置 | The camera views the character from the character’s left side, offset 22.5 degrees toward the right, from a very high angle, looking steeply downward. |
| v04cam_left_4_0 | 左側 右大きく斜め・非常に高い位置 | The camera views the character from the character’s left side, offset 45 degrees toward the right, from a very high angle, looking steeply downward. |
| v04cam_left_0_1 | 左側 左大きく斜め・高い位置 | The camera views the character from the character’s left side, offset 45 degrees toward the left, from a high angle, looking downward. |
| v04cam_left_1_1 | 左側 左斜め・高い位置 | The camera views the character from the character’s left side, offset 22.5 degrees toward the left, from a high angle, looking downward. |
| v04cam_left_2_1 | 左側 ・高い位置 | The camera views the character from the character’s left side, from a high angle, looking downward. |
| v04cam_left_3_1 | 左側 右斜め・高い位置 | The camera views the character from the character’s left side, offset 22.5 degrees toward the right, from a high angle, looking downward. |
| v04cam_left_4_1 | 左側 右大きく斜め・高い位置 | The camera views the character from the character’s left side, offset 45 degrees toward the right, from a high angle, looking downward. |
| v04cam_left_0_2 | 左側 左大きく斜め・目線の高さ | The camera views the character from the character’s left side, offset 45 degrees toward the left, at eye level. |
| v04cam_left_1_2 | 左側 左斜め・目線の高さ | The camera views the character from the character’s left side, offset 22.5 degrees toward the left, at eye level. |
| v04cam_left_2_2 | 左側 ・目線の高さ | The camera views the character from the character’s left side, at eye level. |
| v04cam_left_3_2 | 左側 右斜め・目線の高さ | The camera views the character from the character’s left side, offset 22.5 degrees toward the right, at eye level. |
| v04cam_left_4_2 | 左側 右大きく斜め・目線の高さ | The camera views the character from the character’s left side, offset 45 degrees toward the right, at eye level. |
| v04cam_left_0_3 | 左側 左大きく斜め・低い位置 | The camera views the character from the character’s left side, offset 45 degrees toward the left, from a low angle, looking upward. |
| v04cam_left_1_3 | 左側 左斜め・低い位置 | The camera views the character from the character’s left side, offset 22.5 degrees toward the left, from a low angle, looking upward. |
| v04cam_left_2_3 | 左側 ・低い位置 | The camera views the character from the character’s left side, from a low angle, looking upward. |
| v04cam_left_3_3 | 左側 右斜め・低い位置 | The camera views the character from the character’s left side, offset 22.5 degrees toward the right, from a low angle, looking upward. |
| v04cam_left_4_3 | 左側 右大きく斜め・低い位置 | The camera views the character from the character’s left side, offset 45 degrees toward the right, from a low angle, looking upward. |
| v04cam_left_0_4 | 左側 左大きく斜め・地面すれすれ | The camera views the character from the character’s left side, offset 45 degrees toward the left, from near floor level, looking steeply upward. |
| v04cam_left_1_4 | 左側 左斜め・地面すれすれ | The camera views the character from the character’s left side, offset 22.5 degrees toward the left, from near floor level, looking steeply upward. |
| v04cam_left_2_4 | 左側 ・地面すれすれ | The camera views the character from the character’s left side, from near floor level, looking steeply upward. |
| v04cam_left_3_4 | 左側 右斜め・地面すれすれ | The camera views the character from the character’s left side, offset 22.5 degrees toward the right, from near floor level, looking steeply upward. |
| v04cam_left_4_4 | 左側 右大きく斜め・地面すれすれ | The camera views the character from the character’s left side, offset 45 degrees toward the right, from near floor level, looking steeply upward. |
| v04cam_right_0_0 | 右側 左大きく斜め・非常に高い位置 | The camera views the character from the character’s right side, offset 45 degrees toward the left, from a very high angle, looking steeply downward. |
| v04cam_right_1_0 | 右側 左斜め・非常に高い位置 | The camera views the character from the character’s right side, offset 22.5 degrees toward the left, from a very high angle, looking steeply downward. |
| v04cam_right_2_0 | 右側 ・非常に高い位置 | The camera views the character from the character’s right side, from a very high angle, looking steeply downward. |
| v04cam_right_3_0 | 右側 右斜め・非常に高い位置 | The camera views the character from the character’s right side, offset 22.5 degrees toward the right, from a very high angle, looking steeply downward. |
| v04cam_right_4_0 | 右側 右大きく斜め・非常に高い位置 | The camera views the character from the character’s right side, offset 45 degrees toward the right, from a very high angle, looking steeply downward. |
| v04cam_right_0_1 | 右側 左大きく斜め・高い位置 | The camera views the character from the character’s right side, offset 45 degrees toward the left, from a high angle, looking downward. |
| v04cam_right_1_1 | 右側 左斜め・高い位置 | The camera views the character from the character’s right side, offset 22.5 degrees toward the left, from a high angle, looking downward. |
| v04cam_right_2_1 | 右側 ・高い位置 | The camera views the character from the character’s right side, from a high angle, looking downward. |
| v04cam_right_3_1 | 右側 右斜め・高い位置 | The camera views the character from the character’s right side, offset 22.5 degrees toward the right, from a high angle, looking downward. |
| v04cam_right_4_1 | 右側 右大きく斜め・高い位置 | The camera views the character from the character’s right side, offset 45 degrees toward the right, from a high angle, looking downward. |
| v04cam_right_0_2 | 右側 左大きく斜め・目線の高さ | The camera views the character from the character’s right side, offset 45 degrees toward the left, at eye level. |
| v04cam_right_1_2 | 右側 左斜め・目線の高さ | The camera views the character from the character’s right side, offset 22.5 degrees toward the left, at eye level. |
| v04cam_right_2_2 | 右側 ・目線の高さ | The camera views the character from the character’s right side, at eye level. |
| v04cam_right_3_2 | 右側 右斜め・目線の高さ | The camera views the character from the character’s right side, offset 22.5 degrees toward the right, at eye level. |
| v04cam_right_4_2 | 右側 右大きく斜め・目線の高さ | The camera views the character from the character’s right side, offset 45 degrees toward the right, at eye level. |
| v04cam_right_0_3 | 右側 左大きく斜め・低い位置 | The camera views the character from the character’s right side, offset 45 degrees toward the left, from a low angle, looking upward. |
| v04cam_right_1_3 | 右側 左斜め・低い位置 | The camera views the character from the character’s right side, offset 22.5 degrees toward the left, from a low angle, looking upward. |
| v04cam_right_2_3 | 右側 ・低い位置 | The camera views the character from the character’s right side, from a low angle, looking upward. |
| v04cam_right_3_3 | 右側 右斜め・低い位置 | The camera views the character from the character’s right side, offset 22.5 degrees toward the right, from a low angle, looking upward. |
| v04cam_right_4_3 | 右側 右大きく斜め・低い位置 | The camera views the character from the character’s right side, offset 45 degrees toward the right, from a low angle, looking upward. |
| v04cam_right_0_4 | 右側 左大きく斜め・地面すれすれ | The camera views the character from the character’s right side, offset 45 degrees toward the left, from near floor level, looking steeply upward. |
| v04cam_right_1_4 | 右側 左斜め・地面すれすれ | The camera views the character from the character’s right side, offset 22.5 degrees toward the left, from near floor level, looking steeply upward. |
| v04cam_right_2_4 | 右側 ・地面すれすれ | The camera views the character from the character’s right side, from near floor level, looking steeply upward. |
| v04cam_right_3_4 | 右側 右斜め・地面すれすれ | The camera views the character from the character’s right side, offset 22.5 degrees toward the right, from near floor level, looking steeply upward. |
| v04cam_right_4_4 | 右側 右大きく斜め・地面すれすれ | The camera views the character from the character’s right side, offset 45 degrees toward the right, from near floor level, looking steeply upward. |
| v04cam_top | 真上 | The camera looks straight down from directly above. |
| v04cam_bottom | 真下 | The camera looks straight upward from directly below. |

### framing：画面範囲
| ID | 日本語 | 英文 |
|---|---|---|
| full | 全身 | The entire body is visible from the top of the head to the tips of the feet, with comfortable margins around the figure. |
| upper | 上半身 | An upper-body composition showing the head and torso. |
| bust | バストアップ | A medium close-up framing the head and shoulders. |
| face | 顔のアップ | A close-up composition centered on the face. |
| wide | 引きの画 | A wide shot showing the subjects and their surrounding environment. |
| knees | 膝上 | A composition framing the subject from the head to the knees. |
| waist | 腰上 | A waist-up composition. |
| extreme | 極端なアップ | An extreme close-up emphasizing a small detail. |
| longshot | 遠景 | A distant long shot with the subject small in the environment. |
| sc104_thigh_up | 太もも中ほどから上 | Frame the subject from mid-thigh to the head. |
| sc104_eyes_only | 目元のアップ | Frame the eyes and brows tightly, emphasizing their expression. |
| sc104_hands_only | 手元のアップ | Frame the hands and the objects they are interacting with closely. |
| sc104_shoes_only | 足元のアップ | Compose a close view of the feet and footwear. |
| sc104_negative_space | 大きな余白 | Leave generous empty space around the main subject. |

### background：背景・場所
| ID | 日本語 | 英文 |
|---|---|---|
| room | 室内 | The scene takes place in a detailed indoor room. |
| office | 執務室 | The scene takes place in a refined office with a large wooden desk. |
| street | 街中 | The scene takes place on an urban street with detailed surroundings. |
| park | 公園 | The scene takes place in a green park with trees and pathways. |
| forest | 森 | The scene takes place in a lush forest surrounded by tall trees. |
| plain | 無地背景 | The backdrop is a simple, evenly colored studio background. |
| bedroom | 寝室 | The scene takes place in a quiet bedroom with a neatly made bed. |
| living | リビング | The scene takes place in a furnished living room. |
| kitchen | キッチン | The scene takes place in a bright kitchen. |
| cafe | 喫茶店 | The scene takes place in a cozy cafe. |
| classroom | 教室 | The scene takes place in a classroom with rows of desks and large windows. |
| library | 図書館 | The scene takes place in a library lined with bookshelves. |
| station | 駅 | The scene takes place on a railway platform. |
| beach | 海辺 | The scene takes place on a sandy beach beside the sea. |
| mountain | 山 | The scene takes place in a mountainous landscape. |
| garden | 庭園 | The scene takes place in a flower garden. |
| shrine | 神社 | The scene takes place at a shrine surrounded by trees. |
| snowfield | 雪原 | The scene takes place in a snow-covered landscape. |
| alley | 路地 | The scene takes place in a narrow urban alley. |
| balcony | バルコニー | The scene takes place on an outdoor balcony. |
| sc104_mansion_hall | 洋館の大広間 | The scene takes place in a grand mansion hall with tall windows and ornate architectural details. |
| sc104_mansion_corridor | 洋館の廊下 | The scene takes place in a long mansion corridor with elegant wall paneling. |
| sc104_mansion_stair | 洋館の階段 | The scene takes place by a sweeping staircase with decorative railings. |
| sc104_ballroom | 舞踏会場 | The scene takes place in a spacious ballroom with chandeliers and a polished dance floor. |
| sc104_dining_room | ダイニングルーム | The scene takes place in a dining room with a table, chairs and a furnished interior. |
| sc104_washitsu | 和室 | The scene takes place in a traditional Japanese room with tatami and shoji screens. |
| sc104_engawa | 縁側 | The scene takes place on a wooden Japanese veranda facing a garden. |
| sc104_bathroom | 洗面所 | The scene takes place in a tiled washroom with a basin and mirror. |
| sc104_dressing_room | 更衣室 | The scene takes place in a dressing room with lockers and benches. |
| sc104_laundry_room | ランドリールーム | The scene takes place near washing machines and shelves of folded laundry. |
| sc104_attic | 屋根裏部屋 | The scene takes place in an attic with sloping rafters and storage boxes. |
| sc104_workshop | 工房 | The scene takes place in a workshop furnished with workbenches and tools. |
| sc104_lab | 研究室 | The scene takes place in a modern research laboratory with instruments and workstations. |
| sc104_hospital_room | 病室 | The scene takes place in a clean hospital room with a bed and medical furnishings. |
| sc104_gymnasium | 体育館 | The scene takes place inside a gymnasium with a marked wooden court. |
| sc104_school_corridor | 学校の廊下 | The scene takes place in a bright school hallway with classroom doors. |
| sc104_school_rooftop | 学校の屋上 | The scene takes place on a fenced school rooftop overlooking the neighborhood. |
| sc104_restaurant | レストラン | The scene takes place in a restaurant with neatly arranged tables and chairs. |
| sc104_convenience | コンビニ | The scene takes place in a convenience store lined with illuminated product shelves. |
| sc104_supermarket | スーパー | The scene takes place in a supermarket aisle with shelves and shopping displays. |
| sc104_bookstore | 書店 | The scene takes place in a bookstore surrounded by shelves of books. |
| sc104_aquarium | 水族館 | The scene takes place beside a large aquarium tank with swimming fish. |
| sc104_museum | 美術館 | The scene takes place in a quiet art gallery with framed artworks and exhibition lighting. |
| sc104_theater | 劇場 | The scene takes place in a theater with rows of seats and a curtained stage. |
| sc104_stage | ステージ | The scene takes place on a performance stage with a visible backdrop. |
| sc104_train_inside | 電車内 | The scene takes place inside a passenger train with seats, windows and overhead handrails. |
| sc104_bus_inside | バス車内 | The scene takes place inside a city bus with passenger seats and large windows. |
| sc104_airport | 空港 | The scene takes place in a spacious airport terminal with departure gates. |
| sc104_shopping_arcade | 商店街 | The scene takes place along a covered shopping arcade lined with storefronts. |
| sc104_night_market | 屋台街 | The scene takes place among outdoor market stalls and food stands. |
| sc104_amusement_park | 遊園地 | The scene takes place in an amusement park with colorful rides and attractions. |
| sc104_zoo | 動物園 | The scene takes place on a zoo walkway beside animal enclosures. |
| sc104_riverbank | 川辺 | The scene takes place along a riverbank with flowing water. |
| sc104_lakeside | 湖畔 | The scene takes place beside a calm lake surrounded by scenery. |
| sc104_waterfall | 滝 | The scene takes place near a waterfall cascading over rocks. |
| sc104_bamboo_forest | 竹林 | The scene takes place along a path through tall bamboo. |
| sc104_cherry_avenue | 桜並木 | The scene takes place on a walkway lined with flowering cherry trees. |
| sc104_flower_field | 花畑 | The scene takes place in a broad field of flowers. |
| sc104_farmland | 田園 | The scene takes place amid agricultural fields and distant rural buildings. |
| sc104_desert | 砂漠 | The scene takes place in a desert of rolling sand dunes. |
| sc104_grassland | 草原 | The scene takes place in an expansive open grassland. |
| sc104_cave | 洞窟 | The scene takes place inside a rocky cave. |
| sc104_snowy_town | 雪の街 | The scene takes place on a town street covered with snow. |
| sc104_castle | 古城 | The scene takes place at an old stone castle. |
| sc104_ruins | 遺跡 | The scene takes place among weathered historic ruins. |
| sc104_greenhouse | 温室 | The scene takes place inside a glass greenhouse full of plants. |
| sc104_space_station | 宇宙ステーション | The scene takes place inside a futuristic space station. |
| sc104_underwater | 水中 | The scene takes place underwater, with light filtering through the water. |
| sc104_cloudscape | 雲の上 | The scene takes place high above a vast layer of clouds. |
| sc104_gradient | グラデーション背景 | Use a smooth gradient backdrop with no distinct environment. |
| sc104_patterned | 模様背景 | Use a decorative repeating-pattern backdrop. |
| sc120_entryway | 玄関 | The scene takes place in a Japanese home entryway with a shoe cabinet and a recessed entrance floor. |
| sc120_childroom | 子供部屋 | The scene takes place in a colorful children's bedroom with toys and a small desk. |
| sc120_study | 書斎 | The scene takes place in a private study with a writing desk and bookshelves. |
| sc120_bath | 浴室 | The scene takes place in a tiled bathroom with a bathtub. |
| sc120_shower | シャワールーム | The scene takes place in a tiled shower room with a glass partition and shower head. |
| sc120_basement | 地下室 | The scene takes place in a basement with exposed pipes and storage boxes. |
| sc120_garage | ガレージ | The scene takes place in a garage with a parked car and tools. |
| sc120_closet | クローゼット | The scene takes place in a walk-in closet with hanging clothes. |
| sc120_izakaya | 居酒屋 | The scene takes place in a cozy Japanese izakaya with wooden tables and paper lanterns. |
| sc120_bar | バー | The scene takes place in a dimly lit bar with a long counter and bottles. |
| sc120_family_restaurant | ファミレス | The scene takes place in a casual family restaurant with booth seating. |
| sc120_ramen | ラーメン屋 | The scene takes place in a ramen shop with a counter, stools and bowls. |
| sc120_sushi | 寿司屋 | The scene takes place in a sushi restaurant with a wooden sushi counter. |
| sc120_bakery | パン屋 | The scene takes place in a bakery with bread and pastry displays. |
| sc120_cafeteria | 食堂 | The scene takes place in a cafeteria with long tables and a serving counter. |
| sc120_foodcourt | フードコート | The scene takes place in a food court with multiple food stalls and shared tables. |
| sc120_department | デパート | The scene takes place in a department store with displays and escalators. |
| sc120_mall | ショッピングモール | The scene takes place in a spacious shopping mall with storefronts and an atrium. |
| sc120_pharmacy | 薬局 | The scene takes place in a pharmacy with shelves of packaged medicine. |
| sc120_florist | 花屋 | The scene takes place in a flower shop filled with bouquets and potted flowers. |
| sc120_clothes | 衣料品店 | The scene takes place in a clothing shop with racks of garments and mannequins. |
| sc120_electronics | 家電量販店 | The scene takes place in an electronics store with displays of televisions and appliances. |
| sc120_salon | 美容室 | The scene takes place in a hair salon with styling chairs and mirrors. |
| sc120_underground_mall | 地下街 | The scene takes place in an underground shopping concourse lined with shops. |
| sc120_infirmary | 保健室 | The scene takes place in a school infirmary with a cot, privacy curtain and medical cabinet. |
| sc120_staffroom | 職員室 | The scene takes place in a school staff room with rows of teachers' desks. |
| sc120_science | 理科室 | The scene takes place in a school science classroom with lab benches and glassware. |
| sc120_music | 音楽室 | The scene takes place in a school music room with a piano and music stands. |
| sc120_art | 美術室 | The scene takes place in a school art room with easels and paint supplies. |
| sc120_club | 部室 | The scene takes place in a school club room with a noticeboard and activity supplies. |
| sc120_schoolyard | 校庭 | The scene takes place in a schoolyard with an open dirt playground and school buildings. |
| sc120_school_entrance | 昇降口 | The scene takes place in a Japanese school entrance with rows of shoe lockers. |
| sc120_meeting | 会議室 | The scene takes place in a meeting room with a large conference table. |
| sc120_office_room | 事務所 | The scene takes place in an administrative office with desks, computers and filing cabinets. |
| sc120_factory | 工場 | The scene takes place in an industrial factory interior with machinery. |
| sc120_warehouse | 倉庫 | The scene takes place in a warehouse with stacked cartons and shelving. |
| sc120_exam | 診察室 | The scene takes place in a medical examination room with an examination couch and instruments. |
| sc120_post | 郵便局 | The scene takes place in a post office with service counters and mailing supplies. |
| sc120_cityhall | 市役所 | The scene takes place in a municipal office lobby with public service counters. |
| sc120_history_museum | 博物館 | The scene takes place in a history museum with glass display cases and artifacts. |
| sc120_arcade | ゲームセンター | The scene takes place in an arcade filled with illuminated game cabinets. |
| sc120_karaoke | カラオケ | The scene takes place in a private karaoke room with a sofa, microphones and a screen. |
| sc120_cinema | 映画館 | The scene takes place in a cinema auditorium with a large screen and rows of seats. |
| sc120_bowling | ボウリング場 | The scene takes place in a bowling alley with long lanes and pins. |
| sc120_billiards | ビリヤード場 | The scene takes place in a billiard hall with green pool tables. |
| sc120_concert | ライブ会場 | The scene takes place in a live music venue with a concert stage and spotlights. |
| sc120_wedding | 結婚式場 | The scene takes place in a wedding venue decorated with flowers and an aisle. |
| sc120_festival | 夏祭り | The scene takes place in a Japanese summer festival with colorful stalls and hanging lanterns. |
| sc120_hotelroom | ホテル客室 | The scene takes place in a hotel guest room with a neatly made bed and large windows. |
| sc120_hotellobby | ホテルロビー | The scene takes place in a hotel lobby with a reception desk and elegant seating. |
| sc120_ryokan | 旅館 | The scene takes place in a traditional Japanese inn with tatami rooms and shoji screens. |
| sc120_openbath | 露天風呂 | The scene takes place in an outdoor hot spring bath surrounded by rocks and greenery. |
| sc120_onsentown | 温泉街 | The scene takes place in a Japanese hot spring town with traditional inns and rising steam. |
| sc120_camp | キャンプ場 | The scene takes place in a campsite with pitched tents among trees. |
| sc120_observation | 展望台 | The scene takes place in an observation deck overlooking a wide landscape. |
| sc120_resort | リゾートホテル | The scene takes place in a resort hotel with palm trees and a landscaped pool. |
| sc120_busstop | バス停 | The scene takes place at a roadside bus stop with a shelter and timetable. |
| sc120_crossing | 踏切 | The scene takes place in a railway level crossing with tracks and striped barriers. |
| sc120_subway | 地下鉄駅 | The scene takes place in an underground subway platform with tiled walls and tracks. |
| sc120_shinkansen | 新幹線車内 | The scene takes place inside a Japanese high-speed train with forward-facing seats. |
| sc120_airplane | 飛行機内 | The scene takes place inside a passenger airplane cabin with oval windows and seat rows. |
| sc120_ship | 船内 | The scene takes place inside a passenger ship with portholes and seating. |
| sc120_harbor | 港 | The scene takes place at a harbor with moored boats and piers. |
| sc120_parking | 駐車場 | The scene takes place in a parking lot with marked spaces and parked cars. |
| sc120_residential | 住宅街 | The scene takes place in a quiet residential neighborhood with houses. |
| sc120_downtown | 繁華街 | The scene takes place in a bustling downtown street with shops and illuminated signs. |
| sc120_crosswalk | 横断歩道 | The scene takes place in a city pedestrian crossing with zebra stripes. |
| sc120_footbridge | 歩道橋 | The scene takes place in a pedestrian overpass above a city road. |
| sc120_tunnel | トンネル | The scene takes place in a road tunnel with lamps and a receding roadway. |
| sc120_countryroad | 田舎道 | The scene takes place in a rural road winding between fields. |
| sc120_bridge | 橋の上 | The scene takes place on a bridge overlooking a flowing river. |
| sc120_rooftop | ビルの屋上 | The scene takes place on the rooftop of a city building overlooking the skyline. |
| sc120_sunflower | ひまわり畑 | The scene takes place in a sunflower field filled with tall yellow flowers. |
| sc120_wheat | 小麦畑 | The scene takes place in a golden wheat field stretching to the horizon. |
| sc120_jungle | ジャングル | The scene takes place in a dense tropical jungle with broad leaves and vines. |
| sc120_wetland | 湿原 | The scene takes place in a wetland with reeds, shallow water and marsh grasses. |
| sc120_autumnforest | 紅葉の森 | The scene takes place in an autumn forest filled with red and golden foliage. |
| sc120_volcano | 火山 | The scene takes place in a volcanic landscape with a smoking volcanic peak. |
| sc120_glacier | 氷河 | The scene takes place in an icy glacier surrounded by snow-covered mountains. |
| sc120_gorge | 渓谷 | The scene takes place in a deep rocky gorge with a river far below. |
| sc120_pool | プール | The scene takes place in an outdoor swimming pool with clear blue water. |
| sc120_lap_pool | 競泳プール | The scene takes place in a competition swimming pool with marked lanes and starting blocks. |
| sc120_tennis | テニスコート | The scene takes place in a tennis court with a central net and painted lines. |
| sc120_baseball | 野球場 | The scene takes place in a baseball field with a dirt diamond and grassy outfield. |
| sc120_soccer | サッカー場 | The scene takes place in a soccer pitch with white markings and goalposts. |
| sc120_gym | トレーニングジム | The scene takes place in a fitness gym with exercise machines and free weights. |
| sc120_ice_rink | スケートリンク | The scene takes place in an ice-skating rink with smooth ice and side barriers. |
| sc120_ski | スキー場 | The scene takes place in a snowy ski resort with slopes and chairlifts. |
| sc120_throne | 王座の間 | The scene takes place in a majestic throne room with a throne and tall stone columns. |
| sc120_church | 教会 | The scene takes place in a church interior with stained-glass windows and pews. |
| sc120_magic_school | 魔法学校 | The scene takes place in a magical academy with gothic arches and enchanted furnishings. |
| sc120_magic_forest | 魔法の森 | The scene takes place in an enchanted forest with glowing plants and mystical lights. |
| sc120_dungeon | ダンジョン | The scene takes place in a fantasy dungeon with stone corridors and torchlight. |
| sc120_tavern | 酒場 | The scene takes place in a fantasy tavern with timber beams and wooden tables. |
| sc120_alchemy | 錬金術工房 | The scene takes place in an alchemist's workshop with potion bottles and magical equipment. |
| sc120_floating_island | 浮遊島 | The scene takes place in a floating island suspended high among clouds. |
| sc120_spaceship | 宇宙船内部 | The scene takes place inside a futuristic spaceship with metallic walls and illuminated panels. |
| sc120_space | 宇宙空間 | The scene takes place in outer space with stars and distant planets. |
| sc120_moonbase | 月面基地 | The scene takes place in a lunar base on a cratered moon landscape. |
| sc120_futurecity | 未来都市 | The scene takes place in a futuristic city with sleek towers and advanced infrastructure. |
| sc120_cyberpunk | サイバーパンク街 | The scene takes place in a neon-lit cyberpunk street with dense futuristic buildings. |
| sc120_hangar | 格納庫 | The scene takes place in a futuristic hangar with large machinery and spacecraft. |
| sc120_command | 司令室 | The scene takes place in a futuristic command center with control consoles and large displays. |
| sc120_cryosleep | 冷凍睡眠室 | The scene takes place in a cryogenic chamber with rows of illuminated stasis pods. |
| sc130_c782 | 池 | The scene takes place in a quiet pond. |
| sc130_c784 | 小川 | The scene takes place in a small stream. |
| sc130_c785 | 桟橋 | The scene takes place in a wooden pier extending over the water. |
| sc130_c786 | 埠頭 | The scene takes place in a waterfront dock. |
| sc130_c787 | 灯台 | The scene takes place in the grounds of a lighthouse. |
| sc130_c788 | 島 | The scene takes place in a small island surrounded by water. |
| sc130_c818 | 都市の遠景 | The scene takes place in a broad cityscape viewed from a distance. |
| sc130_c823 | 超高層ビル | The scene takes place in an urban district of towering skyscrapers. |
| sc130_c824 | 塔 | The scene takes place in the grounds of a tall tower. |
| sc130_c825 | 時計塔 | The scene takes place in a square with a prominent clock tower. |
| sc130_c827 | 風車のある風景 | The scene takes place in a landscape with a windmill. |
| sc130_c829 | 陸上競技場 | The scene takes place in an athletics stadium with a running track. |
| sc130_c833 | 墓地 | The scene takes place in a quiet graveyard. |
| sc130_c834 | 寺院 | The scene takes place in a traditional temple. |
| sc130_c836 | 鳥居 | The scene takes place in a path beneath a torii gate. |
| sc130_c837 | 五重塔、仏塔 | The scene takes place in the grounds of a multistory pagoda. |
| sc130_c853 | 星の軌跡 | The scene takes place in a night landscape under long star trails. |
| sc130_c854 | 星座 | The scene takes place in a night landscape under clearly visible constellations. |
| sc130_c856 | 流れ星 | The scene takes place in a night landscape under a shooting star. |
| sc130_c858 | 星空 | The scene takes place in a landscape beneath a clear starry night sky. |
| sc130_c870 | 泡風呂 | The scene takes place in a bathroom with a bathtub filled with bubbles. |
| sc130_c872 | 散らかった部屋 | The scene takes place in a cluttered room. |
| bg02_home_hallway | 家の廊下 | The scene takes place in a residential hallway with doors opening into adjoining rooms. |
| bg02_home_courtyard | 住宅の中庭 | The scene takes place in a private courtyard enclosed by the walls of a house, with plants and paving stones. |
| bg02_home_garden | 家庭の庭 | The scene takes place in a private home garden with a lawn, flower beds and a small fence. |
| bg02_home_theater | ホームシアター | The scene takes place in a home theater with a large screen and sofas. |
| bg02_pantry | 食品庫 | The scene takes place in a home pantry lined with shelves of dry goods and jars. |
| bg02_porch | 玄関ポーチ | The scene takes place on a covered front porch with steps, a door and outdoor seating. |
| bg02_ice_cream_shop | アイスクリーム店 | The scene takes place in an ice cream shop with a chilled display of different flavors. |
| bg02_cake_shop | ケーキ屋 | The scene takes place in a pastry shop with decorated cakes behind glass. |
| bg02_fast_food | ファストフード店 | The scene takes place in a quick-service restaurant with a menu board and ordering counter. |
| bg02_yakiniku | 焼肉屋 | The scene takes place in a restaurant with individual tabletop grills and plates of ingredients. |
| bg02_hotpot | 鍋料理店 | The scene takes place in a restaurant with steaming hot pots on the tables. |
| bg02_tea_house | 茶室 | The scene takes place in a traditional tea room with tatami mats and tea utensils. |
| bg02_buffet | ビュッフェ会場 | The scene takes place in a buffet dining room with self-service food stations. |
| bg02_food_truck | キッチンカー | The scene takes place beside a food truck with an open serving window and a small menu board. |
| bg02_toy_store | おもちゃ屋 | The scene takes place in a toy shop with shelves of plush toys, games and model kits. |
| bg02_pet_shop | ペットショップ | The scene takes place in a pet supply shop with animal enclosures and shelves of supplies. |
| bg02_jewelry_store | 宝飾店 | The scene takes place in a jewelry shop with illuminated display cases. |
| bg02_shoe_store | 靴屋 | The scene takes place in a shoe shop with footwear displays and fitting benches. |
| bg02_cosmetics_store | 化粧品店 | The scene takes place in a cosmetics shop with makeup displays and illuminated mirrors. |
| bg02_stationery_store | 文房具店 | The scene takes place in a stationery shop with pens, notebooks and art supplies. |
| bg02_music_store | 楽器店 | The scene takes place in a music shop with guitars, keyboards and other instruments on display. |
| bg02_hardware_store | ホームセンター | The scene takes place in a large hardware store with tools, timber and gardening supplies. |
| bg02_flea_market | フリーマーケット | The scene takes place at an open-air flea market with tables of secondhand goods. |
| bg02_fish_market | 鮮魚市場 | The scene takes place in a fish market with ice-filled seafood displays and stalls. |
| bg02_produce_market | 青果市場 | The scene takes place at a produce market with crates of fresh fruits and vegetables. |
| bg02_tailor_shop | 仕立て屋 | The scene takes place in a tailor shop with fabric bolts, a dress form and a sewing machine. |
| bg02_photo_studio | 写真館 | The scene takes place in a portrait photography studio with a backdrop, lights and camera equipment. |
| bg02_laundromat | コインランドリー | The scene takes place in a self-service laundromat with rows of washing machines and dryers. |
| bg02_school_home_economics | 家庭科室 | The scene takes place in a school home economics classroom with cooking stations and worktables. |
| bg02_school_computer_room | パソコン室 | The scene takes place in a school computer lab with rows of desktop computers. |
| bg02_school_hall | 講堂 | The scene takes place in a school assembly hall with rows of seats and a raised platform. |
| bg02_school_courtyard | 学校の中庭 | The scene takes place in a school courtyard surrounded by classroom wings and benches. |
| bg02_school_gate | 校門 | The scene takes place at a school entrance gate with a paved path leading to the school buildings. |
| bg02_university_lecture_hall | 大学の講義室 | The scene takes place in a university lecture theater with tiered desks and a lectern. |
| bg02_police_station | 警察署 | The scene takes place in a police station reception area with desks and public service counters. |
| bg02_fire_station | 消防署 | The scene takes place in a fire station garage with emergency vehicles and equipment racks. |
| bg02_hospital_reception | 病院の待合室 | The scene takes place in a hospital waiting area with chairs and a reception desk. |
| bg02_dentist | 歯科医院 | The scene takes place in a dental clinic with a reclining dental chair and examination light. |
| bg02_veterinary_clinic | 動物病院 | The scene takes place in a veterinary examination room with an animal examination table. |
| bg02_construction_site | 建設現場 | The scene takes place at a construction site with scaffolding, building materials and unfinished structures. |
| bg02_print_shop | 印刷工房 | The scene takes place in a printing workshop with presses, stacks of paper and ink supplies. |
| bg02_radio_studio | ラジオ収録室 | The scene takes place in a radio recording studio with microphones, headphones and a mixing console. |
| bg02_news_studio | ニューススタジオ | The scene takes place in a television news studio with a presenter desk and studio lights. |
| bg02_film_set | 映画撮影スタジオ | The scene takes place on a film set with cameras, lighting stands and a constructed backdrop. |
| bg02_animal_shelter | 動物保護施設 | The scene takes place in an animal shelter with clean enclosures and pet care supplies. |
| bg02_repair_shop | 自動車整備工場 | The scene takes place in a vehicle repair workshop with a car lift and tool cabinets. |
| bg02_farm_barn | 農場の納屋 | The scene takes place inside a farm barn with hay bales, wooden beams and farming equipment. |
| bg02_car_interior | 自動車内 | The scene takes place inside a passenger car with seats, windows and a dashboard. |
| bg02_ferry_deck | フェリーの甲板 | The scene takes place on an open ferry deck with railings and a view over the water. |
| bg02_cable_car | ロープウェイ車内 | The scene takes place inside a suspended cable car cabin overlooking the landscape. |
| bg02_bicycle_parking | 駐輪場 | The scene takes place at a bicycle parking area with rows of parked bicycles. |
| bg02_gas_station | ガソリンスタンド | The scene takes place at a gas station with fuel pumps under a canopy. |
| bg02_airport_gate | 空港搭乗口 | The scene takes place at an airport departure gate with waiting seats and an aircraft visible through windows. |
| bg02_dance_studio | ダンススタジオ | The scene takes place in a dance studio with a mirrored wall and wooden floor. |
| bg02_planetarium | プラネタリウム | The scene takes place in a planetarium auditorium with reclining seats beneath a domed star projection. |
| bg02_observatory | 天文台 | The scene takes place in an astronomical observatory with a large telescope beneath an opening dome. |
| bg02_pottery_studio | 陶芸教室 | The scene takes place in a pottery studio with clay, pottery wheels and shelves of ceramics. |
| bg02_board_game_cafe | ボードゲームカフェ | The scene takes place in a cafe with tables set with board games and decks of cards. |
| bg02_water_park | ウォーターパーク | The scene takes place at a water park with water slides and shallow splash areas. |
| bg02_petting_zoo | ふれあい牧場 | The scene takes place in a petting farm with low fences and friendly farm animals. |
| bg02_backstage | 舞台裏 | The scene takes place backstage in a theater, surrounded by curtains, props and equipment cases. |
| bg02_dressing_room_stage | 楽屋 | The scene takes place in a backstage dressing room with lighted makeup mirrors and costumes. |
| bg02_craft_fair | ハンドメイド展示会 | The scene takes place at a craft fair with booths displaying handmade goods. |
| bg02_basketball_court | バスケットコート | The scene takes place on an outdoor basketball court with marked lines and hoops. |
| bg02_volleyball_court | バレーコート | The scene takes place on a volleyball court with a raised net and boundary lines. |
| bg02_badminton_court | バドミントンコート | The scene takes place in a badminton court with a net, floor markings and racquets. |
| bg02_climbing_gym | クライミングジム | The scene takes place in an indoor climbing gym with colorful holds and padded floors. |
| bg02_skate_park | スケートパーク | The scene takes place at a skatepark with ramps, rails and concrete bowls. |
| bg02_golf_course | ゴルフ場 | The scene takes place on a golf course with manicured fairways, greens and sand bunkers. |
| bg02_dojo | 武道場 | The scene takes place in a martial arts training hall with a clear practice floor. |
| bg02_boxing_gym | ボクシングジム | The scene takes place in a boxing gym with a ring, punching bags and training equipment. |
| bg02_equestrian_arena | 乗馬場 | The scene takes place in an equestrian arena with sandy ground, fences and riding obstacles. |
| bg02_table_tennis_hall | 卓球場 | The scene takes place in a table tennis hall with tables, nets and scoreboards. |
| bg02_botanical_garden | 植物園 | The scene takes place in a botanical garden with labeled plant beds and landscaped paths. |
| bg02_castle_town | 城下町 | The scene takes place in a historic castle town with preserved wooden buildings and narrow streets. |
| bg02_hot_spring_footbath | 足湯 | The scene takes place at a public footbath with a shallow steaming pool and seating. |
| bg02_campsite_cabin | キャンプ場のコテージ | The scene takes place at a small wooden cabin surrounded by trees and outdoor furniture. |
| bg02_sauna | サウナ室 | The scene takes place in a wooden sauna with tiered benches and a heated stone stove. |
| bg02_plaza | 広場 | The scene takes place in a pedestrian town square surrounded by buildings, with open paving. |
| bg02_fountain_square | 噴水広場 | The scene takes place in a public square centered on a fountain with benches nearby. |
| bg02_canal_street | 運河沿いの街 | The scene takes place along a city canal lined with old buildings and waterside paths. |
| bg02_countryside_village | 農村 | The scene takes place in a rural village with modest homes, vegetable gardens and narrow lanes. |
| bg02_orchard | 果樹園 | The scene takes place in an orchard with rows of fruit-bearing trees. |
| bg02_vineyard | ぶどう畑 | The scene takes place in a vineyard with long rows of grapevines supported by trellises. |
| bg02_tea_plantation | 茶畑 | The scene takes place among neat curved rows of tea bushes on rolling hills. |
| bg02_rice_paddy | 水田 | The scene takes place beside flooded rice paddies divided by narrow grassy paths. |
| bg02_tide_pool | 磯・潮だまり | The scene takes place on a rocky shore dotted with shallow pools left by the tide. |
| bg02_coral_reef | サンゴ礁 | The scene takes place underwater above a colorful coral reef with tropical fish. |
| bg02_hiking_trail | 登山道 | The scene takes place on a winding mountain hiking trail surrounded by rocks and trees. |
| bg02_adventurers_guild | 冒険者ギルド | The scene takes place in a fantasy guild hall with a quest board, tables and equipment racks. |
| bg02_blacksmith_forge | 鍛冶場 | The scene takes place in a fantasy blacksmith forge with an anvil, furnace and metalworking tools. |
| bg02_magic_library | 魔法図書館 | The scene takes place in a grand arcane library with tall shelves, scrolls and enchanted lamps. |
| bg02_potion_shop | 魔法薬店 | The scene takes place in a fantasy potion shop lined with small bottles, dried herbs and magical remedies. |
| bg02_airship_deck | 飛空艇の甲板 | The scene takes place on the wooden deck of a fantastical flying ship above clouds. |
| bg02_dragon_stable | 竜の飼育場 | The scene takes place in a spacious fantasy stable designed for winged dragons. |
| bg02_robot_workshop | ロボット整備室 | The scene takes place in a futuristic robot workshop with robotic frames and diagnostic terminals. |
| bg02_hydroponic_farm | 宇宙水耕栽培室 | The scene takes place in a futuristic hydroponic growing chamber with illuminated racks of plants. |
| bg02_spaceport | 宇宙港 | The scene takes place at a futuristic spaceport with spacecraft berths and passenger terminals. |
| bg02_hologram_room | ホログラム操作室 | The scene takes place in a futuristic room with floating holographic interfaces and projection equipment. |
| bg02_planet_surface | 異星の地表 | The scene takes place on an unfamiliar rocky planet beneath an alien sky. |
| bg_gm_dagashi_shop | 駄菓子屋 | The scene takes place inside a nostalgic candy shop crowded with colorful snack shelves and glass jars. |
| bg_gm_breakwater | 防波堤 | The scene takes place along a concrete coastal breakwater with waves crashing against the outer wall. |
| bg_gm_capsule_hotel_pod | カプセルホテルの区画 | The scene takes place inside a compact sleeping pod with warm indirect lighting and a small control panel. |
| bg_gm_arcade_prizecatcher | クレーンゲームコーナー | The scene takes place in an arcade corner lined with illuminated claw machines filled with plush toys. |
| bg_gm_server_room | サーバルーム | The scene takes place inside a cool server room with rows of blinking equipment racks and cable trays. |
| bg_gm_herb_garden | ハーブ園 | The scene takes place on a terraced hillside garden planted with fragrant herbs and stone stepping paths. |
| bg_gm_guild_kitchen | ギルドの厨房 | The scene takes place inside a bustling fantasy kitchen with hanging copper pots, stone hearths and sacks of grain. |
| bg_gm_science_prep_room | 理科準備室 | The scene takes place inside a school science preparation room lined with glass flasks, specimens, and wooden cabinets. |
| bg_gm_ryokan_veranda | 旅館の広縁 | The scene takes place along a wooden veranda of a traditional inn overlooking a quiet moss garden. |
| bg_gm_kyudo_dojo | 弓道場 | The scene takes place inside a quiet traditional archery hall facing an open sand range and target butts. |
| bg_gm_book_cafe_loft | ロフト併設の書店カフェ | The scene takes place on a warm wooden mezzanine above a bookstore with shelves of art books and reading lamps. |
| bg_gm_orbital_airlock | 軌道ステーションのエアロック | The scene takes place inside a pressurized spacecraft airlock with viewport glass showing Earth curvature below. |

### time：時間帯
| ID | 日本語 | 英文 |
|---|---|---|
| morning | 朝 | The scene takes place in the morning. |
| day | 昼 | The scene takes place during daytime. |
| evening | 夕方 | The scene takes place in the late afternoon, with the sun low on the horizon. |
| night | 夜 | The scene takes place at night. |
| dawn | 夜明け | The scene takes place just before sunrise. |
| twilight | 薄暮 | The scene takes place during blue hour. |
| sc104_noon | 正午 | The scene takes place around noon, with the sun high in the sky. |
| sc104_midnight | 真夜中 | The scene takes place in the deep middle of the night. |
| sc104_golden_hour | ゴールデンアワー | Low golden sunlight bathes the scene near sunrise or sunset. |
| sc104_blue_hour | ブルーアワー | The scene takes place during the blue twilight near sunrise or sunset. |

### lighting：光源
| ID | 日本語 | 英文 |
|---|---|---|
| natural | 自然光 | Soft natural light illuminates the scene. |
| back | 逆光 | The main light comes from behind the subject, creating a subtle rim of light. |
| studio | スタジオ照明 | Controlled studio lighting evenly illuminates the subject. |
| window | 窓からの光 | Soft daylight streams in through a window. |
| warm | 暖色照明 | Warm indoor lighting gently illuminates the scene. |
| overcast | 曇天 | Diffuse overcast daylight softly illuminates the scene. |
| rim | 縁光 | A rim light traces the outline of the subject. |
| side | 横からの光 | Directional light illuminates the subject from one side. |
| sc104_front_light | 正面光 | The subject is illuminated from the front. |
| sc104_top_light | 真上の光 | Light falls vertically from above, creating shadows beneath the forms. |
| sc104_bottom_light | 下からの光 | The subject is lit from below, with unusual upward shadows. |
| sc104_candlelight | ろうそくの光 | Flickering candlelight casts gentle warm pools of light. |
| sc104_moonlight | 月明かり | Cool moonlight softly illuminates the scene. |
| sc104_neon | ネオン照明 | Colored neon lights cast vivid contrasting hues across the scene. |
| sc104_spotlight | スポットライト | A focused spotlight illuminates the subject while the surroundings remain darker. |
| sc104_silhouette | シルエット照明 | The subject appears as a dark silhouette against a bright background. |
| sc104_rembrandt | レンブラント照明 | Directional light leaves a small illuminated triangle on the shadowed cheek. |
| sc104_butterfly | バタフライ照明 | A centered elevated key light creates a distinct symmetrical shadow beneath the nose. |
| sc104_split | スプリット照明 | One side of the face is illuminated while the other side remains in shadow. |
| sc104_loop | ループ照明 | An angled key light creates a small curved shadow beside the nose. |
| sc104_dappled | 木漏れ日 | Irregular patches of sunlight filter through foliage onto the scene. |
| sc104_volumetric | 光の筋 | Visible shafts of light pass through the atmosphere. |
| sc104_high_key | ハイキー | Use bright, evenly diffused lighting with gentle shadows. |
| sc104_low_key | ローキー | Use restrained illumination, deep shadows and selective highlights. |
| sc104_reflected | 水面の反射光 | Rippling reflected light patterns play across nearby surfaces. |
| sc104_firelight | 焚き火の光 | A nearby fire casts warm shifting illumination. |

### style：画風・質感
| ID | 日本語 | 英文 |
|---|---|---|
| anime | アニメ調 | A polished anime-style illustration with clean linework and clearly defined colors. |
| paint | 厚塗り | A richly rendered digital painting with layered colors and detailed brushwork. |
| photo | 実写調 | Authentic live-action photographic realism, with natural textures, believable proportions, and realistic optical lighting. |
| pixel | ドット絵 | Pixel art with clearly defined pixels and a cohesive limited color palette. |
| manga | 漫画調 | A manga illustration with expressive linework and crisp ink shading. |
| semi | セミリアル調 | A semi-realistic illustration with natural proportions, softly modeled lighting, and refined stylized details. |
| realillustration | 写実イラスト調 | A realistic illustration with lifelike human anatomy, natural materials, detailed surfaces, and subtle lighting. |
| real3d | 写実3DCG調 | A realistic three-dimensional render with physically based materials, detailed fabric and skin shading, and natural lighting. |
| sc104_watercolor | 水彩画 | An illustration painted in fluid transparent watercolor washes with visible paper texture. |
| sc104_oil | 油彩画 | An oil painting with layered pigment, visible brushwork and rich color transitions. |
| sc104_gouache | ガッシュ画 | An opaque gouache painting with matte color fields and textured edges. |
| sc104_ink_wash | 水墨画 | An ink wash painting using expressive monochrome brush strokes and tonal gradation. |
| sc104_colored_pencil | 色鉛筆画 | A colored pencil drawing with visible fine strokes and grainy paper. |
| sc104_graphite | 鉛筆デッサン | A graphite drawing with delicate shading and pencil lines. |
| sc104_charcoal | 木炭画 | A charcoal drawing with smudged tonal areas and bold dark marks. |
| sc104_pastel | パステル画 | A soft pastel drawing with chalky texture and gently blended color. |
| sc104_woodblock | 木版画風 | A woodblock-print-inspired illustration with bold outlines and layered color blocks. |
| sc104_cel | セル画風 | A cel-animated look with flat colors, decisive outlines and hard-edged shadows. |
| sc104_chibi | デフォルメキャラ | A stylized illustration with compact chibi proportions and an oversized expressive head. |
| sc104_lowpoly | ローポリ3D | A three-dimensional render composed of simple angular polygon surfaces. |
| sc104_clay | 粘土細工風 | A handcrafted clay-model aesthetic with softly rounded sculpted forms. |
| sc104_paper_cutout | 切り絵風 | A layered cut-paper illustration with crisp silhouettes and subtle paper shadows. |
| sc104_line_art | 線画 | A carefully drawn illustration composed primarily of clean linework. |
| sc104_monochrome | モノクロ漫画 | A black-and-white comic illustration with ink outlines and halftone shading. |
| sc104_stained_glass | ステンドグラス風 | A stained-glass-like illustration with luminous colored panes and dark dividing lines. |
| sc104_art_nouveau | アールヌーヴォー風 | An ornamental illustration using flowing curves and stylized botanical motifs. |
| sc104_flat | フラットイラスト | A flat graphic illustration with simple shapes and solid color areas. |
| sc104_embroidery | 刺繍風 | A textile-inspired image with stitched outlines and visible thread texture. |
| sc104_maquette | ミニチュア模型風 | A photograph-like image of a carefully crafted miniature diorama. |
| sc130_c905 | 映画風 | Render the image in a cinematic style aesthetic. |
| sc130_c908 | 現代アニメ風 | Render the image in a modern anime style aesthetic. |
| sc130_c909 | 劇場アニメ風 | Render the image in an anime movie style aesthetic. |
| sc130_c910 | 90年代アニメ風 | Render the image in a 1990s anime style aesthetic. |
| sc130_c911 | カートゥーン風 | Render the image in a cartoon style aesthetic. |
| sc130_c912 | ラバーホース・アニメ風 | Render the image in a rubber hose animation style aesthetic. |
| sc130_c913 | 少女漫画風 | Render the image in a shojo manga style aesthetic. |
| sc130_c914 | 少年漫画風 | Render the image in a shonen manga style aesthetic. |
| sc130_c917 | カリカチュア | Render the image in a caricature aesthetic. |
| sc130_c918 | 漫画の表紙風 | Render the image in a manga cover art aesthetic. |
| sc130_c919 | ビジュアルノベル風 | Render the image in a visual novel style aesthetic. |
| sc130_c920 | ライトノベル挿絵風 | Render the image in a light novel illustration aesthetic. |
| sc130_c921 | アニメ背景美術風 | Render the image in an anime background art aesthetic. |
| sc130_c922 | キャラクター設定画風 | Render the image in a character design sheet style aesthetic. |
| sc130_c926 | アクリル | Render the image in an acrylic painting aesthetic. |
| sc130_c931 | クレヨン画 | Render the image in a crayon drawing aesthetic. |
| sc130_c932 | インク画 | Render the image in an ink illustration aesthetic. |
| sc130_c933 | ボールペン画 | Render the image in a ballpoint pen drawing aesthetic. |
| sc130_c934 | マーカーイラスト | Render the image in a marker illustration aesthetic. |
| sc130_c937 | リノカット | Render the image in a linocut print aesthetic. |
| sc130_c938 | エッチング版画 | Render the image in an etching print aesthetic. |
| sc130_c939 | 彫刻銅版画 | Render the image in an engraving illustration aesthetic. |
| sc130_c940 | リトグラフ | Render the image in a lithograph aesthetic. |
| sc130_c941 | 印刷物風 | Render the image in a printed media style aesthetic. |
| sc130_c942 | シルクスクリーン（孔版印刷） | Render the image in a silkscreen style aesthetic. |
| sc130_c943 | 多色孔版印刷風 | Render the image in a layered color stencil print style aesthetic. |
| sc130_c944 | 網点印刷 | Render the image in a halftone print aesthetic. |
| sc130_c945 | サイアノタイプ（青写真） | Render the image in a cyanotype print aesthetic. |
| sc130_c946 | バロック絵画風 | Render the image in a baroque painting aesthetic. |
| sc130_c948 | 印象派風 | Render the image in an impressionist painting aesthetic. |
| sc130_c949 | フォーヴィスム | Render the image in a fauvist painting aesthetic. |
| sc130_c950 | 表現主義風 | Render the image in an expressionist painting aesthetic. |
| sc130_c951 | キュビスム | Render the image in a cubist painting aesthetic. |
| sc130_c952 | シュルレアリスム | Render the image in a surrealist art aesthetic. |
| sc130_c953 | 抽象表現主義 | Render the image in an abstract expressionist painting aesthetic. |
| sc130_c955 | アール・デコ | Render the image in an art deco style aesthetic. |
| sc130_c956 | バウハウス風 | Render the image in a bauhaus style aesthetic. |
| sc130_c957 | 構成主義ポスター風 | Render the image in a constructivist poster art aesthetic. |
| sc130_c958 | ポップアート | Render the image in a pop art aesthetic. |
| sc130_c959 | オプアート | Render the image in an op art aesthetic. |
| sc130_c962 | 紙のコラージュ | Render the image in a paper collage aesthetic. |
| sc130_c963 | ペーパークイリング | Render the image in a paper quilling art aesthetic. |
| sc130_c964 | 折り紙風 | Render the image in an origami art aesthetic. |
| sc130_c966 | モザイク画 | Render the image in a mosaic art aesthetic. |
| sc130_c968 | 羊毛フェルト風 | Render the image in a needle felted art aesthetic. |
| sc130_c969 | 木彫り風 | Render the image in a wood carving art aesthetic. |
| sc130_c970 | 浅浮き彫り | Render the image in a bas-relief aesthetic. |
| sc130_c973 | フラクタルアート | Render the image in a fractal art aesthetic. |

### effect：エフェクト
| ID | 日本語 | 英文 |
|---|---|---|
| wind | 風 | A gentle breeze moves the hair and fabric naturally. |
| water | 水しぶき | Water droplets and splashes are suspended in the air. |
| bloom | ブルーム | Bright highlights have a delicate soft bloom. |
| snow | 雪 | Small snowflakes drift through the scene. |
| rain | 雨 | Raindrops fall naturally throughout the scene. |
| sc104_fog | 霧 | Soft mist hangs in the air, gently obscuring distant objects. |
| sc104_petals | 花びら | Flower petals drift through the air. |
| sc104_falling_leaves | 落ち葉 | Autumn leaves swirl and fall through the scene. |
| sc104_dust_motes | ほこりの光粒 | Tiny airborne dust motes become visible in the light. |
| sc104_sparkles | きらめき | Small scattered points of light sparkle around the scene. |
| sc104_bokeh | 玉ボケ | Out-of-focus points of light form soft circular highlights. |
| sc104_lens_flare | レンズフレア | Bright light creates subtle optical flare across the image. |
| sc104_motion_blur | モーションブラー | Moving elements leave directional blurs that suggest speed. |
| sc104_speed_lines | 集中線 | Use graphic radiating lines to emphasize the central action. |
| sc104_film_grain | フィルム粒子 | Fine photographic grain gives the image a subtle analog-film texture. |
| sc104_vignette | 周辺減光 | The outer edges of the image gradually darken. |
| sc104_heat_haze | 陽炎 | Shimmering heat distortion bends distant outlines. |
| sc104_bubbles | シャボン玉 | Translucent soap bubbles float through the scene. |
| sc104_confetti | 紙吹雪 | Colorful confetti flutters through the air. |
| sc104_fireworks | 花火 | Bright fireworks sparkle in the distant sky. |
| sc104_snow_swirls | 吹雪 | Dense wind-driven snow swirls around the scene. |
| sc104_light_trails | 光の軌跡 | Moving lights leave extended luminous trails. |
| sc104_steam | 湯気 | Thin wisps of steam rise and dissipate in the air. |
| sc130_s73 | 火の粉 | Tiny glowing embers drift through the air. |
| sc130_s74 | 電気の火花 | Blue-white electrical sparks arc through the air. |
| sc130_s75 | 魔法陣 | A luminous circular magical sigil glows in the scene. |
| sc130_s76 | 光のオーラ | A soft luminous aura surrounds the subject. |
| sc130_s77 | 光の輪 | Translucent radiant rings expand through the air. |
| sc130_s80 | 黒煙 | Dark smoke billows and curls across the scene. |
| sc130_s81 | 煙の輪 | Circular rings of smoke drift outward. |
| sc130_s82 | 砂ぼこり | A cloud of fine sand and dust swirls close to the ground. |
| sc130_s83 | 衝撃波 | A visible expanding shockwave distorts the air. |
| sc130_s84 | 水面の波紋 | Concentric ripples spread across the water surface. |
| sc130_s85 | 水中の光の揺らぎ | Moving patterns of refracted sunlight shimmer underwater. |
| sc130_s87 | 火の玉 | A floating sphere of luminous flame lights the scene. |
| sc130_s88 | グリッチ | Digital glitch artifacts and displaced bands interrupt the image. |
| sc130_s89 | 色収差 | Subtle red and cyan fringes appear along high-contrast edges. |
| sc130_s90 | 多重露光 | Overlapping translucent exposures produce a ghosted visual effect. |
| sc130_s91 | 残像 | Faint afterimages trace the preceding motion. |
| sc130_s92 | 漫画の驚きマーク | A stylized exclamation mark appears near the subject. |
| sc130_s93 | 漫画の疑問マーク | A stylized question mark floats near the subject. |
| sc130_s94 | 漫画の汗マーク | A cartoon sweat-drop symbol appears beside the head. |
| sc130_s95 | 漫画の怒りマーク | A stylized comic anger symbol appears beside the head. |
| sc130_s96 | 音符エフェクト | Floating musical-note symbols suggest a cheerful melody. |
| sc130_s97 | 漫画の衝撃マーク | A jagged comic impact burst emphasizes the moment. |

### detail：描写補助
| ID | 日本語 | 英文 |
|---|---|---|
| sharp | 背景まで鮮明 | The foreground and background remain clearly defined and in sharp focus. |
| hands | 手の描写 | Anatomically natural hands, each with five fingers and correctly articulated joints. |
| feet | 足の描写 | Anatomically natural feet, each with five toes. |
| hair | 髪の描写 | Individual strands of hair are finely rendered, with cohesive hair color from roots to tips. |
| sc104_shallow_focus | 浅い被写界深度 | Keep the main subject in sharp focus while the foreground and background blur gently. |
| sc104_foreground_focus | 手前にピント | Focus on the foreground subject while the distance remains soft. |
| sc104_background_focus | 奥にピント | Focus on the distant subject while nearby elements remain soft. |
| sc104_crisp_motion | 動きを止める | Freeze movement with clearly defined details rather than motion blur. |
| sc104_fabric_texture | 布地の質感 | Make the fabric weave, seams and folds visibly distinct. |
| sc104_natural_reflection | 自然な反射 | Reflective surfaces show coherent reflections of the surrounding scene. |
| sc104_ground_contact | 接地感 | Show convincing weight and contact shadows where feet and objects meet the ground. |
| sc104_depth_layers | 奥行きのある構成 | Separate foreground, middle ground and background clearly to create spatial depth. |
| sc104_perspective | 自然な遠近感 | Maintain a consistent perspective and believable scale throughout the scene. |
| sc104_eye_highlight | 瞳の描写 | Define iris details and natural catchlights in the eyes. |
| sc104_high_contrast | 強いコントラスト | Emphasize the visual separation between highlights and shadows. |
| sc104_soft_edges | 柔らかい輪郭 | Use soft transitions and gentle edge definition throughout the image. |

### expression：表情
| ID | 日本語 | 英文 |
|---|---|---|
| smile | 微笑み | has a gentle, relaxed smile |
| sleepy | 眠そう | has half-lidded eyes and a sleepy expression |
| surprise | 驚き | has widened eyes and a surprised expression |
| sanpaku | 三白眼 | has small irises with visible white space beneath them |
| sad | 悲しみ | has a sad expression with slightly downturned lips |
| neutral | 無表情 | has a calm, neutral expression |
| blush | 照れ | has a shy expression with flushed cheeks |
| laugh | 笑う | is laughing cheerfully |
| cry | 泣く | has tears running down the cheeks |
| angry | 怒り | has a stern frown and furrowed eyebrows |
| worried | 困り顔 | has a worried expression |
| wink | ウインク | is winking with one eye |
| grin | にっこり | has a broad closed-eye smile |
| confused | 困惑 | has a puzzled expression |
| determined | 真剣 | has a focused, determined expression |
| sc104_pout | 頬を膨らませる | puffs out the cheeks in a sulky expression |
| sc104_smirk | にやりと笑う | has a sly, one-sided smile |
| sc104_wry_smile | 苦笑い | has a strained, awkward smile |
| sc104_relief | 安堵 | has a visibly relieved expression |
| sc104_determined | 決意した顔 | has firmly set lips and a determined gaze |
| sc104_disgust | 嫌そうな顔 | wrinkles the nose with a displeased expression |
| sc104_suspicious | 疑いの目 | narrows the eyes with a suspicious glance |
| sc104_eye_roll | 呆れて目をそらす | rolls the eyes with an exasperated expression |
| sc104_tearful | 涙目 | has watery eyes with tears gathering along the lower eyelids |
| sc104_closed_eye_smile | 目を閉じて笑う | smiles happily with both eyes closed |
| sc104_grimace | 顔をしかめる | has a tense grimacing expression |
| sc104_bored | 退屈そう | has a bored expression and a distant gaze |
| sc104_proud | 得意げ | has a proud and self-assured expression |
| sc104_panic | 青ざめた驚き | has wide eyes and a pale, alarmed expression |
| sc104_blank_stare | 虚ろな目 | has an unfocused, vacant stare |
| sc130_c578 | 歯を見せた笑顔 | has a broad, toothy grin |
| sc130_c579 | 口を開けた喜び顔 | has a joyful open-mouthed smile |
| sc130_c583 | 声を上げて笑う | is laughing heartily |
| sc130_c587 | 冷笑 | is sneering |
| sc130_c589 | 悪だくみの笑み | has a mischievous grin |
| sc130_c592 | 狂気じみた笑顔 | has a wild, unsettling grin |
| sc130_c594 | 興奮した | looks excited |
| sc130_c595 | 嬉し涙 | has tears of joy in their eyes |
| sc130_c602 | 激怒 | has a furious expression |
| sc130_c605 | 苛立ち | looks annoyed |
| sc130_c606 | 歯を食いしばる | is clenching the teeth |
| sc130_c607 | 眉をひそめる | is scowling |
| sc130_c612 | やきもち | has a jealous expression |
| sc130_c613 | 睨む | is glaring |
| sc130_c618 | 切ない笑顔 | has a sad smile |
| sc130_c619 | がっかり | looks disappointed |
| sc130_c620 | 落ち込む | has a dejected expression |
| sc130_c623 | 目を開けて泣く | is crying with eyes open |
| sc130_c626 | 一筋の涙 | has a single tear rolling down the cheek |
| sc130_c631 | すすり泣き | is sobbing softly |
| sc130_c633 | 絶望 | looks despairing |
| sc130_c637 | 叫ぶ | is shouting |
| sc130_c641 | ビクッとする | is flinching in surprise |
| sc130_c642 | 緊張 | looks nervous |
| sc130_c643 | 冷や汗 | has a nervous expression with beads of sweat |
| sc130_c648 | 引きつった笑顔 | has a strained nervous smile |
| sc130_c649 | 怖がる | looks scared |
| sc130_c650 | 恐怖 | looks horrified |
| sc130_c651 | パニック | is panicking |
| sc130_c656 | 物思いにふける | looks pensive |
| sc130_c658 | 痛がる | has an expression of pain |
| sc130_c661 | 片眉を上げる | has one eyebrow raised |
| sc130_c662 | 八の字眉 | has the inner ends of their eyebrows raised |
| sc130_c663 | 心配、不安 | looks worried |
| sc130_c669 | ほんのり赤面 | has a light blush |
| sc130_c671 | 顔全体が赤い | has a deep blush across the face |
| sc130_c672 | 鼻周辺が赤い | has a blush across the nose |
| sc130_c673 | 耳が赤い | has visibly flushed ears |
| v04_lightsmile | かすかな微笑み | has a faint smile |
| v04_content | 満足そうな笑顔 | has a contented smile |
| v04_false | 目が笑っていない笑顔 | smiles without smiling eyes |
| v04_frustrated | 悔しそう | looks frustrated with knitted brows |
| v04_pale | 青ざめた顔 | has a pale, distressed expression |
| v04_gloom | 憂鬱そう | has a gloomy expression |
| v04_shocked | ショックを受けた顔 | looks shocked and dismayed |
| v04_downcast | しょんぼり | looks dejected with downcast eyes |
| v04_puzzled | 首をかしげて困惑 | looks puzzled with the head tilted |
| v04_playful | いたずらっぽい笑み | has a playful mischievous smile |
| v04_tongueout | 舌を出してふざける | playfully sticks out the tongue |
| v04_oops | てへぺろ | winks with the tongue slightly sticking out in a playful apology |
| v04_unamused | 呆れた顔 | has an unamused expression |
| v04_jawdrop | あんぐり口を開ける | has a dropped jaw in amazement |
| v04_embarrassed | 恥ずかしそうに目をそらす | looks away with an embarrassed expression |
| v04_lips | 唇を結ぶ | presses the lips tightly together |
| v04_cheery | 嬉しそうにはしゃぐ | looks cheerful and excited |
| v04_tearsjoy | 涙を浮かべて笑う | smiles with tears glistening in the eyes |
| v06gag_spiral | ぐるぐる目 | has spiral-shaped cartoon eyes |
| v06gag_heart | ハート目 | has heart-shaped cartoon eyes |
| v06gag_star | 星目 | has star-shaped cartoon eyes |
| v06gag_cross | バツ目 | has X-shaped cartoon eyes |
| v06gag_dot | 点目 | has tiny dot eyes |
| v06gag_bean | 豆粒目 | has tiny bean-shaped cartoon eyes |
| v06gag_white | 白目 | has blank white cartoon eyes without pupils |
| v06gag_black | 黒目 | has solid black cartoon eyes |
| v06gag_shiitake | しいたけ目 | has sparkling cross-shaped cartoon pupils |
| v06gag_line | 横線目 | has horizontal line-shaped cartoon eyes |
| v06gag_squeeze | への字目（＞＜） | has tightly squeezed cartoon eyes shaped like greater-than and less-than signs |
| v06gag_round | まん丸目 | has large round surprised cartoon eyes |
| v06gag_dollar | ドルマーク目 | has dollar-sign-shaped cartoon eyes |

### pose：ポーズ・動作
| ID | 日本語 | 英文 |
|---|---|---|
| stand | 立つ | is standing naturally |
| sit | 座る | is sitting comfortably |
| lie | 横になる | is lying down in a relaxed position |
| walk | 歩く | is walking naturally |
| run | 走る | is running with a dynamic stride |
| arms | 腕組み | has both arms folded across the chest |
| wave | 手を振る | is waving with one hand |
| thumb | サムズアップ | is giving a thumbs-up with one hand |
| asym | 非対称ポーズ | has a natural, asymmetrical pose |
| kneel | 膝立ち | is kneeling upright |
| crouch | しゃがむ | is crouching with bent knees |
| crosssit | あぐら | is sitting cross-legged |
| jump | ジャンプ | is jumping with both feet off the ground |
| lean | 寄りかかる | is leaning against a surface |
| handsback | 後ろで手を組む | has both hands clasped behind the back |
| handhip | 腰に手 | has one hand resting on the hip |
| point | 指差し | is pointing forward with one hand |
| peace | ピース | is making a V-sign with one hand |
| stretch | 伸び | is stretching both arms upward |
| bow | お辞儀 | is bowing politely |
| reach | 手を伸ばす | is reaching forward with one arm |
| salute | 敬礼 | is saluting with one hand |
| shrug | 肩をすくめる | is shrugging with both palms turned upward |
| clasp | 手を合わせる | holds both hands together in front of the chest |
| facepalm | 額に手を当てる | rests one hand against the forehead |
| balance | 片足立ち | balances on one leg |
| sc104_seiza | 正座 | is kneeling with the feet tucked beneath the body and sitting upright on the heels |
| sc104_one_knee | 片膝をつく | is kneeling on one knee with the other foot planted on the ground |
| sc104_w_sit | ぺたん座り | is sitting on the floor with both knees bent and the feet resting outward beside the hips |
| sc104_hug_knees | 体育座り | is sitting with both knees drawn toward the chest and the arms loosely around the legs |
| sc104_side_sit | 横座り | is sitting on the floor with both legs folded to one side |
| sc104_chair_sit | 椅子に座る | is sitting upright on a chair with both feet resting on the floor |
| sc104_crossed_legs | 脚を組んで座る | is sitting on a chair with one leg crossed over the other |
| sc104_stair_sit | 階段に座る | is sitting on a stair step with the feet resting on a lower step |
| sc104_prone | うつ伏せ | is lying face down |
| sc104_supine | 仰向け | is lying face up |
| sc104_side_lying | 横向きに寝る | is lying on one side with the legs relaxed |
| sc104_lean_desk | 机に肘をつく | rests an elbow on a nearby table |
| sc104_chin_hand | 頬杖をつく | rests the chin against one hand |
| sc104_hand_mouth | 口元を手で覆う | covers the mouth with one hand |
| sc104_facepalm | 顔を手で覆う | rests the palm over the face in an exasperated gesture |
| sc104_hands_cheeks | 両頬に手を当てる | rests both palms against the cheeks |
| sc104_fold_hands | 前で手を組む | stands with both hands loosely clasped in front |
| sc104_hands_pockets | ポケットに手を入れる | stands with both hands in the pockets |
| sc104_hand_chin | 考える仕草 | places a hand against the chin in a thoughtful pose |
| sc104_look_back | 振り返る | turns the torso slightly and looks back over the shoulder |
| sc104_tiptoe | つま先立ち | stands on tiptoe with both heels raised |
| sc104_dance | 踊る | is dancing with a lively, balanced movement |
| sc104_fall | つまずく | stumbles forward with both arms extended to regain balance |
| sc104_eat | 食べる | is taking a bite of food |
| sc104_drink | 飲む | is raising a cup to the lips |
| sc104_read | 本を読む | holds an open book and reads it |
| sc104_write | 文字を書く | is writing on a surface with a pen |
| sc104_umbrella | 傘をさす | holds an open umbrella overhead |
| sc104_carry_box | 荷物を持つ | carries a box securely with both hands |
| sc104_sweep | 掃き掃除 | is sweeping the floor with a broom |
| sc130_c678 | 丸まって横になる | is lying curled up |
| sc130_c681 | 枕に頭を乗せる | is resting their head on a pillow |
| sc130_c687 | 蝶々座り | is sitting with the soles of the feet together and knees bent outward |
| sc130_c694 | 椅子の背もたれを前にして座る | is sitting astride a chair facing its backrest |
| sc130_c695 | 空気椅子 | is holding a wall-sit posture |
| sc130_c699 | 片脚に重心をかけて立つ | is standing in contrapposto |
| sc130_c700 | 腰を前に出して立つ | is standing in a swayback posture |
| sc130_c702 | 壁に手 | has one hand resting against a wall |
| sc130_c703 | 背中を反らせる | is arching their back |
| sc130_c704 | 前屈み（前かがみ） | is bending forward |
| sc130_c707 | 手をつく、腕で体を支える | is supporting their weight with one arm |
| sc130_c709 | 体を横に傾ける | is leaning to the side |
| sc130_c710 | 物陰から覗く | is peeking out |
| sc130_c711 | 猫背 | is slouching |
| sc130_c712 | 三点着地 | is landing in a three-point crouch |
| sc130_c713 | 戦闘態勢、 ファイティングポーズ | is in a fighting stance |
| sc130_c721 | カーテシー | is curtsying |
| sc130_c722 | 自撮り | is taking a selfie |
| sc130_c723 | 片腕を頭上に上げる | is raising one arm overhead |
| sc130_c724 | 腕を頭の上に乗せる | is resting one arm on their own head |
| sc130_c726 | 頭の後ろで腕を組む | has both arms folded behind their head |
| sc130_c729 | 両腕をV字に上げる | is raising both arms in a V shape |
| sc130_c737 | T字ポーズ | is standing in a T-pose |
| sc130_c738 | A字ポーズ | is standing in an A-pose |
| sc130_c741 | マッスルポーズ 筋肉を見せるポーズ | is flexing their arm muscles |
| sc130_c743 | W字の腕ポーズ | is holding both elbows bent outward in a W shape |
| sc130_c748 | 人形を抱きしめる | is hugging a doll |
| sc130_c749 | 足首をクロスさせる | has their ankles crossed |
| sc130_c754 | 片足を上げる | is lifting one leg |
| sc130_c755 | 両足を上げる | is raising both legs |
| sc130_c756 | 膝を胸に引き寄せる | is drawing both knees toward the chest |
| sc130_c759 | 片脚を伸ばす | is extending one leg |
| sc130_c761 | I字バランス | is balancing in a standing split |
| sc130_c763 | 膝を開き足を揃える | is keeping the knees apart and feet together |
| sc130_c764 | 膝を揃え足を開く | is keeping the knees together and feet apart |
| sc130_c765 | 片膝を上げる | has one knee raised |
| sc130_c766 | 両膝を上げる | has both knees raised |
| sc130_c767 | 内股 | is standing with toes pointing inward |
| sc130_c768 | つま先を伸ばす | is pointing the toes |
| sc130_c772 | 拳を突き上げる | is raising a clenched fist |
| v04_standwide | 脚を広げて立つ | is standing with feet apart |
| v04_standwall | 壁にもたれて立つ | is standing while leaning against a wall |
| v04_standarmscross | 腕組みして立つ | is standing with arms crossed |
| v04_standhandsup | 両手を頭上に伸ばして立つ | is standing with both arms stretched upward |
| v04_floorlegs | 床に両脚を伸ばして座る | is sitting on the floor with both legs extended forward |
| v04_floorcross | 床で脚を組んで座る | is sitting cross-legged on the floor |
| v04_floorone | 床で片膝を立てて座る | is seated on the floor with one knee raised |
| v04_floorboth | 床で両膝を立てて座る | is sitting on the floor with both knees raised |
| v04_floorhands | 床に座って後ろに手をつく | is sitting on the floor, leaning back with hands on the floor |
| v04_floorchin | 床に座って頬杖をつく | is seated on the floor with chin resting on one hand |
| v04_floorarms | 床に座って腕を組む | is sitting on the floor with arms crossed |
| v04_chairlegs | 椅子で両脚を伸ばして座る | is sitting on a chair with legs extended forward |
| v04_chairone | 椅子で片膝を立てて座る | is sitting on a chair with one knee drawn up |
| v04_chaircross | 椅子で脚を組んで座る | is sitting on a chair with legs crossed |
| v04_chairarms | 椅子で腕を組んで座る | is sitting on a chair with arms crossed |
| v04_chairchin | 椅子で頬杖をつく | is sitting on a chair, resting the chin on one hand |
| v04_chairforward | 椅子で前かがみに座る | is seated on a chair leaning forward |
| v04_chairback | 椅子で背もたれに寄りかかる | is seated on a chair leaning back |
| v04_chairankles | 椅子で足首を交差させる | is seated on a chair with ankles crossed |
| v04_chairhands | 椅子で両手を膝に置く | is seated on a chair with both hands on the knees |
| v04_floorhandsknees | 床で両手を膝に置く | is sitting on the floor with both hands resting on the knees |
| v04_lyingstretch | 手足を伸ばして横になる | is lying with arms and legs stretched out |
| v04_lyingknees | 仰向けで両膝を立てる | is lying on the back with both knees raised |
| v04_lyingone | 仰向けで片膝を立てる | is lying on the back with one knee raised |
| v04_pronefeet | うつ伏せで足を上げる | is lying on the stomach with feet raised behind |
| v04_lyingchin | うつ伏せで頬杖をつく | is lying on the stomach and propping the chin on both hands |
| v04_lyingarms | 仰向けで両腕を広げる | is lying on the back with arms spread to either side |
| v04_armsides | 腕を体の横に下ろす | has both arms relaxed at the sides |
| v04_armbehind | 片腕を背中に回す | has one arm behind the back |
| v04_armsout | 両腕を広げる | has both arms stretched out to the sides |
| v04_leanback | 後ろに体を傾ける | is leaning the torso backward |
| v04_twist | 上半身をひねる | is twisting the torso to one side |
| v04_tiptoehands | つま先立ちで手を伸ばす | is standing on tiptoe and reaching upward |
| v04_heelkneel | 片膝を立てた膝立ち | is kneeling on one knee with the other knee raised |

### position：配置
| ID | 日本語 | 英文 |
|---|---|---|
| left | 画面左 | on the left side of the frame |
| center | 中央 | in the center of the frame |
| right | 画面右 | on the right side of the frame |
| foreground | 手前 | in the foreground |
| background | 奥 | in the background |
| leftfront | 左手前 | in the left foreground |
| rightfront | 右手前 | in the right foreground |
| leftback | 左奥 | in the left background |
| rightback | 右奥 | in the right background |

### locationAction：場所別アクション
| ID | 日本語 | 英文 | 対応背景ID |
|---|---|---|---|
| stop_alarm_clock | 目覚ましを止める | is reaching out to turn off a bedside alarm clock | bedroom, sc120_childroom, sc120_hotelroom |
| open_curtains | カーテンを開ける | is pulling open the window curtains to let in light | bedroom, living, room, sc120_childroom, sc120_hotelroom |
| make_bed | ベッドを整える | is straightening the sheets and pillows on the bed | bedroom, sc120_childroom, sc120_hotelroom |
| fold_futon | 布団を畳む | is folding a futon on the tatami floor | sc104_washitsu, sc120_ryokan |
| lay_out_futon | 布団を敷く | is spreading a futon mattress and quilt on the tatami floor | sc104_washitsu, sc120_ryokan |
| wash_face | 顔を洗う | is splashing water on their face at the sink | sc104_bathroom |
| brush_teeth | 歯を磨く | is brushing their teeth in front of the bathroom mirror | sc104_bathroom |
| dry_hair_with_dryer | 髪を乾かす | is drying their hair with a handheld hair dryer | sc104_dressing_room, sc104_bathroom, bedroom |
| groom_in_mirror | 身だしなみを整える | is checking their appearance and fixing their hair in a mirror | sc104_dressing_room, sc104_bathroom, bedroom, sc120_entryway, bg02_dressing_room_stage |
| choose_clothes | 服を選ぶ | is sliding hangers along a clothes rack to choose an outfit | sc120_closet, sc104_dressing_room, bedroom, sc120_clothes |
| put_on_shoes_at_entry | 靴を履く | is putting on shoes at the entryway step | sc120_entryway, sc120_school_entrance |
| lock_or_unlock_door | 鍵を開け閉めする | is inserting a key into the front door lock | sc120_entryway |
| hang_coat | 上着をかける | is hanging a jacket on a hanger | sc120_closet, sc120_entryway |
| check_mailbox | 郵便受けを確認する | is checking mail inside the mailbox | sc120_entryway, bg02_porch |
| receive_delivery | 宅配便を受け取る | is receiving a cardboard delivery parcel at the front door | sc120_entryway, bg02_porch |
| prepare_ingredients | 下ごしらえをする | is chopping ingredients on a cutting board with a kitchen knife | kitchen |
| cook_meal | 料理を作る | is cooking food in a pan over the kitchen stove | kitchen, bg02_school_home_economics |
| open_refrigerator | 冷蔵庫を開ける | is peering into an open refrigerator | kitchen, sc104_dining_room |
| make_hot_drink | 飲み物を淹れる | is pouring a hot drink from a kettle into a cup | kitchen, living, sc104_dining_room |
| pour_japanese_tea | 急須でお茶を淹れる | is pouring green tea from a kyusu teapot into cups | sc104_washitsu, sc104_engawa, kitchen, sc120_ryokan, bg_gm_ryokan_veranda |
| set_table | 食卓を整える | is setting plates and utensils on the table | sc104_dining_room, living, sc104_washitsu |
| clear_table | 食器を片付ける | is stacking empty plates to carry away from the table | sc104_dining_room, living, sc104_washitsu, sc120_cafeteria |
| wash_dishes | 食器を洗う | is washing dishes at the kitchen sink | kitchen |
| run_washing_machine | 洗濯機を回す | is loading clothes into the washing machine | sc104_laundry_room, bg02_laundromat |
| hang_laundry | 洗濯物を干す | is hanging clothes on a drying rack | balcony, sc104_laundry_room |
| collect_laundry | 洗濯物を取り込む | is gathering dried clothes from a laundry pole into a basket | balcony |
| fold_laundry | 洗濯物を畳む | is folding clean laundry | living, bedroom, sc104_laundry_room, sc104_washitsu |
| iron_clothes | アイロンをかける | is pressing a shirt with a steam iron on an ironing board | sc104_laundry_room, sc104_dressing_room, room |
| vacuum_floor | 掃除機をかける | is pushing a vacuum cleaner across the floor | living, room, bedroom, sc120_childroom, sc104_mansion_corridor |
| wipe_table | 拭き掃除をする | is wiping down a table with a damp cloth | living, sc104_dining_room, kitchen, sc120_study, cafe |
| tidy_cluttered_room | 散らかった部屋を片付ける | is gathering scattered papers and items off the floor | sc130_c872, room, sc120_childroom |
| open_window_ventilation | 換気する | is sliding open a window to air out the room | living, bedroom, room, kitchen, sc120_study, classroom |
| water_plants | 鉢植えに水やりする | is watering potted plants with a watering can | balcony, sc104_engawa, sc104_greenhouse, sc120_florist, garden, bg02_home_courtyard, bg02_home_garden |
| watch_tv | テレビを見る | is relaxing while watching television | living, bedroom, room, sc120_hotelroom, bg02_home_theater |
| use_remote_control | リモコンを操作する | is pointing a remote control toward the television | living, bedroom, room, bg02_home_theater |
| wrap_in_blanket | 毛布にくるまる | is wrapping a blanket around their shoulders | living, bedroom, room, sc120_camp |
| play_video_game | ゲームをする | is holding a game controller and focusing on the screen | living, sc120_childroom, room |
| relax_on_engawa | 縁側でくつろぐ | is sitting on the wooden veranda fanning themselves | sc104_engawa |
| do_stretches | ストレッチをする | is doing light stretching exercises on the floor | living, bedroom, room, sc104_washitsu, sc120_gym |
| soak_in_bath | 湯船につかる | is soaking up to the shoulders in a bathtub | sc120_bath, sc120_openbath |
| take_shower | シャワーを浴びる | is rinsing off under a shower head | sc120_shower, sc120_bath |
| dry_hair_with_towel | タオルで髪を拭く | is drying their hair with a towel | sc104_dressing_room, sc104_bathroom, bedroom, sc120_openbath |
| play_in_bubble_bath | 泡風呂で遊ぶ | is scooping up soap foam in a bubble bath | sc130_c870 |
| work_at_desk | 机で作業する | is working at a desk under a lamp | sc120_study, sc120_childroom, room, office, sc120_office_room |
| organize_bookshelf | 本棚を整理する | is sliding books into place along a bookshelf | sc120_study, sc120_childroom, living, library, sc104_bookstore |
| pack_for_tomorrow | 明日の準備をする | is packing notebooks and items into a bag for the next day | sc120_childroom, sc120_study, room, bedroom |
| make_model_or_craft | 模型や工作を作る | is assembling small parts on a desk with tweezers | sc120_childroom, sc120_study, room, sc104_workshop |
| organize_storage | 荷物を整理する | is sorting and organizing stored boxes and items | sc104_attic, sc120_basement, sc120_closet, sc120_warehouse, bg02_pantry |
| shine_flashlight | 懐中電灯で照らす | is shining a flashlight beam across dim corners | sc120_basement, sc104_attic, sc104_cave, sc120_dungeon |
| handle_tools | 工具を扱う | is organizing and handling tools on a workbench | sc120_garage, sc120_basement, sc104_workshop, sc120_factory, bg02_fire_station, bg02_farm_barn |
| maintain_car | 車の手入れをする | is wiping the hood of a parked car with a cloth | sc120_garage, sc120_parking |
| walk_stairs | 階段を上り下りする | is walking along a wide staircase holding the banister | sc104_mansion_stair |
| walk_hall_or_corridor | 広間や廊下を行き来する | is walking through a spacious hall or corridor | sc104_mansion_hall, sc104_mansion_corridor, sc104_school_corridor, bg02_home_hallway |
| turn_on_lights | 照明をつける | is flipping a wall light switch | sc104_mansion_corridor, sc104_mansion_hall, room, living, sc120_entryway |
| read_menu | メニューを見る | is looking over a printed menu | cafe, sc104_restaurant, sc120_izakaya, sc120_bar, sc120_family_restaurant, sc120_ramen, sc120_sushi |
| order_food_drink | 注文をする | is raising a hand slightly to place an order with staff | cafe, sc104_restaurant, sc120_izakaya, sc120_bar, sc120_family_restaurant, sc120_ramen, sc120_sushi, bg02_ice_cream_shop, bg02_food_truck |
| brew_coffee_at_counter | コーヒーを淹れる | is pouring hot water over coffee grounds behind the counter | cafe |
| use_laptop_at_cafe | ノートPCで作業する | is typing on a laptop beside a coffee cup | cafe, office, sc120_office_room, library |
| eat_ramen | ラーメンをすする | is lifting noodles from a steaming bowl with chopsticks | sc120_ramen, sc104_night_market, sc120_foodcourt |
| pick_sushi | 寿司をつまむ | is picking up a piece of sushi with chopsticks | sc120_sushi |
| pour_drink_at_bar | グラスにお酒を注ぐ | is pouring a drink into a glass at the counter | sc120_bar, sc120_izakaya, sc120_tavern |
| get_drink_bar | ドリンクバーで飲み物を注ぐ | is filling a cup at a self-serve drink dispenser | sc120_family_restaurant, sc120_foodcourt |
| pick_bakery_bread | パンをトングで取る | is picking up bread with tongs onto a tray | sc120_bakery |
| carry_food_tray | トレイを運ぶ | is carrying a meal tray with both hands | sc120_cafeteria, sc120_foodcourt, cafe, bg02_fast_food, bg02_buffet |
| buy_street_food | 屋台で買い食いする | is buying food from a stall counter | sc104_night_market, sc120_festival, bg02_food_truck |
| pay_at_register | 会計をする | is paying at the cash register | sc104_convenience, sc104_supermarket, sc104_bookstore, sc120_bakery, sc120_department, sc120_pharmacy, cafe, sc104_restaurant, bg02_cake_shop, bg02_fish_market |
| take_class_notes | 授業のノートを取る | is taking notes during a lesson | classroom, sc120_magic_school, bg02_university_lecture_hall |
| raise_hand_in_class | 授業で挙手する | is raising a hand at the desk to answer a question | classroom |
| write_on_blackboard | 黒板に書く | is writing on the blackboard with chalk | classroom |
| borrow_or_return_book | 本を借りる | is checking out books at the library counter | library |
| search_bookshelf | 棚から本を探す | is browsing along the bookshelves and pulling out a book | library, sc104_bookstore, sc120_study |
| use_science_equipment | 実験器具を扱う | is carefully handling flasks and test tubes at a lab bench | sc120_science, sc104_lab, sc120_alchemy |
| play_musical_instrument | 楽器を演奏する | is playing a musical instrument | sc120_music, sc104_stage, sc120_concert, bg02_music_store |
| paint_on_canvas | キャンバスに絵を描く | is painting on a canvas set on an easel with a brush | sc120_art, sc104_workshop |
| change_indoor_shoes | 上履きに履き替える | is changing shoes in front of the school shoe lockers | sc120_school_entrance |
| lean_on_rooftop_fence | 屋上の柵に寄りかかる | is resting their arms on the wire fence of the rooftop | sc104_school_rooftop, sc120_rooftop |
| rest_in_infirmary | 保健室で休む | is resting quietly on a curtained bed | sc120_infirmary, sc104_hospital_room |
| grade_papers | 書類や答案を確認する | is reviewing stacks of papers and documents at a desk | sc120_staffroom, office, sc120_office_room |
| prepare_club_activity | 部活の支度をする | is preparing sports gear or club equipment | sc120_club, sc104_gymnasium |
| run_around_schoolyard | グラウンドを走る | is jogging around the outdoor track or field | sc120_schoolyard, sc130_c829, park |
| type_on_desktop_pc | パソコンで事務作業する | is typing on a desktop computer at an office desk | office, sc120_office_room, bg02_school_computer_room |
| present_at_meeting | 会議で説明する | is gesturing toward a whiteboard or screen during a meeting | sc120_meeting, office |
| talk_on_office_phone | 電話応対をする | is holding a telephone receiver to their ear while taking notes | office, sc120_office_room, sc120_staffroom |
| use_microscope | 顕微鏡を覗く | is looking through the eyepiece of a microscope | sc104_lab, sc120_science, bg_gm_science_prep_room |
| operate_factory_machine | 機械を操作する | is operating a control panel on industrial machinery | sc120_factory, sc120_hangar, sc120_command, bg02_print_shop |
| check_inventory | 在庫を確認する | is checking items on shelves with a clipboard | sc120_warehouse, sc104_supermarket, sc120_pharmacy, bg02_pantry, bg_gm_science_prep_room, sc120_alchemy |
| doctor_examination | 診察を受ける・行う | is sitting across a desk during a medical consultation | sc120_exam |
| mail_package | 荷物を発送する | is handing a parcel over the service counter | sc120_post |
| fill_out_form | 書類を記入する | is filling out a paper form at the public counter | sc120_cityhall, sc120_post, sc120_hotellobby, bg02_police_station, bg02_hospital_reception |
| admire_exhibit | 展示品を鑑賞する | is standing and viewing a framed artwork or display case | sc104_museum, sc120_history_museum, sc104_aquarium, bg02_craft_fair |
| craft_at_workbench | 工房で製作する | is crafting or assembling an item on a workbench | sc104_workshop, sc120_alchemy |
| push_shopping_cart | ショッピングカートを押す | is pushing a shopping cart down the aisle | sc104_supermarket, sc120_mall, sc120_department, bg02_hardware_store |
| pick_item_from_shelf | 棚から商品を手に取る | is reaching for a product on a store shelf | sc104_convenience, sc104_supermarket, sc120_pharmacy, sc120_electronics, sc120_department, bg02_toy_store, bg02_pet_shop, bg02_cosmetics_store |
| browse_clothes_rack | 服を見て回る | is examining clothes hanging on a store display rack | sc120_clothes, sc120_department, sc120_mall |
| choose_flowers | 花を選ぶ | is looking closely at bouquets and potted flowers on display | sc120_florist |
| get_haircut | 髪を整えてもらう | is sitting in a salon chair wearing a haircut cape | sc120_salon |
| walk_with_shopping_bags | 買い物袋を提げて歩く | is walking while carrying shopping bags | sc104_shopping_arcade, sc120_mall, sc120_department, sc120_underground_mall, sc120_downtown |
| play_arcade_game | アーケードゲームをする | is operating the buttons and joystick of an arcade cabinet | sc120_arcade |
| sing_karaoke | カラオケで歌う | is holding a microphone and singing enthusiastically | sc120_karaoke, sc104_stage, sc120_concert |
| watch_movie_or_show | 映画・舞台を鑑賞する | is sitting in a theater seat watching the screen or stage | sc120_cinema, sc104_theater, bg02_home_theater |
| throw_bowling_ball | ボウリングを投げる | is swinging a bowling ball forward along the lane | sc120_bowling |
| play_billiards | ビリヤードをする | is leaning over a pool table aiming a cue stick | sc120_billiards |
| cheer_at_concert | ライブで盛り上がる | is cheering and waving hands toward the stage | sc120_concert, sc104_stage |
| dance_at_ball | 舞踏会で踊る | is dancing gracefully across the open floor | sc104_ballroom, sc120_wedding |
| watch_aquarium_tank | 水槽を眺める | is standing close to the glass watching swimming fish | sc104_aquarium |
| watch_zoo_animals | 動物を眺める | is leaning near a railing watching animals in the enclosure | sc104_zoo |
| walk_amusement_park | 遊園地で楽しむ | is walking around excitedly looking up at attractions | sc104_amusement_park |
| pull_suitcase | スーツケースを引く | is pulling a rolling suitcase | sc120_hotellobby, sc104_airport, station, sc120_subway, sc120_onsentown |
| look_out_view | 景色を眺める | is looking out over the scenery from the railing or window | sc120_observation, sc120_resort, balcony, sc130_c823, sc130_c824, sc130_c818, sc120_bridge, sc120_footbridge, mountain, bg02_spaceport |
| set_up_camp | キャンプの準備をする | is tending to a tent or camping gear outdoors | sc120_camp |
| pray_at_shrine_temple | 参拝する・手を合わせる | is pressing their hands together in quiet prayer | shrine, sc130_c834, sc130_c836, sc130_c837, sc120_church, sc130_c833 |
| stroll_in_garden | 庭園を散策する | is strolling slowly along a scenic garden path | garden, sc104_greenhouse, sc120_onsentown, park, sc104_cherry_avenue, sc104_flower_field, sc130_c827 |
| wait_for_train_or_bus | 電車・バスを待つ | is waiting on the platform or at the stop looking down the line | station, sc120_subway, sc120_busstop |
| hold_train_strap | つり革につかまる | is holding onto an overhead strap inside the vehicle | sc104_train_inside, sc104_bus_inside |
| look_out_transit_window | 車窓を眺める | is sitting and gazing out the passenger window | sc104_train_inside, sc104_bus_inside, sc120_shinkansen, sc120_airplane, sc120_ship, bg02_car_interior, bg02_cable_car |
| check_smartphone_waiting | スマホを確認する | is looking down and tapping on a smartphone | station, sc120_subway, sc120_busstop, sc104_train_inside, sc104_airport, cafe, street, bg02_airport_gate, bg02_car_interior, bg_gm_ryokan_veranda, bg_gm_book_cafe_loft |
| wait_at_rail_crossing | 踏切待ちをする | is standing behind the yellow line waiting at a railroad crossing | sc120_crossing |
| look_at_sea_from_harbor | 海や船を眺める | is standing by the railing looking out across the water | sc120_harbor, sc130_c785, sc130_c786, sc130_c787, sc120_ship, bg02_ferry_deck |
| cross_the_street | 横断歩道を渡る | is walking across a pedestrian crosswalk | sc120_crosswalk, street, sc120_downtown |
| take_photo_with_camera | 写真を撮る | is holding up a camera or smartphone to take a photo | street, sc104_cherry_avenue, sc104_flower_field, sc120_observation, sc104_waterfall, sc120_autumnforest, sc120_sunflower, sc130_c825, bg02_photo_studio, bg02_cable_car, bg02_botanical_garden, bg02_fountain_square, bg02_plaza, bg02_canal_street, bg02_ferry_deck, bg02_orchard, bg02_vineyard, bg02_tea_plantation, bg_gm_ryokan_veranda, bg_gm_orbital_airlock |
| walk_through_alley | 通りや路地を歩く | is strolling along the street looking around | alley, street, sc120_residential, sc120_countryroad, sc104_snowy_town, sc120_tunnel, bg02_castle_town |
| hike_in_nature | ハイキング・散策する | is hiking along a natural trail | forest, mountain, sc104_bamboo_forest, sc120_jungle, sc120_autumnforest, sc120_gorge, sc120_wetland, sc104_grassland, sc120_wheat, sc104_farmland, bg02_tea_plantation, bg02_hiking_trail |
| walk_on_beach | 砂浜を歩く | is walking barefoot along the shoreline | beach, sc130_c788, sc104_lakeside, sc104_riverbank |
| swim | 泳ぐ | is swimming through the water | sc120_pool, sc120_lap_pool, beach, sc104_underwater |
| float_in_ring | 浮き輪で浮かぶ | is floating on the water in an inflatable swim ring | sc120_pool, beach, bg02_water_park |
| fish_by_water | 釣りをする | is holding a fishing rod out over the water | sc104_riverbank, sc104_lakeside, sc130_c782, sc130_c784, sc130_c785 |
| play_in_snow | 雪遊びをする | is scooping up snow with both hands | snowfield, sc104_snowy_town, sc120_ski, sc120_glacier |
| look_up_at_night_sky | 夜空を見上げる | is tilting their head back to gaze up at the sky | sc130_c853, sc130_c854, sc130_c856, sc130_c858, sc104_school_rooftop, sc120_camp |
| shield_eyes_from_sun | 日差しを手で遮る | is raising a hand above their eyes to block the bright glare | sc104_desert, sc120_volcano, sc104_cloudscape, sc120_sunflower |
| warm_up_exercises | 準備体操をする | is doing warm-up exercises | sc120_pool, sc120_lap_pool, sc104_gymnasium, sc120_schoolyard, sc130_c829, bg02_climbing_gym |
| sit_poolside | プールサイドに座る | is sitting at the edge of the swimming pool | sc120_pool, sc120_lap_pool |
| play_tennis | テニスをする | is swinging a tennis racket on the court | sc120_tennis |
| play_baseball | 野球をする | is gripping a baseball bat in a batting stance | sc120_baseball |
| play_soccer | サッカーをする | is dribbling a soccer ball with their feet | sc120_soccer, sc120_schoolyard |
| workout_with_dumbbells | 筋トレをする | is lifting dumbbells in a training stance | sc120_gym |
| ice_skating | スケートをする | is gliding smoothly across the ice on skates | sc120_ice_rink |
| ski_or_snowboard | スキーをする | is leaning forward skiing down a snowy slope | sc120_ski |
| kneel_before_throne | 玉座の前でひざまずく | is kneeling respectfully on one knee | sc120_throne, sc104_castle |
| cast_magic_spell | 魔法を唱える | is extending a hand forward to cast a glowing spell | sc120_magic_school, sc120_magic_forest, sc120_dungeon, sc120_floating_island |
| brew_potion | ポーションを調合する | is stirring a bubbling potion over a flame | sc120_alchemy |
| explore_ruins | 遺跡やダンジョンを探索する | is walking cautiously while examining ancient stone walls | sc104_ruins, sc120_dungeon, sc104_castle, sc120_magic_forest |
| float_in_zero_gravity | 無重力で浮かぶ | is floating weightlessly in midair | sc104_space_station, sc120_space, sc120_spaceship, sc120_moonbase |
| operate_hologram_console | コンソールを操作する | is tapping buttons and sliders on a glowing control console | sc120_command, sc120_spaceship, sc104_space_station, sc120_cryosleep, bg02_hologram_room |
| walk_sci_fi_city | 未来の街を歩く | is walking through the glowing neon streets | sc120_futurecity, sc120_cyberpunk |
| inspect_mecha_in_hangar | 機体を点検する | is standing on a catwalk inspecting large machinery below | sc120_hangar |
| dive_into_pool | プールに飛び込む | is diving headfirst into the swimming pool | sc120_pool, sc120_lap_pool |
| tread_water | 水中で立ち泳ぎする | is treading water with arms outstretched | sc120_pool, sc120_lap_pool, sc104_underwater |
| kick_with_kickboard | ビート板でバタ足する | is kicking along the lane holding a foam kickboard | sc120_lap_pool, sc120_pool |
| wipe_goggles | ゴーグルを直す | is adjusting swim goggles over their forehead | sc120_lap_pool, sc120_pool |
| check_lap_timer | ラップタイムを確認する | is checking a stopwatch beside the pool lane | sc120_lap_pool |
| sunbathe_by_pool | デッキチェアでくつろぐ | is lounging on a poolside deck chair under a towel | sc120_pool, beach, sc120_resort |
| splash_water_in_pool | 水しぶきを上げる | is splashing water playfully in the pool | sc120_pool, beach |
| swim_underwater_observing | 水中を泳いで観察する | is swimming underwater with eyes open | sc104_underwater, sc120_pool |
| float_on_back | 背浮きをする | is floating on their back across the calm water | sc120_pool, beach, sc104_lakeside |
| dry_off_with_beach_towel | バスタオルで体を拭く | is drying off with a large towel after swimming | sc120_pool, sc120_lap_pool, beach |
| wash_hair_with_shampoo | シャンプーで髪を洗う | is lathering shampoo into their hair in the bath | sc120_bath, sc120_shower |
| pour_hot_water_bucket | 桶でお湯をすくう | is scooping warm water with a wooden bath bucket | sc120_bath, sc120_openbath |
| put_towel_on_head | 頭にタオルを乗せる | is resting a folded hand towel on top of their head | sc120_openbath, sc120_bath |
| wipe_shower_glass | シャワーヘッドを向ける | is spraying water from a handheld showerhead | sc120_shower |
| blow_soap_bubbles_bath | 泡を手のひらに乗せる | is holding a mound of soap bubbles on their palm | sc130_c870 |
| stroll_onsen_town | 浴衣で温泉街を歩く | is strolling along lantern-lit streets in resort wear | sc120_onsentown |
| buy_onsen_manju | 温泉街で食べ歩きする | is holding a warm snack box while walking | sc120_onsentown, sc120_festival |
| feed_birds_in_park | 鳥に餌をやる | is tossing crumbs toward birds on a park path | park, sc104_riverbank |
| sit_on_park_bench | ベンチでひと休みする | is sitting on an outdoor bench taking a breather | park, station, sc120_busstop, sc104_cherry_avenue, bg02_school_courtyard |
| toss_ball_on_lawn | 芝生で遊ぶ | is tossing a ball across a sunny lawn | park, sc104_grassland, sc120_schoolyard |
| check_trail_map | 登山地図を確認する | is unfolding a paper trail map along the mountain path | mountain, forest, sc120_camp, bg02_hiking_trail |
| use_trekking_poles | トレッキングポールで登る | is climbing a steep slope using trekking poles | mountain, sc120_volcano, sc120_glacier, bg02_hiking_trail |
| listen_to_stream | 沢音を聞きながら休む | is resting beside a clear stream, listening to the flowing water | sc130_c784, sc104_riverbank, sc120_gorge |
| cross_suspension_bridge | 吊り橋や渓谷を渡る | is walking carefully across a scenic bridge | sc120_gorge, sc120_bridge, mountain |
| photograph_cherry_blossoms | 桜を見上げる | is looking up at blooming branches overhead | sc104_cherry_avenue, garden, park |
| pick_flowers_in_field | 花畑で花を摘む | is crouching beside wildflowers inspecting the stems | sc104_flower_field, sc120_sunflower, sc104_greenhouse |
| tend_crops_in_field | 農作業をする | is tending plants along rows in an open field | sc104_farmland, sc120_wheat, sc104_greenhouse |
| walk_bamboo_path | 竹林の小径を進む | is walking along a narrow path lined with tall bamboo | sc104_bamboo_forest |
| push_through_foliage | 茂みをかき分ける | is pushing aside large leaves along a dense trail | sc120_jungle, forest, sc120_magic_forest |
| watch_waterfall_spray | 滝の水しぶきを見る | is standing near a rocky basin watching a waterfall | sc104_waterfall, sc120_gorge |
| walk_boardwalk_wetland | 木道を歩く | is walking along a wooden boardwalk over marshland | sc120_wetland |
| collect_autumn_leaves | 落ち葉を拾う | is picking up colorful fallen leaves on the ground | sc120_autumnforest, park |
| drink_canteen_desert | 水筒で水分補給する | is drinking from a canteen under harsh sunlight | sc104_desert, sc120_volcano, mountain |
| climb_cave_rocks | 洞窟の岩場を進む | is stepping carefully over wet rocks inside a cavern | sc104_cave, sc120_dungeon |
| inspect_glacier_ice | 氷河の割れ目を見る | is peering into deep blue ice formations | sc120_glacier, snowfield |
| build_snowman | 雪だるまを作る | is rolling snow to shape a snowman | snowfield, sc104_snowy_town |
| walk_pond_shore | 池のほとりを歩く | is walking along the stone edge of a quiet pond | sc130_c782, garden |
| stand_on_pier | 桟橋から水面を見る | is standing at the end of a wooden pier looking down | sc130_c785, sc130_c786, sc120_harbor |
| climb_lighthouse_stairs | 灯台を望む | is looking up toward a coastal lighthouse tower | sc130_c787, sc130_c788 |
| explore_island_shore | 島の海岸を調べる | is walking along a rocky island coastline | sc130_c788, beach |
| point_at_constellation | 星座を指さす | is pointing up toward the stars in the night sky | sc130_c854, sc130_c858, sc130_c853, bg02_planetarium |
| make_a_wish_shooting_star | 流れ星に祈る | is watching a streak of light across the dark sky | sc130_c856, sc130_c858 |
| set_up_telescope | 天体望遠鏡を覗く | is looking through a tripod telescope aimed upward | sc130_c858, sc130_c854, sc120_rooftop, bg02_observatory |
| draw_omikuji | おみくじを引く | is reading a folded paper fortune slip | shrine, sc130_c834, sc130_c836 |
| ring_temple_bell | 鐘や鈴を鳴らす | is pulling a rope to ring a bell | shrine, sc130_c834, sc130_c837 |
| walk_under_torii | 鳥居をくぐる | is walking beneath a vermilion torii gate | sc130_c836, shrine |
| visit_grave_respectfully | 墓前に花を手向ける | is placing flowers neatly in front of a gravestone | sc130_c833 |
| admire_pagoda | 塔を見上げる | is standing back to admire a multi-tiered tower | sc130_c837, sc130_c824, sc130_c825 |
| check_clock_tower | 時計の文字盤を見る | is looking up to check the time on a tower clock | sc130_c825, sc130_c824 |
| walk_past_windmill | 風車を眺める | is walking along a path beside a spinning windmill | sc130_c827, sc104_farmland |
| open_locker | ロッカーを開ける | is opening a metal locker door to grab a textbook | sc104_school_corridor, sc120_club, sc120_gym |
| walk_between_classes | 廊下を移動する | is carrying textbooks while walking down a hallway | sc104_school_corridor, sc120_school_entrance |
| eat_lunch_on_rooftop | 屋上で昼食をとる | is sitting with a lunch box on the school rooftop | sc104_school_rooftop, sc120_rooftop |
| check_shoe_locker | 下駄箱を確認する | is looking inside an assigned shoe cubby | sc120_school_entrance |
| measure_liquid_lab | ビーカーで量る | is holding up a graduated cylinder at eye level | sc120_science, sc104_lab, bg_gm_science_prep_room |
| tune_instrument | 楽器を調律する | is adjusting pegs or strings on an instrument | sc120_music |
| mix_palette_paint | パレットで絵具を混ぜる | is mixing paint colors on a wooden palette | sc120_art |
| attend_patient_bedside | 病室のベッド脇に立つ | is standing beside a hospital bed checking a chart | sc104_hospital_room, sc120_infirmary |
| pack_sports_bag | 用具を片付ける | is placing balls and gear into an equipment basket | sc104_gymnasium, sc120_club |
| distribute_handouts | 資料を配る | is holding a stack of printed handouts | sc120_staffroom, classroom, sc120_meeting |
| line_up_for_assembly | 整列して待つ | is standing at attention in an open courtyard | sc120_schoolyard, sc104_gymnasium, bg02_school_hall |
| check_lab_monitor | 計測データを確認する | is reading waveforms on a laboratory monitor | sc104_lab, office, bg02_robot_workshop |
| take_meeting_minutes | 議事録を取る | is writing notes rapidly during a meeting | sc120_meeting |
| inspect_assembly_line | ラインを点検する | is observing a conveyor line with a flashlight | sc120_factory, sc120_warehouse |
| scan_barcode_box | 荷札をスキャンする | is scanning a barcode label on a cardboard box | sc120_warehouse, sc104_convenience, sc120_post |
| listen_with_stethoscope | 聴診器を使う | is placing a stethoscope against a chest | sc120_exam, sc104_hospital_room |
| weigh_parcel | 荷物の重さを測る | is placing a parcel on a counter scale | sc120_post |
| take_queue_number | 番号札を確認する | is holding a numbered ticket and looking at the display | sc120_cityhall, sc120_post, sc120_exam, bg02_hospital_reception |
| read_museum_caption | 解説パネルを読む | is leaning slightly to read a wall exhibition plaque | sc104_museum, sc120_history_museum |
| sketch_artifacts | 資料をスケッチする | is sketching an exhibit in a small notebook | sc120_history_museum, sc104_museum |
| pick_bento_convenience | 弁当や飲み物を選ぶ | is opening a refrigerated display door | sc104_convenience, sc104_supermarket |
| wrap_bakery_item | パンを袋に入れる | is bagging pastries at a bakery counter | sc120_bakery |
| return_cafeteria_tray | 食器を返却口へ運ぶ | is carrying a tray toward the dish return slot | sc120_cafeteria, sc120_foodcourt |
| wrap_bouquet | 花束を整える | is arranging wrapped flowers with ribbon | sc120_florist |
| try_on_jacket | 鏡の前で試着する | is turning in front of a mirror trying on a jacket | sc120_clothes, sc120_mall |
| test_headphones | 家電を試す | is testing headphones or gadgets at a display counter | sc120_electronics |
| check_hair_in_salon | 仕上がりを確認する | is tilting their head to check their haircut in a mirror | sc120_salon |
| browse_arcade_passage | 地下街を通り抜ける | is walking along a bright underground concourse | sc120_underground_mall, sc104_shopping_arcade |
| window_shop_arcade | ショーウィンドウを見る | is pausing to look at goods in a shop window | sc104_shopping_arcade, sc120_downtown, sc120_mall, bg02_castle_town |
| insert_arcade_coin | コインを入れる | is inserting tokens into a game machine slot | sc120_arcade |
| pass_karaoke_mic | 歌詞モニターを見る | is reading lyrics on a wall screen while holding a mic | sc120_karaoke |
| buy_cinema_snack | ポップコーンを抱える | is holding a drink cup and snack bucket | sc120_cinema, bg02_home_theater |
| check_bowling_pins | レーンを見つめる | is watching pins scatter down a bowling lane | sc120_bowling |
| chalk_billiards_cue | キューにチョークを塗る | is rubbing chalk onto the tip of a pool cue | sc120_billiards |
| wave_penlight | ペンライトを振る | is waving a glowing light stick in time with music | sc120_concert, sc120_festival |
| curtsy_at_ball | 礼をする | is bowing politely with a graceful posture | sc104_ballroom, sc120_wedding |
| take_wedding_photo | 記念撮影のポーズをとる | is smiling brightly for a ceremonial photo | sc120_wedding |
| play_festival_game | 縁日の屋台で遊ぶ | is leaning over a festival game stall | sc120_festival, sc104_night_market |
| ride_carousel_pose | アトラクションを楽しむ | is holding onto a safety bar with a thrill | sc104_amusement_park |
| point_at_fish_tank | 魚を指さす | is pointing toward glowing fish inside a tank | sc104_aquarium |
| take_zoo_notes | 飼育看板を読む | is reading an animal enclosure sign | sc104_zoo |
| check_in_lobby | フロントで手続きする | is speaking with staff at a hotel reception desk | sc120_hotellobby, sc104_airport |
| check_departure_board | 出発案内板を見る | is looking up at a flight or train departure board | sc104_airport, station, sc120_shinkansen, bg02_airport_gate |
| read_bus_timetable | 時刻表を確認する | is checking a route timetable posted at a stop | sc120_busstop, station |
| wait_behind_crossing | 遮断機を待つ | is waiting quietly as warning lights flash | sc120_crossing |
| tap_ic_card_gate | 改札を通る | is tapping a transit card against a ticket reader | sc120_subway, station |
| eat_ekiben_on_train | 車内で食事をとる | is opening a meal box on a fold-down tray table | sc120_shinkansen, sc120_airplane |
| fasten_seatbelt | シートベルトを締める | is buckling a seat belt before takeoff | sc120_airplane, sc104_bus_inside |
| lean_on_ship_rail | デッキの手すりにつかまる | is leaning against a ship railing feeling the breeze | sc120_ship, sc120_harbor, bg02_ferry_deck |
| park_car_in_lot | 車を停める | is locking a parked car door with a key fob | sc120_parking, sc120_garage |
| walk_residential_street | 住宅街を散歩する | is walking past houses along a quiet sidewalk | sc120_residential, alley |
| walk_country_road | あぜ道・田舎道を歩く | is walking along a quiet rural road | sc120_countryroad, sc104_farmland, bg02_countryside_village, bg02_rice_paddy |
| walk_through_tunnel | トンネルを抜ける | is walking through a dimly lit tunnel | sc120_tunnel |
| walk_over_footbridge | 歩道橋を渡る | is walking up the steps of a pedestrian overpass | sc120_footbridge, sc120_bridge |
| look_down_from_skyscraper | 高層ビルを見上げる | is craning their neck to look up tall glass towers | sc130_c823, sc130_c818, sc120_downtown |
| serve_tennis_ball | サーブを打つ | is tossing a tennis ball up to serve | sc120_tennis |
| pitch_baseball | 投球フォームをとる | is winding up to throw a baseball | sc120_baseball |
| trap_soccer_ball | ボールをトラップする | is controlling a soccer ball with one foot | sc120_soccer |
| use_treadmill | ランニングマシンで走る | is jogging steadily on a gym treadmill | sc120_gym |
| spin_on_ice | リンクで滑走する | is skating in a wide arc across the ice rink | sc120_ice_rink |
| carve_ski_turn | ターンを決める | is crouching and carving a turn on skis | sc120_ski |
| sprint_track | トラックを全力疾走する | is sprinting down a running lane | sc130_c829, sc120_schoolyard |
| ascend_mansion_hall_stairs | 大広間を見渡す | is standing at the center of a grand hall looking around | sc104_mansion_hall, sc120_throne |
| inspect_castle_battlement | 城壁から見張る | is looking out from a stone castle parapet | sc104_castle |
| decipher_ruins_tablet | 石碑を調べる | is tracing carved runes on an ancient stone slab | sc104_ruins, sc120_dungeon |
| cast_wand_in_class | 杖を構える | is holding a magic wand ready to cast | sc120_magic_school, sc120_magic_forest |
| gather_glowing_herbs | 光る草木を採集する | is kneeling to pick glowing plants in the woods | sc120_magic_forest, sc120_floating_island |
| raise_mug_in_tavern | ジョッキを掲げる | is lifting a wooden mug at a tavern table | sc120_tavern, sc120_izakaya |
| look_over_floating_ledge | 浮遊島の崖端を見る | is peering over the edge of a floating island into clouds | sc120_floating_island, sc104_cloudscape |
| dock_airlock_hatch | エアロックを確認する | is checking a pressure gauge beside a hatch | sc104_space_station, sc120_spaceship, bg_gm_orbital_airlock |
| float_past_porthole | 窓の外の宇宙を見る | is floating near a viewport gazing at stars | sc120_space, sc104_space_station, sc120_spaceship |
| walk_lunar_surface | 月面を歩く | is taking slow bounding steps across lunar dust | sc120_moonbase, sc120_space |
| scan_neon_sign | ネオン街を見渡す | is standing beneath glowing signs in a rain-slick alley | sc120_cyberpunk, sc120_futurecity |
| check_flight_deck | 操縦席の計器を見る | is monitoring glowing displays on a bridge console | sc120_command, sc120_spaceship |
| inspect_cryo_pod | ポッドを調べる | is looking through the glass of a stasis pod | sc120_cryosleep |
| weld_hangar_frame | 機体フレームを整備する | is inspecting cables and armor inside a hangar | sc120_hangar, sc120_factory |
| check_pool_lane_rope | コースロープを確認する | is resting a hand on a floating lane line | sc120_pool, sc120_lap_pool |
| shake_water_from_ears | 水気を払う | is shaking water droplets off their hair near the pool | sc120_pool, sc120_lap_pool, beach |
| apply_sunscreen | 日焼け止めを塗る | is rubbing sunscreen onto their arms and shoulders | beach, sc120_pool, sc120_resort |
| collect_seashells | 貝殻を拾う | is bending down to pick up shells along the sand | beach, sc130_c788, bg02_tide_pool |
| pitch_camp_tent | テントを設営する | is securing poles and fabric to set up a tent | sc120_camp |
| tend_campfire | 焚き火を起こす | is tending firewood beside a glowing campfire | sc120_camp, forest, bg02_campsite_cabin |
| toast_marshmallow_camp | 焚き火で焼く | is holding a skewer over glowing embers | sc120_camp |
| adjust_backpack_straps | リュックを背負い直す | is tightening the shoulder straps of a hiking pack | mountain, forest, station, sc104_airport |
| take_summit_break | 山頂で一息つく | is sitting on a rock wiping sweat with a towel | mountain |
| check_compass_trail | コンパスを見る | is holding a compass flat to check direction | mountain, forest, sc104_cave, sc120_dungeon |
| sweep_engawa_leaves | 縁側や庭を掃く | is sweeping fallen leaves with a bamboo broom | sc104_engawa, garden, shrine, bg02_home_courtyard, bg02_home_garden |
| prune_garden_shrubs | 植木を手入れする | is trimming branches with garden shears | garden, sc104_greenhouse |
| write_ema_votive | 絵馬を掛ける | is hanging a wooden plaque on a rack | shrine, sc130_c834 |
| purify_hands_chozuya | 手水で手を清める | is ladling water over their hands at a stone basin | shrine, sc130_c834 |
| sweep_snow_path | 雪かきをする | is pushing snow aside with a snow shovel | snowfield, sc104_snowy_town, sc120_entryway |
| warm_hands_breath | 息を吹きかけて温める | is rubbing gloved hands together against the cold | snowfield, sc104_snowy_town, sc120_glacier |
| take_shortcut_alley | 路地を覗き込む | is peeking around a corner into a narrow alley | alley, sc120_cyberpunk |
| check_ballroom_dress | ドレスの裾を整える | is lifting the hem of formal attire slightly | sc104_ballroom, sc120_wedding |
| dust_attic_shelf | 棚の埃を払う | is brushing dust off stored shelves with a cloth | sc104_attic, sc120_basement, sc120_warehouse |
| check_iv_drip_chart | 点滴や体温を確認する | is checking a bedside monitor in a quiet room | sc104_hospital_room, sc120_infirmary |
| stretch_gym_mat | マットで体幹を鍛える | is holding a plank position on a gym mat | sc104_gymnasium, sc120_gym |
| practice_court_shots | 素振りをする | is practicing swings on an empty court | sc120_tennis, sc120_baseball |
| check_score_board | スコアボードを見る | is looking up at the stadium scoreboard | sc120_baseball, sc120_soccer, sc130_c829 |
| tie_ice_skates | スケート靴を締める | is tightening laces on ice skates at the bench | sc120_ice_rink |
| adjust_ski_goggles | スキーゴーグルを合わせる | is fitting snow goggles over their eyes | sc120_ski |
| scan_airport_gate | 搭乗口を探す | is holding a boarding pass and looking around | sc104_airport, sc120_shinkansen, bg02_airport_gate |
| buy_arcade_ticket | 券売機を操作する | is pressing buttons on a ticket vending machine | station, sc120_subway, sc120_ramen |
| carry_luggage_cart | カートを押して移動する | is pushing an airport luggage cart | sc104_airport, sc120_hotellobby |
| check_bus_route_map | 路線図を見る | is tracing a route on a transit map | station, sc120_subway, sc104_train_inside |
| look_out_bus_window | バスから外を見る | is resting chin on hand looking out the bus window | sc104_bus_inside, sc104_train_inside |
| check_parking_ticket | 駐車券を確認する | is holding a parking ticket near the gate | sc120_parking |
| inspect_under_hood | ボンネットを確認する | is leaning over an open car hood with a flashlight | sc120_garage, sc120_parking, bg02_repair_shop |
| browse_manga_rack | 雑誌コーナーを見る | is flipping through a magazine at a stand | sc104_convenience, sc104_bookstore |
| check_price_tag | 値札を確認する | is lifting a garment tag to check the price | sc120_clothes, sc120_department, bg02_flea_market |
| compare_cameras_shop | カメラを構えて試す | is holding up a camera to test the viewfinder | sc120_electronics |
| apply_hair_oil | ヘアケア剤をつける | is smoothing hair serum through their hair | sc120_salon, sc104_dressing_room |
| check_cinema_seat_ticket | 座席番号を探す | is scanning rows inside a dark theater | sc120_cinema, sc104_theater |
| adjust_stage_mic | マイクスタンドを直す | is adjusting the height of a stage microphone | sc104_stage, sc120_concert |
| ring_wedding_bell | 拍手で祝う | is clapping warmly in a ceremonial hall | sc120_wedding, sc104_theater |
| carry_festival_lantern | 提灯を提げる | is carrying a glowing paper lantern at night | sc120_festival, sc120_onsentown |
| unpack_suitcase_room | 荷物を広げる | is opening a suitcase on a bed or floor | sc120_hotelroom, sc120_ryokan, bedroom |
| pour_bath_powder | 入浴剤を入れる | is pouring bath salts into steaming tub water | sc120_bath, sc120_openbath |
| read_resort_brochure | パンフレットを読む | is reading a travel guide on a lounge chair | sc120_resort, sc120_hotellobby, cafe |
| use_binoculars_view | 双眼鏡で覗く | is holding binoculars up to scan the horizon | sc120_observation, sc120_harbor, mountain |
| check_command_radar | レーダー画面を見る | is leaning over a glowing tactical display | sc120_command, sc120_spaceship |
| open_cryo_chamber | 冷凍ポッドを操作する | is pressing a release panel beside a pod | sc120_cryosleep |
| calibrate_spell_circle | 魔方陣を描く | is tracing glowing lines in the air with fingertips | sc120_magic_school, sc120_alchemy |
| check_dungeon_map | 探索地図を広げる | is holding a parchment map under torchlight | sc120_dungeon, sc104_ruins, sc104_cave |
| serve_tavern_dish | 料理を運ぶ | is balancing plates of food toward a table | sc120_tavern, sc104_restaurant, sc120_izakaya |
| sit_on_stair_step | 階段に腰掛ける | is sitting on a wide staircase step resting | sc104_mansion_stair |
| carry_candelabra_stairs | 燭台や手すりを持つ | is descending grand stairs with one hand on the rail | sc104_mansion_stair |
| eat_cotton_candy | 綿菓子や軽食を持つ | is holding a sweet treat while walking | sc104_amusement_park, sc120_festival |
| take_zoo_photo | 動物にカメラを向ける | is aiming a camera toward an enclosure | sc104_zoo |
| feel_waterfall_mist | 水しぶきを浴びる | is holding out a hand to catch cool mist | sc104_waterfall, sc130_c784 |
| listen_bamboo_rustle | 竹の葉擦れを聞く | is standing still listening to wind through bamboo | sc104_bamboo_forest |
| wrap_scarf_sand | 砂埃から顔を守る | is shielding their face from blowing sand with a sleeve | sc104_desert |
| lie_in_grass | 草地に寝転ぶ | is lying back in tall grass looking up | sc104_grassland, sc120_wheat |
| drift_through_clouds | 雲海を見下ろす | is gazing out across a sea of clouds | sc104_cloudscape, sc120_floating_island, bg02_airship_deck |
| check_underground_map | 地下街の案内図を見る | is checking a wall map in an underground concourse | sc120_underground_mall |
| read_sheet_music | 楽譜をめくる | is turning pages on a music stand | sc120_music |
| wash_paintbrushes | 筆を洗う | is rinsing brushes in a water cup | sc120_art |
| take_cityhall_number | 窓口で順番を待つ | is seated holding a numbered slip at a counter | sc120_cityhall |
| check_high_score | ハイスコアを確認する | is leaning forward to read an arcade screen | sc120_arcade |
| pick_karaoke_song | リモコンで選曲する | is tapping songs on a karaoke tablet | sc120_karaoke |
| pick_bowling_ball | ボールを選ぶ | is lifting a bowling ball from the rack | sc120_bowling |
| line_up_cue_shot | 狙いを定める | is squinting down a billiards cue to line up a shot | sc120_billiards |
| wave_at_passing_train | 通過電車を見送る | is standing by a crossing watching a train pass | sc120_crossing |
| take_out_trash_bag | ごみ出しをする | is carrying a tied bag near a residential curb | sc120_residential |
| look_both_ways_crosswalk | 左右を確認して渡る | is glancing left and right before stepping off a curb | sc120_crosswalk |
| check_signal_crosswalk | 信号待ちをする | is waiting at the edge of a crosswalk | sc120_crosswalk, sc120_crossing |
| pause_on_footbridge | 歩道橋から車道を見る | is leaning on a guardrail watching traffic below | sc120_footbridge |
| turn_on_bike_light | 暗いトンネルを進む | is keeping close to the wall walking through a tunnel | sc120_tunnel |
| wave_along_country_road | 農道で立ち止まる | is pausing beside a guardrail along a rural road | sc120_countryroad |
| brush_wheat_stalks | 穂先をなでる | is brushing a hand lightly across golden stalks | sc120_wheat |
| check_vine_path | 足元を確かめる | is stepping over roots along a humid jungle path | sc120_jungle |
| spot_waterfowl | 水鳥を探す | is peering across reeds toward water birds | sc120_wetland, sc130_c782 |
| kneel_before_altar | 祭壇の前にひざまずく | is bowing their head in front of an altar | sc120_throne, sc120_church |
| light_votive_candle | ロウソクに火を灯す | is lighting a small candle on a stand | sc120_church |
| read_prayer_book | 聖書や冊子を開く | is holding an open book with both hands | sc120_church |
| check_suit_oxygen | 酸素残量を確認する | is checking a wrist gauge on a spacesuit | sc120_moonbase, bg02_planet_surface |
| look_at_holo_billboard | 電光掲示板を見上げる | is looking up at towering holographic ads | sc120_futurecity |
| feed_pond_carp | 池の鯉を見る | is leaning over a stone rim watching fish in a pond | sc130_c782 |
| cup_stream_water | 沢水をすくう | is cupping clear mountain water in both hands | sc130_c784 |
| watch_boats_dock | 停泊する船を見る | is watching moored boats gently bobbing | sc130_c786, bg02_canal_street |
| check_coastal_horizon | 水平線を見つめる | is shading their eyes looking toward the coast | sc130_c787 |
| look_up_at_atrium_sky | 吹き抜けを見上げる | is looking straight up between tall buildings | sc130_c818, sc130_c823 |
| walk_mill_canal | 水路沿いを歩く | is walking along a stone path beside a mill | sc130_c827, bg02_canal_street |
| adjust_flowers_grave | 線香を手向ける | is placing incense neatly before a memorial | sc130_c833 |
| stare_at_starry_zenith | 天頂を見つめる | is standing motionless gazing into deep stars | sc130_c853 |
| point_at_meteor | 流星を指さす | is pointing excitedly toward a bright meteor trail | sc130_c856 |
| float_soap_bubble | シャボン玉を吹く | is blowing a floating bubble into the air | sc130_c870 |
| step_over_mess_floor | 散らかった床をまたぐ | is picking their way carefully across a cluttered floor | sc130_c872 |
| dig_through_clutter | 山積みの荷物を探す | is rummaging through a pile of papers and boxes | sc130_c872 |
| remove_shoes_at_entry | 靴を脱ぐ | is removing shoes at the entryway step | sc120_entryway, sc120_school_entrance |
| return_book | 本を返す | is returning books at the library counter | library |
| act02_home_hallway_2 | 部屋をのぞく | is peeking through a partly open door | bg02_home_hallway |
| act02_home_courtyard_2 | 中庭で読書する | is reading a book while sitting in a courtyard | bg02_home_courtyard |
| act02_home_garden_2 | 草むしりをする | is pulling weeds out of a garden bed | bg02_home_garden |
| act02_home_garden_3 | 庭でバーベキューをする | is cooking food on an outdoor grill | bg02_home_garden |
| act02_pantry_2 | 保存食を選ぶ | is examining jars and canned food on a pantry shelf | bg02_pantry |
| act02_porch_3 | 玄関先で見送る | is waving goodbye from the front porch | bg02_porch |
| act02_ice_cream_shop_2 | アイスを選ぶ | is pointing at a flavor in an ice cream display | bg02_ice_cream_shop |
| act02_ice_cream_shop_3 | アイスを受け取る | is receiving an ice cream cone | bg02_ice_cream_shop |
| act02_cake_shop_2 | ケーキを選ぶ | is examining decorated cakes through a glass display | bg02_cake_shop |
| act02_fast_food_2 | ハンバーガーを食べる | is taking a bite of a hamburger | bg02_fast_food |
| act02_yakiniku_1 | 肉を焼く | is grilling pieces of meat on a tabletop grill | bg02_yakiniku |
| act02_yakiniku_2 | トングで焼肉を取り分ける | is serving grilled meat with tongs | bg02_yakiniku |
| act02_hotpot_1 | 鍋に具材を入れる | is adding ingredients to a steaming hot pot | bg02_hotpot |
| act02_hotpot_2 | 鍋料理を取り分ける | is ladling food into a small bowl | bg02_hotpot |
| act02_tea_house_1 | 抹茶を点てる | is whisking powdered green tea in a ceramic bowl | bg02_tea_house |
| act02_tea_house_2 | 茶碗を受け取る | is receiving a tea bowl with both hands | bg02_tea_house |
| act02_buffet_1 | 料理を皿に取る | is serving food onto a plate from a buffet tray | bg02_buffet |
| act02_toy_store_1 | ぬいぐるみを選ぶ | is comparing plush toys on a display shelf | bg02_toy_store |
| act02_pet_shop_1 | ペットを眺める | is watching small animals in a display enclosure | bg02_pet_shop |
| act02_jewelry_store_1 | 指輪を試着する | is trying a ring on a finger | bg02_jewelry_store |
| act02_jewelry_store_2 | 宝石を眺める | is examining jewelry in a glass case | bg02_jewelry_store |
| act02_shoe_store_1 | 靴を試着する | is trying on a pair of shoes while seated on a fitting bench | bg02_shoe_store |
| act02_shoe_store_2 | 鏡で足元を見る | is checking the fit of shoes in a low mirror | bg02_shoe_store |
| act02_cosmetics_store_1 | 口紅を試す | is testing a lipstick shade on the back of their hand | bg02_cosmetics_store |
| act02_stationery_store_1 | ペンを試し書きする | is testing a pen on a small sheet of paper | bg02_stationery_store |
| act02_stationery_store_2 | ノートを選ぶ | is comparing notebooks on a stationery display | bg02_stationery_store |
| act02_music_store_2 | 楽器を選ぶ | is examining instruments on display | bg02_music_store |
| act02_hardware_store_1 | 工具を選ぶ | is comparing hand tools on a display rack | bg02_hardware_store |
| act02_flea_market_2 | 掘り出し物を探す | is browsing a table of secondhand goods | bg02_flea_market |
| act02_fish_market_1 | 魚を選ぶ | is examining fresh seafood on crushed ice | bg02_fish_market |
| act02_produce_market_1 | 果物を選ぶ | is examining ripe fruit in a market crate | bg02_produce_market |
| act02_produce_market_2 | 野菜をかごに入れる | is placing vegetables in a shopping basket | bg02_produce_market |
| act02_tailor_shop_1 | 採寸する | is measuring a garment with a flexible measuring tape | bg02_tailor_shop |
| act02_tailor_shop_2 | 生地を選ぶ | is comparing fabric swatches | bg02_tailor_shop |
| act02_photo_studio_2 | 記念撮影のポーズを取る | is posing for a portrait in front of a camera | bg02_photo_studio |
| act02_laundromat_2 | 洗濯の終了を待つ | is waiting on a bench beside a running washing machine | bg02_laundromat |
| act02_school_home_economics_2 | 布を裁断する | is cutting fabric along a marked pattern | bg02_school_home_economics |
| act02_school_computer_room_2 | パソコンで課題を作る | is completing a class assignment on a computer | bg02_school_computer_room |
| act02_school_hall_2 | 講演を聴く | is listening to a speaker on a stage | bg02_school_hall, bg02_university_lecture_hall |
| act02_school_courtyard_2 | ベンチで弁当を食べる | is eating lunch from a bento box on a bench | bg02_school_courtyard |
| act02_school_gate_1 | 登校する | is walking through the school gate carrying a bag | bg02_school_gate |
| act02_school_gate_2 | 待ち合わせる | is waiting for someone at a meeting point | bg02_school_gate, bg02_plaza |
| act02_police_station_2 | 窓口で相談する | is speaking with a staff member at a service counter | bg02_police_station, bg02_hospital_reception |
| act02_fire_station_2 | ホースを整理する | is coiling a fire hose beside the equipment rack | bg02_fire_station |
| act02_dentist_1 | 歯の検診を受ける | is reclining in a dental chair during a dental checkup | bg02_dentist |
| act02_dentist_2 | 歯磨き指導をする | is demonstrating tooth brushing with a dental model | bg02_dentist |
| act02_veterinary_clinic_1 | ペットの診察を受ける | is holding a pet steady on a veterinary examination table | bg02_veterinary_clinic |
| act02_veterinary_clinic_2 | 動物をなだめる | is gently stroking a nervous animal | bg02_veterinary_clinic, bg02_animal_shelter, bg02_petting_zoo |
| act02_construction_site_1 | 図面を確認する | is examining a blueprint at a work site | bg02_construction_site |
| act02_construction_site_2 | 資材を運ぶ | is carrying building supplies | bg02_construction_site |
| act02_print_shop_2 | 印刷物を確認する | is examining a freshly printed sheet | bg02_print_shop |
| act02_radio_studio_1 | マイクに向かって話す | is speaking into a studio microphone | bg02_radio_studio |
| act02_radio_studio_2 | 台本を読む | is reading from a script held in both hands | bg02_radio_studio, bg02_news_studio, bg02_film_set |
| act02_news_studio_1 | ニュースを読む | is presenting the news at a broadcast desk | bg02_news_studio |
| act02_film_set_1 | 撮影機材を調整する | is adjusting a camera mounted on a tripod | bg02_film_set |
| act02_animal_shelter_2 | 餌を用意する | is filling an animal feeding bowl | bg02_animal_shelter |
| act02_repair_shop_2 | タイヤを点検する | is crouching beside a wheel checking the tire | bg02_repair_shop |
| act02_farm_barn_1 | 干し草を運ぶ | is carrying a bundle of hay | bg02_farm_barn |
| act02_car_interior_2 | 車内でシートベルトを締める | is fastening a seat belt inside a car | bg02_car_interior |
| act02_bicycle_parking_1 | 自転車の鍵を開ける | is unlocking a parked bicycle | bg02_bicycle_parking |
| act02_bicycle_parking_2 | 自転車を押す | is walking while pushing a bicycle | bg02_bicycle_parking |
| act02_gas_station_1 | 給油する | is holding a fuel nozzle at a parked car | bg02_gas_station |
| act02_gas_station_2 | 車の窓を拭く | is wiping a car window with a cloth | bg02_gas_station |
| act02_airport_gate_2 | 搭乗を待つ | is seated near a departure gate holding a boarding pass | bg02_airport_gate |
| act02_dance_studio_1 | 振り付けを練習する | is rehearsing a dance routine | bg02_dance_studio |
| act02_dance_studio_2 | 鏡で姿勢を確認する | is checking their posture in a wall mirror | bg02_dance_studio |
| act02_planetarium_1 | 星の投影を眺める | is reclining in a seat watching a projected star field overhead | bg02_planetarium |
| act02_observatory_2 | 観測記録を取る | is recording astronomical observations in a notebook | bg02_observatory |
| act02_pottery_studio_1 | ろくろを回す | is shaping wet clay on a spinning pottery wheel | bg02_pottery_studio |
| act02_pottery_studio_2 | 陶器に絵付けする | is painting a design on a ceramic vessel | bg02_pottery_studio |
| act02_board_game_cafe_1 | サイコロを振る | is rolling dice onto a tabletop | bg02_board_game_cafe |
| act02_board_game_cafe_2 | 駒を動かす | is moving a playing piece across a board game | bg02_board_game_cafe |
| act02_water_park_2 | ウォータースライダーを滑る | is sliding down a water slide | bg02_water_park |
| act02_petting_zoo_1 | 動物に餌をあげる | is offering food to a friendly farm animal | bg02_petting_zoo |
| act02_backstage_1 | 出番を待つ | is waiting behind a stage curtain | bg02_backstage |
| act02_backstage_2 | 小道具を準備する | is arranging stage props before a performance | bg02_backstage |
| act02_dressing_room_stage_1 | 舞台メイクをする | is applying theatrical makeup at a lighted mirror | bg02_dressing_room_stage |
| act02_craft_fair_2 | 作品を展示する | is arranging handmade crafts at a display booth | bg02_craft_fair |
| act02_basketball_court_1 | バスケットのシュートを打つ | is shooting a basketball toward a hoop | bg02_basketball_court |
| act02_basketball_court_2 | バスケットボールをドリブルする | is bouncing a basketball while moving across a court | bg02_basketball_court |
| act02_volleyball_court_1 | バレーのサーブを打つ | is serving a volleyball over a net | bg02_volleyball_court |
| act02_volleyball_court_2 | レシーブする | is receiving a volleyball with both forearms | bg02_volleyball_court |
| act02_badminton_court_1 | シャトルを打つ | is swinging a badminton racket at a shuttlecock | bg02_badminton_court |
| act02_badminton_court_2 | バドミントンのサーブを打つ | is serving a shuttlecock over a badminton net | bg02_badminton_court |
| act02_climbing_gym_1 | ボルダリングをする | is climbing a bouldering wall using colored holds | bg02_climbing_gym |
| act02_skate_park_1 | スケートボードに乗る | is riding a skateboard | bg02_skate_park |
| act02_skate_park_2 | ランプを滑る | is riding a skateboard down a curved ramp | bg02_skate_park |
| act02_golf_course_1 | クラブを振る | is swinging a golf club toward a ball | bg02_golf_course |
| act02_golf_course_2 | パットを打つ | is putting a golf ball toward a hole on a green | bg02_golf_course |
| act02_dojo_1 | 型を練習する | is practicing a martial arts form | bg02_dojo |
| act02_dojo_2 | 武道の礼をする | is bowing respectfully on a martial arts training floor | bg02_dojo |
| act02_boxing_gym_1 | サンドバッグを打つ | is punching a hanging training bag | bg02_boxing_gym |
| act02_boxing_gym_2 | グローブを着ける | is fastening a boxing glove | bg02_boxing_gym |
| act02_equestrian_arena_1 | 馬に乗る | is riding a horse | bg02_equestrian_arena |
| act02_equestrian_arena_2 | 馬の手綱を引く | is leading a horse by its reins | bg02_equestrian_arena |
| act02_table_tennis_hall_1 | 卓球のラリーをする | is hitting a table tennis ball with a paddle | bg02_table_tennis_hall |
| act02_table_tennis_hall_2 | 卓球のサーブを打つ | is tossing a table tennis ball before serving | bg02_table_tennis_hall |
| act02_botanical_garden_2 | 植物を観察する | is examining a plant and its leaves closely | bg02_botanical_garden |
| act02_hot_spring_footbath_1 | 足湯につかる | is sitting on a bench with both feet immersed in a shallow warm pool | bg02_hot_spring_footbath |
| act02_hot_spring_footbath_2 | 足元を拭く | is drying their feet with a towel | bg02_hot_spring_footbath |
| act02_campsite_cabin_2 | 薪を運ぶ | is carrying a bundle of firewood | bg02_campsite_cabin |
| act02_sauna_1 | サウナのベンチで休む | is resting on a wooden sauna bench | bg02_sauna |
| act02_sauna_2 | 汗をタオルで拭く | is wiping sweat from their forehead with a towel | bg02_sauna |
| act02_plaza_2 | 大道芸を見る | is watching a street performer in an open square | bg02_plaza |
| act02_fountain_square_1 | 噴水を眺める | is watching water spray from a fountain | bg02_fountain_square |
| act02_countryside_village_2 | 野菜を運ぶ | is carrying a basket of freshly picked vegetables | bg02_countryside_village |
| act02_orchard_1 | 果物狩りをする | is reaching into a fruit tree to pick ripe fruit | bg02_orchard |
| act02_orchard_2 | 野菜や果物をかごに入れる | is placing freshly harvested produce in a basket | bg02_orchard, bg02_vineyard, bg02_hydroponic_farm |
| act02_vineyard_1 | ぶどうを収穫する | is clipping a bunch of grapes from a vine | bg02_vineyard |
| act02_tea_plantation_1 | 茶葉を摘む | is picking fresh tea leaves from a bush | bg02_tea_plantation |
| act02_rice_paddy_1 | 田植えをする | is planting rice seedlings in a flooded field | bg02_rice_paddy |
| act02_tide_pool_1 | 潮だまりを観察する | is crouching beside a rocky tide pool examining small marine life | bg02_tide_pool |
| act02_coral_reef_1 | シュノーケリングをする | is swimming over a coral reef wearing a snorkel and mask | bg02_coral_reef |
| act02_coral_reef_2 | 魚を観察する | is watching tropical fish swimming nearby | bg02_coral_reef |
| act02_adventurers_guild_1 | 依頼書を選ぶ | is examining quest notices pinned to a wooden board | bg02_adventurers_guild |
| act02_adventurers_guild_2 | 窓口で依頼を受ける | is accepting a quest scroll at a guild counter | bg02_adventurers_guild |
| act02_blacksmith_forge_1 | 金属を打つ | is hammering a heated piece of metal on an anvil | bg02_blacksmith_forge |
| act02_blacksmith_forge_2 | 武具を修理する | is repairing a piece of armor at a forge | bg02_blacksmith_forge |
| act02_magic_library_1 | 魔導書を読む | is reading an illuminated spellbook | bg02_magic_library |
| act02_magic_library_2 | 巻物を調べる | is examining an unrolled parchment scroll | bg02_magic_library |
| act02_potion_shop_1 | 薬瓶を選ぶ | is selecting a potion bottle from a shelf | bg02_potion_shop |
| act02_potion_shop_2 | 薬草を量る | is weighing dried herbs on a small balance scale | bg02_potion_shop |
| act02_airship_deck_2 | 舵を取る | is turning a large wooden steering wheel | bg02_airship_deck |
| act02_dragon_stable_1 | 竜に餌をあげる | is offering food to a dragon | bg02_dragon_stable |
| act02_dragon_stable_2 | 鞍を整える | is adjusting the straps of a riding saddle | bg02_dragon_stable |
| act02_robot_workshop_1 | ロボットの部品を交換する | is replacing a component on a robot | bg02_robot_workshop |
| act02_hydroponic_farm_2 | 栽培装置を点検する | is inspecting an illuminated hydroponic growing rack | bg02_hydroponic_farm |
| act02_spaceport_1 | 乗船を待つ | is waiting beside a spacecraft boarding gate | bg02_spaceport |
| act02_hologram_room_2 | ホログラムの地図を拡大する | is expanding a floating holographic map with both hands | bg02_hologram_room |
| act02_planet_surface_1 | 地質サンプルを採取する | is collecting a rock sample with a geological tool | bg02_planet_surface |
| act_gm_adjust_projector_screen | プロジェクターを調整する | is adjusting a home projector lens toward a large screen | bg02_home_theater |
| act_gm_dim_theater_lights | シアターの照明を落とす | is dimming the room lights before starting a movie | bg02_home_theater |
| act_gm_label_pantry_jars | 保存瓶にラベルを貼る | is sticking a label onto a glass storage jar on a pantry shelf | bg02_pantry |
| act_gm_check_pantry_expiration | 賞味期限を確認する | is checking expiration dates on canned goods in a pantry | bg02_pantry |
| act_gm_open_courtyard_shutter | 中庭の雨戸を開ける | is sliding open shutters facing a private courtyard | bg02_home_courtyard |
| act_gm_arrange_hall_flowers | 大広間の花を飾る | is arranging fresh flowers in a tall vase inside a grand hall | sc104_mansion_hall |
| act_gm_straighten_wall_portrait | 肖像画の傾きを直す | is straightening a framed portrait along a paneled corridor | sc104_mansion_corridor |
| act_gm_dust_stair_railing | 階段の手すりを拭く | is wiping a carved wooden staircase banister with a cloth | sc104_mansion_stair |
| act_gm_open_attic_trunk | 屋根裏のトランクを開ける | is unlatching an old wooden trunk beneath sloping rafters | sc104_attic |
| act_gm_adjust_shower_temp | シャワーの水温を合わせる | is turning a mixer dial inside a glass-walled shower stall | sc120_shower |
| act_gm_fold_closet_knitwear | ニットを棚にしまう | is neatly stacking folded knitwear on a closet shelf | sc120_closet |
| act_gm_check_porch_parcel_box | 宅配ボックスを確認する | is checking a parcel locker beside the front porch | bg02_porch |
| act_gm_report_lost_item | 落とし物を届け出る | is explaining a lost item at a police reception counter | bg02_police_station |
| act_gm_inspect_fire_helmet | 防火帽を点検する | is checking the strap and shell of a fire helmet on a rack | bg02_fire_station |
| act_gm_read_health_magazine | 待合室で冊子を読む | is flipping through an informational booklet in a waiting area | bg02_hospital_reception |
| act_gm_rinse_at_dentist_basin | うがいをする | is rinsing their mouth with water from a small cup while leaning toward the dental basin | bg02_dentist |
| act_gm_check_pet_weight | ペットの体重を記録する | is recording a pet's weight on a veterinary chart beside an animal scale | bg02_veterinary_clinic |
| act_gm_put_on_hard_hat | ヘルメットをかぶる | is fastening the chin strap of a safety helmet at a work site | bg02_construction_site |
| act_gm_mix_printing_ink | インクを練る | is mixing ink with a spatula on a printing workshop tray | bg02_print_shop |
| act_gm_put_on_studio_headphones | ヘッドホンを装着する | is placing broadcast headphones over both ears before a recording | bg02_radio_studio |
| act_gm_check_teleprompter | 原稿モニターを確認する | is glancing at a studio monitor before going on air | bg02_news_studio |
| act_gm_check_clapboard | カチンコを構える | is holding a film slate in front of a studio camera | bg02_film_set |
| act_gm_clean_shelter_cage | ケージを掃除する | is wiping the floor of an empty animal enclosure with a cloth | bg02_animal_shelter |
| act_gm_organize_wrench_set | レンチを並べる | is arranging wrenches by size on a repair shop cart | bg02_repair_shop |
| act_gm_hang_barn_lantern | ランタンを掛ける | is hanging a lantern from a wooden beam inside a barn | bg02_farm_barn |
| act_gm_step_back_from_painting | 離れて構図を見る | is stepping back a few paces to view a framed painting | sc104_museum |
| act_gm_connect_meeting_cable | 映像ケーブルをつなぐ | is plugging a presentation cable into a conference table port | sc120_meeting |
| act_gm_adjust_exam_lamp | 診察灯の向きを直す | is tilting an examination lamp above a medical couch | sc120_exam |
| act_gm_check_cityhall_guide | 案内板を指さす | is tracing a department list on a municipal lobby board | sc120_cityhall |
| act_gm_compare_artifact_card | 展示目録と照合する | is comparing a printed guide sheet against a glass display case | sc120_history_museum |
| act_gm_count_coins_candy | 小銭を数える | is counting coins in one palm in front of candy shelves | bg_gm_dagashi_shop |
| act_gm_pick_retro_snack | 駄菓子を選ぶ | is reaching into a wire basket to pick out small snacks | bg_gm_dagashi_shop |
| act_gm_hold_fishing_bucket | バケツを覗き込む | is peering into a small bucket sitting on concrete blocks | bg_gm_breakwater |
| act_gm_lean_against_tetrapod | 波消ブロックに腰掛ける | is sitting carefully on a concrete seawall block facing the ocean | bg_gm_breakwater |
| act_gm_watch_dryer_spin | 乾燥機の回転を見る | is watching clothes tumble behind the round glass door of a dryer | bg02_laundromat |
| act_gm_read_pocketbook_wait | 文庫本をめくる | is turning a page of a small paperback while waiting | bg02_laundromat, bg_gm_capsule_hotel_pod |
| act_gm_adjust_pod_vent | 空調ダイヤルを回す | is adjusting a small ventilation knob beside a bunk wall | bg_gm_capsule_hotel_pod |
| act_gm_pull_curtain_pod | 仕切りカーテンを引く | is drawing a privacy curtain across the entrance of a sleeping pod | bg_gm_capsule_hotel_pod |
| act_gm_aim_claw_machine | アームの位置を合わせる | is pressing buttons to align a claw above a plush prize | bg_gm_arcade_prizecatcher |
| act_gm_hug_won_plush | 景品を抱える | is holding a newly won plush toy against their chest | bg_gm_arcade_prizecatcher |
| act_gm_patch_server_cable | LANケーブルを差し込む | is plugging a network cable into a rack switch port | bg_gm_server_room |
| act_gm_check_rack_leds | ランプ状態を確認する | is reading status indicators along a server cabinet with a tablet | bg_gm_server_room |
| act_gm_crush_herb_leaf | 葉の香りを確かめる | is gently rubbing a fresh herb leaf between fingertips | bg_gm_herb_garden |
| act_gm_snip_rosemary | ハーブを摘み取る | is clipping herb stems with small garden scissors | bg_gm_herb_garden |
| act_gm_stir_cauldron_soup | 大鍋をかき混ぜる | is stirring a steaming pot over a hearth with a long ladle | bg_gm_guild_kitchen |
| act_gm_knead_bread_dough | 生地をこねる | is pressing and folding bread dough on a floured wooden table | bg_gm_guild_kitchen |
| act_gm_check_plaza_map | 広場の案内図を見る | is checking a standing map board in a town square | bg02_plaza, bg02_fountain_square |
| act_gm_toss_coin_fountain | 噴水を見つめて休む | is resting on a stone ledge beside a splashing fountain | bg02_fountain_square |
| act_gm_lean_canal_bridge | 運河沿いの欄干にもたれる | is leaning lightly on a waterside railing beside a canal | bg02_canal_street |
| act_gm_carry_harvest_crate | 収穫箱を運ぶ | is carrying a wooden crate along a narrow village lane | bg02_countryside_village |
| act_gm_check_alley_sign | 路地の看板を見上げる | is looking up at a small hanging sign in a narrow alley | alley |
| act_gm_check_orchard_branch | 果実の熟れ具合を確認する | is lifting a fruit-laden branch to inspect its ripeness | bg02_orchard |
| act_gm_check_vine_trellis | ぶどうのつるを整える | is guiding grapevines along a wooden trellis wire | bg02_vineyard |
| act_gm_inhale_tea_breeze | 茶畑の風を感じる | is pausing between rows of tea bushes taking a deep breath | bg02_tea_plantation |
| act_gm_check_paddy_water | 水路の水位を確認する | is crouching beside a rice paddy checking the water flow | bg02_rice_paddy |
| act_gm_poke_tidepool_shell | 潮だまりに手を伸ばす | is carefully reaching toward a small shell in a shallow tide pool | bg02_tide_pool |
| act_gm_hover_coral_reef | サンゴの上を漂う | is hovering calmly above colorful coral formations | bg02_coral_reef |
| act_gm_tie_hiking_shoelace | 靴ひもを締め直す | is crouching on a rocky trail to retie hiking boots | bg02_hiking_trail |
| act_gm_adjust_car_mirror | ルームミラーを合わせる | is adjusting the rearview mirror inside a parked car | bg02_car_interior |
| act_gm_feel_ferry_wind | 甲板で潮風を受ける | is standing on an open ferry deck letting wind blow through their hair | bg02_ferry_deck |
| act_gm_photograph_valley_cabin | ゴンドラから下を見下ろす | is looking down through the glass window of a cable car cabin | bg02_cable_car |
| act_gm_align_bicycle_stand | スタンドを立てる | is kicking down the stand of a bicycle in a parking area | bg02_bicycle_parking |
| act_gm_check_receipt_fuel | レシートを確認する | is checking a printed receipt beside a fuel pump | bg02_gas_station |
| act_gm_wipe_ramen_counter | カウンターを拭く | is wiping down a wooden counter in front of steaming bowls | sc120_ramen |
| act_gm_check_spice_rack | 調味料を並べる | is lining up small condiment jars along a ramen counter | sc120_ramen |
| act_gm_stir_broth_ladle | スープの灰汁を取る | is skimming a simmering broth pot with a small ladle | sc120_ramen |
| act_gm_sort_lab_beakers | ビーカーを棚に戻す | is returning clean glass beakers to a wooden cabinet | bg_gm_science_prep_room |
| act_gm_check_specimen_label | 標本ラベルを確認する | is reading a handwritten tag on a glass specimen jar | bg_gm_science_prep_room |
| act_gm_slide_shoji_garden | 障子を開けて庭を見る | is sliding a paper screen open to look out at a garden | bg_gm_ryokan_veranda |
| act_gm_fold_zabuton | 座布団を整える | is straightening floor cushions along a sunlit veranda | bg_gm_ryokan_veranda |
| act_gm_chalk_bowling_fingers | 指の具合を確かめる | is flexing fingers before picking up a bowling ball | sc120_bowling |
| act_gm_check_score_monitor | スコア画面を見る | is glancing up at an overhead bowling score display | sc120_bowling |
| act_gm_line_up_approach | 助走位置を合わせる | is aligning their stance at the foul line with a ball in hand | sc120_bowling |
| act_gm_nock_bamboo_arrow | 矢をつがえる | is fitting a feathered arrow onto a bowstring at full focus | bg_gm_kyudo_dojo |
| act_gm_inspect_bowstring | 弦の張りを確かめる | is checking the tension and wax on a longbow string | bg_gm_kyudo_dojo |
| act_gm_bow_toward_target | 的に向かって礼をする | is giving a composed bow before stepping onto the shooting line | bg_gm_kyudo_dojo |
| act_gm_pull_artbook_loft | 画集を抜き取る | is sliding a thick art book from a loft bookshelf | bg_gm_book_cafe_loft |
| act_gm_bookmark_page_cafe | しおりを挟む | is placing a ribbon bookmark inside an open hardcover book | bg_gm_book_cafe_loft |
| act_gm_set_mug_coaster | マグカップを置く | is setting a ceramic mug onto a cork coaster beside notes | bg_gm_book_cafe_loft |
| act_gm_drop_crystal_flask | 結晶をフラスコに入れる | is dropping a glowing shard into a bubbling glass flask | sc120_alchemy |
| act_gm_trace_alchemy_circle | 魔法陣の線をなぞる | is tracing the lines of a chalk magic circle on a stone workbench | sc120_alchemy |
| act_gm_weigh_herb_powder | 粉薬を天秤にかける | is balancing powdered herbs on a brass apothecary scale | sc120_alchemy |
| act_gm_seal_helmet_latch | スーツの留め具を確認する | is checking the collar seal and latches of a pressure suit | bg_gm_orbital_airlock |
| act_gm_look_at_earth_horizon | 窓越しの地球を見つめる | is gazing silently through a thick viewport at the horizon | bg_gm_orbital_airlock |
| v04act_eat | 食事をする | is eating a meal | kitchen, cafe, sc104_dining_room, sc104_restaurant, sc104_night_market, sc120_izakaya, sc120_family_restaurant, sc120_cafeteria, bg02_food_truck, bg02_board_game_cafe, bg_gm_book_cafe_loft |
| v04act_snack | 軽食を食べる | is eating a snack | park, cafe, station, sc104_restaurant, sc104_night_market, sc104_amusement_park, sc120_cafeteria, sc120_subway, bg02_board_game_cafe, bg_gm_book_cafe_loft |
| v04act_drink | 飲み物を飲む | is drinking a beverage | park, cafe, sc104_restaurant, sc104_night_market, sc104_amusement_park, sc120_bar, sc120_cafeteria, sc120_cyberpunk, bg02_board_game_cafe, bg_gm_book_cafe_loft |
| v04act_sofa | ソファに座る | is sitting on a sofa | living, sc120_hotelroom, sc120_hotellobby, sc120_resort, bg02_hospital_reception, bg_gm_capsule_hotel_pod |
| v04act_bench | ベンチに座る | is sitting on a bench | park, station, garden, sc104_amusement_park, sc104_zoo, sc120_busstop, sc120_subway, bg02_plaza, bg02_fountain_square |
| v04act_bed | ベッドに腰掛ける | is sitting on the edge of a bed | bedroom, sc104_hospital_room, sc120_hotelroom, sc120_hotellobby, sc120_resort, bg_gm_capsule_hotel_pod |

### status：状態
| ID | 日本語 | 英文 |
|---|---|---|
| sweat | 汗ばむ | has a light sheen of perspiration |
| sweaty | 汗だく | has visible beads of sweat |
| dripping | 汗が滴る | has drops of sweat running down the skin |
| waterdrops | 水滴 | has water droplets on the skin |
| wet | ずぶ濡れ | is soaked with water |
| damp | 軽く濡れる | is slightly damp |
| steam | 湯気 | has wisps of steam rising nearby |
| drying | 乾きかけ | is drying after getting wet |
| mud | 泥 | has mud stains |
| sand | 砂 | has grains of sand adhering to the surface |
| dust | 埃 | is dusty |
| soot | 煤 | has dark soot smudges |
| snowdust | 雪 | has patches of clinging snow |
| foam | 泡 | has patches of soap foam |
| paint | ペンキ | has splashes of paint |
| food | 食べ物の汚れ | has visible food stains |
| cream | クリーム | has smears of cream |
| grass | 草汚れ | has green grass stains |
| makeup | 化粧崩れ | has smudged makeup |
| bedhead | 寝ぐせ | has messy bedhead |
| messyhair | 乱れ髪 | has disheveled hair |
| wethair | 濡れ髪 | has wet strands of hair |
| damphair | 湿った髪 | has slightly damp hair |
| static | 静電気 | has hair strands raised by static electricity |
| frizzy | 髪の広がり | has frizzy, spread-out hair |
| windhair | 風で乱れる | has wind-tousled hair |
| loosehair | 結び目がほどける | has loosened hair ties and loose strands |
| tired | 疲労 | looks exhausted |
| sick | 体調不良 | looks unwell |
| fever | 発熱 | has flushed cheeks and a feverish appearance |
| cold | 風邪 | has a stuffy, tired appearance |
| shiver | 震え | is shivering |
| pant | 息切れ | is visibly out of breath |
| sore | 筋肉痛 | looks physically sore and stiff |
| sunburn | 日焼け | has sunburned skin |
| chilled | 冷え | looks cold and chilled |
| hot | 暑さ | looks overheated |
| pale | 顔色が悪い | has a pale complexion |
| awake | 目覚めている | is awake and alert |
| drowsy | 眠気 | looks drowsy |
| doze | 居眠り | is dozing |
| sleep | 熟睡 | is sound asleep |
| dazed | ぼんやり | looks dazed |
| drunk | 酔っている | looks intoxicated |
| unconscious | 気絶 | is unconscious |
| scrape | 擦り傷 | has a minor scrape |
| cut | 切り傷 | has a small non-graphic cut |
| bruise | あざ | has a bruise |
| bump | 打撲 | has a swollen bruise |
| bandage | 包帯 | has a bandage |
| plaster | 絆創膏 | has an adhesive dressing |
| scratch | 引っかき傷 | has small scratch marks |
| sc104_raindrops_clothes | 服に雨粒 | has scattered rain droplets on the outer clothing |
| sc104_frost | 霜が付く | has small frost crystals along the outer clothing |
| sc104_flour | 小麦粉が付く | has visible flour dust on the clothing and hands |
| sc104_pollen | 花粉が付く | has a light coating of pollen dust on the clothing |
| sc104_ink_stains | インク汚れ | has small ink stains on the fingers |
| sc104_frizzy_hair | くせ毛が広がる | has frizzy strands that lift away from the main hair shape |
| sc104_snow_hair | 髪に雪が積もる | has a light dusting of snow on the hair |
| sc104_sleep_marks | 寝跡 | has faint temporary pillow creases on one cheek |
| sc104_goosebumps | 鳥肌 | has fine goosebumps on visible skin |
| sc104_red_nose | 鼻が赤い | has a visibly reddened nose |
| sc104_swollen_eyes | 泣きはらした目 | has slightly puffy eyelids after crying |
| sc104_hungry | 空腹 | is visibly hungry and holding the stomach |
| sc104_full_stomach | 満腹 | has a contented, comfortably full expression after eating |
| sc104_dizzy | めまい | is feeling dizzy and steadying themselves |
| sc104_asleep_sitting | 座ったまま眠る | is asleep while sitting upright |

### special：複数人行動
| ID | 日本語 | 英文 | 人数 |
|---|---|---|---|
| face | 向かい合う | {A} and {B} face each other. | 2 |
| side | 横に並ぶ | {A} and {B} stand side by side. | 2 |
| backs | 背中合わせ | {A} and {B} stand back to back. | 2 |
| sit | 並んで座る | {A} and {B} sit side by side. | 2 |
| gaze | 見つめ合う | {A} and {B} look into each other’s eyes. | 2 |
| hug | 抱き合う | {A} and {B} hug each other. | 2 |
| embrace | 抱きしめる | {A} wraps both arms around {B}. | 2 |
| sidehug | 肩を抱く | {A} puts an arm around {B}’s shoulders. | 2 |
| hands | 手をつなぐ | {A} and {B} hold hands. | 2 |
| handshake | 握手する | {A} shakes hands with {B}. | 2 |
| highfive | ハイタッチ | {A} and {B} give each other a high five. | 2 |
| lean | 寄り添う | {A} leans gently against {B}. | 2 |
| headpat | 頭をなでる | {A} gently pats {B} on the head. | 2 |
| lap | 膝枕をする | {A} rests their head on {B}’s lap. | 2 |
| piggyback | おんぶする | {A} carries {B} on their back. | 2 |
| shoulders | 肩車する | {A} carries {B} on their shoulders. | 2 |
| carry | お姫様抱っこ | {A} carries {B} in their arms, supporting their back and knees. | 2 |
| help | 手を貸す | {A} helps {B} to stand up. | 2 |
| point | 指差す | {A} points toward {B}. | 2 |
| talk | 話しかける | {A} speaks to {B}. | 2 |
| listen | 話を聞く | {A} listens attentively to {B}. | 2 |
| give | 物を渡す | {A} hands an object to {B}. | 2 |
| follow | 後ろを歩く | {A} walks behind {B}. | 2 |
| photo | 一緒に写真を撮る | {A} and {B} pose together for a photograph. | 2 |
| circle | 輪になって集まる | {ALL} gather in a circle. | 2 |
| grouphug | みんなで抱き合う | {ALL} share a group hug. | 2 |
| fistbump | グータッチ | {A} and {B} bump fists. | 2 |
| dance | 一緒に踊る | {A} and {B} dance together while holding hands. | 2 |
| shouldertap | 肩を叩く | {A} gently taps {B} on the shoulder. | 2 |
| support | 肩を貸す | {A} supports {B} while walking. | 2 |
| readtogether | 一緒に読む | {A} and {B} sit side by side reading a book together. | 2 |
| race | 並んで走る | {A} and {B} run side by side. | 2 |
| salutepair | 敬礼する | {A} salutes {B}. | 2 |
| sc104_catch_fall | 転びそうな相手を支える | {A} catches {B} as they stumble, supporting them to keep them from falling. | 2 |
| sc104_help_stand | 立ち上がるのを助ける | {A} takes {B}'s hand and helps them rise to their feet. | 2 |
| sc104_support_sit | 座るのを手伝う | {A} steadily supports {B} as they lower themselves into a seated position. | 2 |
| sc104_brush_hair | 髪を整える | {A} carefully brushes {B}'s hair. | 2 |
| sc104_tie_ribbon | リボンを結んであげる | {A} neatly ties a ribbon for {B}. | 2 |
| sc104_fix_collar | 襟を直す | {A} gently straightens {B}'s collar. | 2 |
| sc104_share_umbrella | 相合傘 | {A} holds an umbrella over both {A} and {B}. | 2 |
| sc104_tea_service | お茶を注ぐ | {A} pours tea into a cup in front of {B}. | 2 |
| sc104_share_meal | 一緒に食事する | {A} and {B} sit together and enjoy a meal. | 2 |
| sc104_present_gift | プレゼントを渡す | {A} presents a wrapped gift to {B}. | 2 |
| sc104_peek_together | 一緒に覗き込む | {A} and {B} lean toward the same object to examine it. | 2 |
| sc104_hide_behind | 相手の後ろに隠れる | {A} hides behind {B}, peeking out from one side. | 2 |
| sc104_lean_shoulder | 肩にもたれる | {A} rests their head against {B}'s shoulder. | 2 |
| sc104_arm_in_arm | 腕を組んで歩く | {A} and {B} walk side by side with their arms linked. | 2 |
| sc104_rock_paper_scissors | じゃんけん | {A} and {B} play rock-paper-scissors facing one another. | 2 |
| sc104_card_game | カードで遊ぶ | {ALL} sit around a table playing cards. | 2 |
| sc104_board_game | ボードゲーム | {ALL} gather around a board game, taking turns making moves. | 2 |
| sc104_tug_rope | 綱引き | {A} and {B} pull opposite ends of a rope in a tug-of-war game. | 2 |
| sc104_chase | 追いかけっこ | {A} runs after {B} in a playful game of chase. | 2 |
| sc104_dance_ballroom | ペアダンス | {A} and {B} hold a ballroom dance frame and move together. | 2 |
| sc104_team_photo | 集合写真の整列 | {ALL} arrange themselves in staggered rows and face the camera. | 2 |
| sc104_back_to_back_sit | 背中合わせで座る | {A} and {B} sit back to back on the ground. | 2 |
| sc104_show_book | 本を見せる | {A} turns an open book toward {B} to show its pages. | 2 |
| sc104_wipe_face | 顔の汚れを拭く | {A} uses a small cloth to gently wipe dirt from {B}'s face. | 2 |
| sc130_s57 | 耳打ちする | {A} leans close to whisper into {B}'s ear. | 2 |
| sc130_s58 | 相手の頬を両手で包む | {A} gently cups {B}'s cheeks with both hands. | 2 |
| sc130_s59 | 相手に帽子を被せる | {A} places a hat on {B}'s head. | 2 |
| sc130_s60 | 相手の靴紐を結ぶ | {A} kneels to tie {B}'s shoelaces. | 2 |
| sc130_s61 | 額を合わせる | {A} and {B} gently touch their foreheads together. | 2 |
| sc130_s63 | 指切りをする | {A} and {B} link their little fingers in a pinky promise. | 2 |
| sc130_s64 | 背中をさする | {A} gently rubs {B}'s back in reassurance. | 2 |
| sc130_s66 | 乾杯する | {A} and {B} clink their drinking glasses together. | 2 |
| sc130_s67 | 一緒に料理する | {A} and {B} prepare food together at the same counter. | 2 |
| sc130_s68 | 一緒に楽器を演奏する | {A} and {B} perform music together. | 2 |
| sc130_s69 | 駆け寄って出迎える | {A} runs toward {B} with arms open to greet them. | 2 |
| sc130_s70 | 相手に上着を掛ける | {A} drapes a jacket over {B}'s shoulders. | 2 |
| sc130_s71 | 一緒に荷物を持つ | {A} and {B} carry a large object together, each supporting one end. | 2 |
| sc130_s72 | 相手の手を引いて走る | {A} leads {B} by the hand as they run together. | 2 |
| v04_selfie | 一緒に自撮りする | {A} and {B} pose together for a selfie. | 2 |
| v04_backhug | 後ろから抱きしめる | {A} hugs {B} from behind. | 2 |
| v04_mirror | 鏡のようにポーズを合わせる | {A} and {B} mirror each other’s pose. | 2 |
| v04_race | かけっこする | {A} and {B} run side by side in a friendly race. | 2 |
| v04_cheer | 応援する | {A} cheers for {B}. | 2 |
| v04_show | 見せ合う | {A} shows an object to {B}. | 2 |
| v04_teamhelp | 二人で一人を手伝う | {B} and {C} help {A} with a task. | 3 |
| v04_triochat | 三人で会話する | {ALL} talk together as a group of three. | 3 |
| v04_trioheart | 三人でハートポーズ | {ALL} make heart-shaped gestures together. | 3 |
| v04_triodance | 三人で踊る | {ALL} dance together. | 3 |
| v04_triocheer | 二人で一人を応援する | {B} and {C} cheer for {A}. | 3 |
| v04_trioselfie | 三人で自撮りする | {ALL} pose together for a three-person selfie. | 3 |
| v04_triohand | 三人で手をつなぐ | {ALL} hold hands in a group of three. | 3 |
| v04_trioassist | 二人で一人に手を貸す | {B} and {C} each offer a hand to {A}. | 3 |
| v04_groupchat | みんなで歓談する | {ALL} have a lively group conversation. | 4 |
| v04_groupcheer | みんなで応援する | {ALL} cheer together. | 4 |
| v04_groupdance | グループダンス | {ALL} dance together as a group. | 4 |
| v04_groupgame | みんなでゲームをする | {ALL} play a game together. | 4 |
| v04_grouptoast | みんなで乾杯 | {ALL} raise their glasses together. | 4 |
| v04_groupphoto | 集合写真を撮る | {ALL} pose together for a group photograph. | 4 |
| v04_groupcircle | 輪になって手をつなぐ | {ALL} join hands in a circle. | 4 |
| v04_groupwave | みんなで手を振る | {ALL} wave together. | 4 |


## v0.9.0 状態追加項目

- status の任意項目: color（色の英文またはRGB）、transparency（0～100、未指定はnull）、flowDirection（方向の英文）、amount（量の英文）、force（勢いの英文）。状態の部位は location に指定。成人向けの非性的な入浴状態 bathAdult09 は、成人と明示されている場合のみ適用。
- 新規状態ID: liquidDrip09, liquidFlow09, splash09, spray09, crumbs09, bathAdult09。行動ID: spitDrink09, spitNose09, blowDrink09。最新の一覧はアプリから出力してください。
