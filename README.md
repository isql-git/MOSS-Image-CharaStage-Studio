# MOSS-Image CharaStage Studio v0.1 (Beta)

MOSS-Image向けの非公式キャラクター・シーン作成ツールです。画像生成用のプロンプトを視覚的な設定で組み立てられます。

- キャラクター・衣装・シーンの編集
- 簡易構図プレビュー、ランダムシーン生成
- MOSS-Image用の自然文・Bounding Boxes出力
- Stable Diffusion向けタグ風プロンプト出力（補助機能）
- WanGP連携による画像生成

## 利用方法

- 単体版：`MOSS-Image-CharaStage-Studio-v0.1.html` をブラウザで開く。
- WanGP連携版：このリポジトリ一式をWanGPの `plugins/wan2gp-moss-prompt-generator/` に配置し、WanGPを再起動。Apps & PlugIn Managerで有効にする。旧版がある場合は同じフォルダへ上書きし、ユーザーデータを保持する。

詳しくは[取扱説明書](MOSS-Image-CharaStage-Studio-Manual-v0.1.md)を参照してください。

## 仕様書

- [キャラクターインポート用仕様書](MOSS-Image-CharaStage-Studio-Character-JSON-Spec-v1.md)
- [追加ファイル仕様書](MOSS-Additional-File-Spec-v1.md)

## 注意事項

ベータ版です。SD向け出力はポジティブプロンプト作成の補助機能です。モデルごとのタグやネガティブプロンプトは利用者側で調整してください。
画像への独自シーン情報の埋め込みは初期設定で無効です。
本ツールはMOSS-ImageおよびWanGP本体とは独立した非公式ツールです。
