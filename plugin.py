"""MOSS-Image CharaStage Studio bridge. Uses the WanGP generation queue."""
import copy
import os
import struct
import tempfile
import zlib
import io
import inspect
import re
import time
import json
import secrets
import threading
import traceback
from pathlib import Path
from uuid import uuid4
from shared.utils.plugins import WAN2GPPlugin

ROOT = Path(__file__).resolve().parent
DEFAULTS = ROOT / "defaults.json"

def embed_scene_png(path, metadata):
    """Insert uncompressed UTF-8 iTXt without re-encoding pixels or other chunks."""
    raw = path.read_bytes()
    magic = b"\x89PNG\r\n\x1a\n"
    if not raw.startswith(magic):
        raise ValueError("PNG以外の画像")
    payload = b"moss_scene\0\0\0\0\0" + json.dumps(metadata, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    if len(payload) > 8 * 1024 * 1024:
        raise ValueError("シーンデータが大きすぎます")
    chunk_type = b"iTXt"
    chunk = struct.pack(">I", len(payload)) + chunk_type + payload + struct.pack(">I", zlib.crc32(chunk_type + payload) & 0xffffffff)
    result = bytearray(magic)
    pos = 8
    while pos + 12 <= len(raw):
        n = struct.unpack_from(">I", raw, pos)[0]
        end = pos + 12 + n
        if end > len(raw):
            raise ValueError("PNGが破損しています")
        kind = raw[pos+4:pos+8]
        if kind == b"IEND":
            result.extend(chunk)
            result.extend(raw[pos:])
            break
        if not (kind in (b"iTXt", b"tEXt", b"zTXt") and raw[pos+8:pos+8+n].startswith(b"moss_scene\0")):
            result.extend(raw[pos:end])
        pos = end
    else:
        raise ValueError("PNGのIENDが見つかりません")
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
            tmp = Path(f.name)
            f.write(result)
        os.replace(tmp, path)
    finally:
        if tmp is not None and tmp.exists():
            tmp.unlink()


JPEG_SCENE_MAGIC = b"MOSS_SCENE\0"
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg"}

def embed_scene_jpeg(path, metadata):
    """Dedicated APP15 chunks preserve existing EXIF, XMP and compressed pixels."""
    raw = path.read_bytes()
    if not raw.startswith(b"\xff\xd8"):
        raise ValueError("JPEGではありません")
    payload = json.dumps(metadata, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    if len(payload) > 8 * 1024 * 1024:
        raise ValueError("シーンデータが大きすぎます")
    limit = 65000
    count = max(1, (len(payload) + limit - 1) // limit)
    chunks = bytearray()
    for i in range(count):
        block = JPEG_SCENE_MAGIC + struct.pack(">HHI", i, count, zlib.crc32(payload) & 0xffffffff) + payload[i*limit:(i+1)*limit]
        chunks.extend(b"\xff\xef" + struct.pack(">H", len(block)+2) + block)
    # Keep all foreign segments exactly, remove only our previous APP15 chunks.
    out = bytearray(raw[:2]); pos = 2
    while pos < len(raw):
        start = pos
        if raw[pos] != 255:
            raise ValueError("JPEGヘッダーが不正です")
        while pos < len(raw) and raw[pos] == 255:
            pos += 1
        if pos >= len(raw):
            raise ValueError("JPEGが破損しています")
        marker = raw[pos]; pos += 1
        if marker == 0xda: # SOS: never decode or modify the compressed scan.
            out.extend(chunks); out.extend(raw[start:]); break
        if marker == 0xd9:
            raise ValueError("JPEG画像データが見つかりません")
        if marker == 0x01 or 0xd0 <= marker <= 0xd7:
            out.extend(raw[start:pos]); continue
        if pos+2 > len(raw):
            raise ValueError("JPEGが破損しています")
        n=struct.unpack_from(">H", raw, pos)[0]; end=pos+n
        if n<2 or end>len(raw):
            raise ValueError("JPEGが破損しています")
        if not (marker == 0xef and raw[pos+2:end].startswith(JPEG_SCENE_MAGIC)):
            out.extend(raw[start:end])
        pos=end
    else:
        raise ValueError("JPEG画像データが見つかりません")
    tmp=None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
            tmp=Path(f.name); f.write(out)
        os.replace(tmp,path)
    finally:
        if tmp is not None and tmp.exists(): tmp.unlink()

def pick_windows_image(folder):
    """Use the Windows common file dialog on the local interactive desktop."""
    import base64
    import subprocess
    script = r"""
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Windows.Forms
$owner = New-Object System.Windows.Forms.Form
$owner.ShowInTaskbar = $false
$owner.Opacity = 0
$owner.TopMost = $true
$owner.Width = 1
$owner.Height = 1
$dialog = New-Object System.Windows.Forms.OpenFileDialog
try {
    $dialog.Title = 'MOSS-Image CharaStage Studio - Open image'
    $dialog.Filter = 'PNG / JPEG (*.png;*.jpg;*.jpeg)|*.png;*.jpg;*.jpeg|PNG (*.png)|*.png|JPEG (*.jpg;*.jpeg)|*.jpg;*.jpeg'
    $dialog.FilterIndex = 1
    $dialog.Multiselect = $false
    $dialog.CheckFileExists = $true
    $dialog.CheckPathExists = $true
    $dialog.RestoreDirectory = $true
    $dialog.AutoUpgradeEnabled = $true
    if ($env:MOSS_IMAGE_START_DIR -and [System.IO.Directory]::Exists($env:MOSS_IMAGE_START_DIR)) {
        $dialog.InitialDirectory = $env:MOSS_IMAGE_START_DIR
    }
    $owner.Show()
    $owner.Activate()
    if ($dialog.ShowDialog($owner) -eq [System.Windows.Forms.DialogResult]::OK) {
        [Console]::WriteLine([Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($dialog.FileName)))
    }
} finally {
    $dialog.Dispose()
    $owner.Dispose()
}
"""
    exe = Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32" / "WindowsPowerShell" / "v1.0" / "powershell.exe"
    env = os.environ.copy()
    env["MOSS_IMAGE_START_DIR"] = str(folder.resolve()) if folder and folder.is_dir() else ""
    encoded = base64.b64encode(script.encode("utf-16-le")).decode("ascii")
    try:
        result = subprocess.run([str(exe), "-NoLogo", "-NoProfile", "-STA", "-EncodedCommand", encoded],
                                env=env, capture_output=True, timeout=600, check=False,
                                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    except subprocess.TimeoutExpired:
        raise RuntimeError("画像選択の待機時間を超えました。") from None
    if result.returncode != 0:
        raise RuntimeError("Windowsの画像選択画面を開けませんでした。")
    raw = result.stdout.strip()
    if not raw:
        return None
    try:
        path = Path(base64.b64decode(raw, validate=True).decode("utf-8"))
    except (ValueError, UnicodeError):
        raise RuntimeError("Windowsの画像選択結果を取得できませんでした。") from None
    if not path.is_absolute():
        raise RuntimeError("Windowsの画像選択結果が不正です。")
    return path


def native_idle(raw_state, native=None):
    """WanGP removes in_progress when idle; an absent flag is not an error."""
    native = native or {}
    if native.get("gen_in_progress") is True:
        return False
    if not isinstance(raw_state, dict):
        return None
    gen = raw_state.get("gen")
    if not isinstance(gen, dict):
        get_gen_info = native.get("get_gen_info")
        if callable(get_gen_info):
            try:
                gen = get_gen_info(raw_state)
            except Exception:
                return None
    if not isinstance(gen, dict):
        return None
    if gen.get("in_progress"):
        return False
    queue = gen.get("queue")
    if isinstance(queue, (list, tuple)):
        return not bool(queue)
    # Never assume idle if the native state is genuinely unavailable.
    return None

def find_generator_form():
    """Read the native generator form mapping; never guess field order."""
    frame = inspect.currentframe()
    try:
        while frame:
            loc = frame.f_locals
            if frame.f_code.co_name == "generate_media_tab":
                if loc.get("tab_id") != "generate":
                    return None
                return (list(loc["gen_inputs"]), frame.f_globals)
            # Some plugin managers call post_ui_setup later, after native form creation.
            gen = loc.get("generator_tab_components")
            if isinstance(gen, dict) and "gen_inputs" in gen:
                return (list(gen["gen_inputs"]), frame.f_globals)
            frame = frame.f_back
    finally:
        del frame
    return None


def snapshot_form(names, values, native):
    """Perform the same non-saving settings conversion as WanGP's save_inputs."""
    if len(names) != len(values):
        raise RuntimeError("WanGPのフォーム構成が変わっています。生成は中止しました。")
    raw = dict(zip(names, values))
    state = raw.get("state")
    if not isinstance(state, dict) or state.get("active_form", "add") != "add":
        raise RuntimeError("WanGPの通常の生成画面を開いてください。")
    model_type = native["get_state_model_type"](state)
    model_def = native["get_model_def"](model_type)
    image_mode = raw.get("image_mode")
    if image_mode == 0 and model_def.get("image_outputs", False):
        # Same interpretation as WanGP's own validator; do not override the raw value.
        image_mode = 1
    if image_mode != 1 or model_def.get("mesh_outputs") or model_def.get("audio_only"):
        raise RuntimeError("WanGPで通常の画像生成・参照画像編集モードを選択してください。")
    if raw.get("postprocessing_reference_images"):
        raise RuntimeError("後処理用の参照画像はこの連携では引き継げません。")
    # The conversation supplies the main prompt and media. Do not export browser media.
    raw["prompt"] = ""
    raw.pop("image_mask_guide", None)
    for key in native["ATTACHMENT_KEYS"]:
        raw[key] = None
    prepared = native["prepare_inputs_dict"]("state", raw, model_type=model_type)
    for key in (*native["ATTACHMENT_KEYS"], "image_mask_guide", "lset_name",
                "client_id", "prompt", "state", "plugin_data", "template", "mode"):
        prepared.pop(key, None)
    prepared["model_type"] = model_type
    # Confirm preservation of actual UI fields, not factory values.
    for key in ("resolution", "num_inference_steps", "seed", "activated_loras",
                "loras_multipliers", "negative_prompt"):
        if key not in prepared:
            raise RuntimeError("WanGPの設定項目が不足しています: " + key)
    # No conversion to string: unsupported plugin values must not become bogus settings.
    json.dumps(prepared, allow_nan=False)
    return {"status": "done", "settings": prepared,
            "model_name": native["get_model_name"](model_type), "image_mode": image_mode,
            "captured_at": time.strftime("%Y-%m-%d %H:%M:%S")}



class MossPromptGenerator(WAN2GPPlugin):
    def __init__(self):
        super().__init__()
        self.name = "MOSS-Image CharaStage Studio"
        self.version = "0.9.2"
        self.step_range = (1, 1000)
        self.description = "MOSS prompt builder and WanGP image generation."
        self.session = None
        self.jobs = {}
        self.latest_image_dir = None
        self.last_native_idle = None
        self.captured = None
        self.capture_error = ""
        self.capture_epoch = 0
        self.capture_at = 0.0
        self.capture_session = None
        self.live_sessions = {}
        self._form = None
        self._installed = False
        self._insertion_requested = False
        self.lock = threading.RLock()
        self.image_picker_lock = threading.Lock()
        self.capture_cv = threading.Condition(self.lock)

    def setup_ui(self):
        self.add_tab("moss_prompt_generator", "MOSS-Image CharaStage Studio", self.create_tab)
        self.register_web_app("/moss_prompt_generator", self.create_web_app)
        self.request_component("resolution")
        self.request_component("state")

    def post_ui_setup(self, components):
        if self._form is None:
            self._form = find_generator_form()
        if not self._insertion_requested:
            self._insertion_requested = True
            self.insert_after("resolution", self._capture_control)

    def _capture_control(self):
        """Automatically read the real Gradio form, without changing its values."""
        import gradio as gr
        form = self._form or find_generator_form()
        if self._installed or form is None:
            return gr.HTML(visible=False)
        gen_inputs, native = form
        self._form = form
        try:
            names = list(inspect.signature(native["save_inputs"]).parameters)[1:]
            if len(names) != len(gen_inputs) or names[-2:] != ["state","plugin_data"]:
                raise RuntimeError("未対応のWanGPフォームです。")
            step_component = dict(zip(names, gen_inputs)).get("num_inference_steps")
            low = getattr(step_component, "minimum", None)
            high = getattr(step_component, "maximum", None)
            if isinstance(low, (int, float)) and isinstance(high, (int, float)) and 1 <= low <= high <= 1000:
                self.step_range = (int(low), int(high))
            excluded = {"prompt", "image_mask_guide", *native["ATTACHMENT_KEYS"]}
            selected = [(n,c) for n,c in zip(names,gen_inputs) if n not in excluded]
            live_names = [n for n,c in selected]
            live_inputs = [c for n,c in selected]
        except Exception as exc:
            self.capture_error = str(exc)
            return gr.HTML(visible=False)

        def capture(request: gr.Request, *values):
            # This is a genuine Gradio callback with its request and live state.
            # The FastAPI routes deliberately never invoke the lazy WebUI API.
            session_hash = getattr(request, "session_hash", None)
            try:
                result = snapshot_form(live_names, values, native)
                self.receive_capture(session_hash, result["settings"], idle=native_idle(dict(zip(live_names,values)).get("state"), native))
            except Exception as exc:
                self.receive_capture(session_hash, None, str(exc))

        # No visible button. Gradio owns the original form contents; use its
        # own input mapping rather than the unrelated factory model defaults.
        with gr.Group() as panel:
            timer = gr.Timer(value=2.0, active=True)
        timer.tick(capture, inputs=live_inputs, outputs=[], queue=False,
                   api_name=False, show_progress="hidden")
        self._installed = True
        return panel

    def create_tab(self, api_session):
        import gradio as gr
        self.session = api_session
        gr.HTML('<div class="wangp-addon-web-view"><iframe title="MOSS-Image CharaStage Studio" src="/moss_prompt_generator/?embedded=1" style="width:100%;height:85vh;border:0" allowfullscreen></iframe></div>')

    def receive_capture(self, session_hash, settings, error="", idle=None):
        """Publish settings and consume one request in the original Gradio event."""
        if not session_hash:
            return
        now = time.monotonic()
        with self.capture_cv:
            self.live_sessions = {k: v for k, v in self.live_sessions.items() if now-v < 12}
            self.live_sessions[session_hash] = now
            self.captured = settings
            self.capture_error = error
            self.capture_session = session_hash
            self.capture_at = now
            self.capture_epoch += 1
            self.last_native_idle = idle
            self.capture_cv.notify_all()
            pending = next((r for r in self.jobs.values() if r["state"] == "queued"
                            and r.get("request_session") == session_hash), None)
            if pending is None:
                return
            if now > pending["deadline"]:
                pending.update(state="failed", status="WanGPの生成画面から応答がありません。元のWanGPタブを開いてください。")
                return
            if len(self.live_sessions) > 1:
                pending.update(state="failed",status="WanGPの通常画面が複数開いています。連携元を1つにしてください。")
                return
            if error or settings is None:
                pending.update(state="failed",status=error or "画像生成設定を取得できません。")
                return
            # A pending request is only dispatched on a fresh idle observation.
            if idle is None:
                pending.update(state="failed",status="WanGPの生成状態を取得できません。")
                return
            try:
                active = getattr(self.session, "active_job", None)
                api_busy = active is not None and not active.done
            except Exception:
                api_busy = False # native state is still authoritative
            if not idle or api_busy:
                pending["deadline"] = now + 20
                pending["status"] = "WanGPが待機状態になるのを待っています"
                return
            # Claim before releasing the lock: no duplicate submission on overlapping ticks.
            pending.update(state="running", status="WanGPキューへ送信中")
        try:
            model = self.get_native_model(settings["model_type"])
            prepared, seed = self.prepare_task(pending["body"], copy.deepcopy(settings), model)
            with self.lock:
                pending["seed"] = seed
                if pending["cancel_requested"]:
                    pending.update(state="cancelled", status="中止しました")
                    return
            self.submit_live(pending, prepared)
        except Exception as exc:
            print("[MOSS-Image CharaStage Studio] live Gradio submission failed:", flush=True)
            traceback.print_exc()
            with self.lock:
                pending.update(state="failed", status=f"生成開始失敗: {type(exc).__name__}: {exc}")

    def get_native_model(self, model_type):
        # Metadata is a native, read-only lookup. Calling api_session.get_model_def
        # in an HTTP route tries to resolve Gradio's session outside its event.
        if self._form is None:
            raise ValueError("WanGPの生成フォームを初期化できませんでした。")
        model = self._form[1]["get_model_def"](model_type)
        if not isinstance(model, dict) or not model:
            raise ValueError("保存設定のモデルがWanGPに見つかりません。")
        return model

    def wait_for_capture(self, timeout=5.0):
        """Wait for the next automatic capture if the source browser is live.
        A previously captured snapshot remains the default when the source
        window has been closed. Never invent a factory-settings fallback."""
        if not self._installed:
            return
        with self.capture_cv:
            epoch = self.capture_epoch
            live = self.capture_at == 0 or time.monotonic() - self.capture_at < 6
            if not live and self.captured is not None:
                return
            deadline = time.monotonic() + timeout
            while self.capture_epoch == epoch:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    break
                self.capture_cv.wait(remaining)

    def read_defaults(self):
        if self.session is None:
            raise ValueError("WanGP API セッションが未初期化です。")
        with self.lock:
            settings = copy.deepcopy(self.captured)
        if settings is None:
            if not DEFAULTS.is_file():
                raise ValueError(self.capture_error or "画像生成設定の自動取得待ちです。WanGPの通常の生成画面を一度開いてください。")
            settings = json.loads(DEFAULTS.read_text(encoding="utf-8-sig"))
        if isinstance(settings, list) and len(settings) == 1:
            settings = settings[0]
        if isinstance(settings, dict) and isinstance(settings.get("params"), dict):
            settings = settings["params"]
        if not isinstance(settings, dict) or not isinstance(settings.get("model_type"), str):
            raise ValueError("defaults.json に model_type を含む単一のWanGP設定が必要です。")
        model = self.get_native_model(settings["model_type"])
        if not model:
            raise ValueError("保存設定のモデルがWanGPに見つかりません。")
        outputs = model.get("metadata", {}).get("main_output", [])
        if outputs and "image" not in outputs:
            raise ValueError("画像生成モデルの設定を使用してください。")
        return copy.deepcopy(settings), model

    def model_info(self):
        settings, model = self.read_defaults()
        block = max(1, int(model.get("vae_block_size", 16)))
        return settings, model, block

    def submit_live(self, record, settings):
        from PIL import Image
        plugin = self
        class Callbacks:
            def on_progress(self, update):
                with plugin.lock:
                    record["progress"] = max(0, min(100, float(getattr(update, "progress", 0) or 0)))
                    record["status"] = str(getattr(update, "status", "生成中") or "生成中")
            def on_status(self, status):
                with plugin.lock:
                    record["status"] = str(status)
            def on_preview(self, preview):
                image = getattr(preview, "image", None)
                if image is not None:
                    try:
                        image = image.copy()
                        image.thumbnail((900, 900))
                        buffer = io.BytesIO()
                        image.convert("RGB").save(buffer, format="JPEG", quality=85)
                        with plugin.lock:
                            record["preview"] = buffer.getvalue()
                            record["revision"] += 1
                    except Exception:
                        pass
        # This call MUST run synchronously inside receive_capture's Gradio event.
        # Only result collection, not session resolution, is sent to a worker.
        job = self.session.submit_task(settings, callbacks=Callbacks())
        with self.lock:
            record["handle"] = job
            cancelled = record["cancel_requested"]
        if cancelled:
            job.cancel()
        threading.Thread(target=self.collect_job,args=(record,job),daemon=True).start()

    def collect_job(self, record, job):
        from PIL import Image
        try:
            result = job.result()
            with self.lock:
                if getattr(result, "cancelled", False):
                    record.update(state="cancelled", status="中止しました")
                elif not result.success:
                    record.update(state="failed", status="生成失敗: " + str(result.errors))
                else:
                    paths = [self.resolve_output_file(p) for p in result.generated_files]
                    paths = [p for p in paths if p is not None]
                    image = next((p for p in paths if p.is_file() and p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}), None)
                    if image is None:
                        record.update(state="failed", status="生成結果に画像ファイルがありません")
                    else:
                        record.update(state="completed", status="生成完了", progress=100, path=image)
                        record["revision"] += 1
                        self.latest_image_dir = image.parent
                        # Metadata is the authority when present. Otherwise display the actual
                        # explicit request seed as such, never claim metadata verification.
                        try:
                            with Image.open(image) as im:
                                meta = im.info
                                actual_size = im.size
                                def extract(value):
                                    if isinstance(value, str):
                                        try: value = json.loads(value)
                                        except (ValueError, TypeError): return None
                                    if isinstance(value, dict):
                                        if "seed" in value:
                                            try: return int(value["seed"])
                                            except (ValueError, TypeError): pass
                                        for key in ("settings", "params", "parameters"):
                                            r = extract(value.get(key))
                                            if r is not None: return r
                                    return None
                                n = extract(meta)
                                if n is None:
                                    for value in meta.values():
                                        n = extract(value)
                                        if n is not None: break
                                if n is not None and n >= 0:
                                    record.update(seed=n, seed_verified=True)
                        except Exception:
                            pass
                        if record["body"].get("metadata") is not None:
                            try:
                                if image.suffix.lower() not in IMAGE_SUFFIXES:
                                    raise ValueError("PNG/JPEG形式のみ対応")
                                data = copy.deepcopy(record["body"]["metadata"])
                                data["scene"]["app"]["seed"] = str(record["seed"])
                                data["generation"] = {"seed": record["seed"], "seed_verified": record["seed_verified"], "width": actual_size[0], "height": actual_size[1]}
                                (embed_scene_png if image.suffix.lower()==".png" else embed_scene_jpeg)(image, data)
                            except Exception as exc:
                                record["status"] = "生成完了（シーン埋込失敗：" + str(exc) + "）"

        except Exception as exc:
            with self.lock:
                record.update(state="failed", status=f"{type(exc).__name__}: {exc}")

    def native_root(self):
        native = self._form[1] if self._form else {}
        source = native.get("__file__")
        return Path(source).resolve().parent if source else ROOT.parents[1]

    def output_dirs(self):
        native = self._form[1] if self._form else {}
        config = native.get("server_config")
        if not isinstance(config, dict):
            config = {}
        root = self.native_root()
        disk_config = {}
        try:
            data = json.loads((root / "wgp_config.json").read_text(encoding="utf-8-sig"))
            if isinstance(data, dict): disk_config = data
        except (OSError, ValueError):
            pass
        result = []
        for value in (native.get("image_save_path"), config.get("image_save_path"), disk_config.get("image_save_path"),
                      self.latest_image_dir, native.get("save_path"), config.get("save_path"), disk_config.get("save_path")):
            if not isinstance(value,(str,os.PathLike)) or not str(value).strip(): continue
            p=Path(value).expanduser()
            p=(p if p.is_absolute() else root/p).resolve()
            if p.is_dir() and p not in result: result.append(p)
        return result

    def resolve_output_file(self, value):
        p=Path(value)
        if p.is_absolute():
            return p.resolve() if p.is_file() else None
        for candidate in [self.native_root()/p, Path.cwd()/p, *(d/p.name for d in self.output_dirs())]:
            if candidate.is_file(): return candidate.resolve()
        return None

    def output_folder(self):
        # Both UI actions use the same verified directory.
        if self.latest_image_dir is not None and self.latest_image_dir.is_dir():
            return self.latest_image_dir
        dirs=self.output_dirs()
        return dirs[0] if dirs else None

    @staticmethod
    def generation_params092(settings, model):
        """Report only model-specific native values; never guess field identifiers."""
        out = {}
        for name, native in (("cfg", "guidance_scale"), ("shift", "flow_shift")):
            value = settings.get(native)
            if type(value) in (int, float):
                out[name] = value
        choices = model.get("sample_solvers", [])
        if isinstance(choices, dict):
            choices = list(choices)
        if isinstance(choices, (list, tuple)):
            out["samplers"] = [str(x[1] if isinstance(x, (list, tuple)) and len(x)==2 else x)
                               for x in choices if isinstance(x, str) or
                               isinstance(x, (list, tuple)) and len(x)==2]
        if isinstance(settings.get("sample_solver"), str):
            out["sampler"] = settings["sample_solver"]
        if isinstance(settings.get("activated_loras"), list) and isinstance(settings.get("loras_multipliers"), str):
            names = [x for x in settings["activated_loras"] if isinstance(x,str)]
            weights = settings["loras_multipliers"].split()
            out["loraNames"] = names
            rows = []
            for i, name in enumerate(names):
                try:
                    strength = float(weights[i]) if i < len(weights) else 1.0
                    if not -10 <= strength <= 10:
                        strength = 1.0
                except (ValueError, OverflowError):
                    strength = 1.0
                rows.append({"name":name,"strength":strength})
            out["loras"] = rows
        return out

    def apply_overrides092(self, body, settings, model):
        overrides = body.get("overrides092", {})
        if not isinstance(overrides, dict) or set(overrides) - {"cfg","shift","sampler","loras"}:
            raise ValueError("生成パラメータの指定が不正です。")
        if not overrides:
            return
        if body.get("override_model092") != settings.get("model_type"):
            raise ValueError("WanGPのモデルが変更されました。設定を確認して再生成してください。")
        available = self.generation_params092(settings, model)
        for name, native in (("cfg","guidance_scale"),("shift","flow_shift")):
            if name in overrides:
                value = overrides[name]
                if name not in available or type(value) not in (int,float) or not 0 <= value <= 100:
                    raise ValueError(name+" の指定が不正です。")
                settings[native] = value
        if "sampler" in overrides:
            value = overrides["sampler"]
            if not isinstance(value,str) or value not in available.get("samplers",[]) or "sample_solver" not in settings:
                raise ValueError("モデルで使用できないSolverです。")
            settings["sample_solver"] = value
        if "loras" in overrides:
            rows=overrides["loras"]
            if "loras" not in available or not isinstance(rows,list) or len(rows)>30:
                raise ValueError("LoRA指定が不正です。")
            names=[]; weights=[]
            for row in rows:
                if not isinstance(row,dict):
                    raise ValueError("LoRA指定が不正です。")
                name,weight=row.get("name"),row.get("strength")
                if not isinstance(name,str) or len(name)>500 or not name or name in names or type(weight) not in (int,float) or not -10<=weight<=10:
                    raise ValueError("LoRA名または強度が不正です。")
                if name not in available.get("loraNames",[]) and (Path(name).name!=name or "/" in name or "\\" in name or ":" in name or Path(name).suffix.lower() not in {".safetensors",".pt",".ckpt",".bin"}):
                    raise ValueError("LoRAファイル名が不正です。")
                names.append(name);weights.append(str(weight))
            settings["activated_loras"]=names
            settings["loras_multipliers"]=" ".join(weights)

    def prepare_task(self, body, settings, model):
        block = max(1, int(model.get("vae_block_size",16)))
        prompt = body["prompt"]
        fmt = body["format"]
        w, h = body["width"], body["height"]
        seed = body["seed"]
        if not isinstance(prompt, str) or not prompt.strip() or len(prompt)>200000:
            raise ValueError("プロンプトが空、または長すぎます。")
        if fmt not in {"moss","bbox","sd"}:
            raise ValueError("出力形式が不明です。")
        if type(w) is not int or type(h) is not int or min(w,h)<block or max(w,h)>8192 or w*h>5000000 or w%block or h%block:
            raise ValueError("解像度がモデルの制約外です。")
        try:
            from shared.resolutions import validate_resolution
        except ImportError:
            validate_resolution=None
        if validate_resolution is not None:
            validate_resolution(model, f"{w}x{h}")
        if type(seed) is not int or not -1<=seed<=2147483647:
            raise ValueError("Seed値が範囲外です。")
        steps = body.get("steps")
        if steps is not None:
            if type(steps) is not int or not self.step_range[0] <= steps <= self.step_range[1]:
                raise ValueError("Step数が範囲外です。")
            settings["num_inference_steps"] = steps
        self.apply_overrides092(body, settings, model)
        if fmt=="bbox":
            layout=json.loads(prompt)
            if layout.get("bbox_coord_space")!="abs_centralized" or layout.get("bbox_format")!="yxyx":
                raise ValueError("Bounding Boxes形式が不正です。")
            # Already structured; do not send it through automatic prompt enhancement.
            settings["prompt_enhancer"] = ""
        if seed == -1:
            seed = secrets.randbelow(2147483648)
        if "negative_prompt" in body:
            negative = body["negative_prompt"]
            if not isinstance(negative, str) or len(negative) > 200000:
                raise ValueError("ネガティブプロンプトが不正です。")
            settings["negative_prompt"] = negative
        settings.update(prompt=prompt, resolution=f"{w}x{h}", seed=seed)
        for key in ("batch_size", "repeat_generation"):
            if key in settings:
                settings[key] = 1
        return settings, seed

    def create_web_app(self):
        from fastapi import FastAPI, HTTPException, Request
        from fastapi.responses import FileResponse, Response
        app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
        def guard(request):
            if request.headers.get("x-moss-generator") != "1":
                raise HTTPException(403, "Invalid request")
            origin = request.headers.get("origin")
            if origin and origin.split("://", 1)[-1] != request.headers.get("host"):
                raise HTTPException(403, "Cross-origin request refused")
        def lookup(id):
            record = self.jobs.get(id)
            if record is None:
                raise HTTPException(404, "Job not found")
            return record
        @app.get("/")
        def index():
            return FileResponse(ROOT / "MOSS-Image-CharaStage-Studio.html", headers={"Cache-Control":"no-store"})
        @app.get("/api/additional")
        def additional():
            files, errors = [], []
            folder = ROOT / "additional"
            if not folder.is_dir():
                return {"files": files, "errors": errors}
            total = 0
            try:
                for path in sorted(folder.glob("*"), key=lambda p: p.name.casefold()):
                    if path.suffix.lower() not in {".csv", ".json"} or not path.is_file() or path.is_symlink():
                        continue
                    try:
                        size = path.stat().st_size
                        if size > 5 * 1024 * 1024 or total + size > 25 * 1024 * 1024:
                            raise ValueError("追加ファイルのサイズ上限を超えました")
                        raw = path.read_bytes()
                        total += len(raw)
                        if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
                            text = raw.decode("utf-16")
                        else:
                            try:
                                text = raw.decode("utf-8-sig")
                            except UnicodeDecodeError:
                                text = raw.decode("cp932")
                        files.append({"name": path.name, "text": text})
                    except (OSError, UnicodeError, ValueError) as exc:
                        errors.append(f"{path.name}: {exc}")
            except OSError as exc:
                errors.append(str(exc))
            return {"files": files, "errors": errors}
        @app.get("/api/info")
        def info():
            # Connection only reflects the availability of the WanGP API.
            # A settings error is a separate state and must not disable Generate.
            connected = self.session is not None
            if not connected:
                return {"ready":False, "settings_ready":False, "message":"WanGP APIの初期化待ちです。"}
            try:
                settings, model, block = self.model_info()
                data={"steps": settings.get("num_inference_steps"), "steps_min": self.step_range[0], "steps_max":self.step_range[1], "ready": True, "settings_ready":True, "model": settings["model_type"], "block": block, "max_width":model.get("max_width"), "max_height":model.get("max_height")}
                data["params092"] = self.generation_params092(settings, model)
                try:
                    from shared.resolutions import all_global_resolution_choices, categorize_resolution, align_resolution_choices
                    presets={}
                    for label,value in align_resolution_choices(all_global_resolution_choices(),block):
                        cat=categorize_resolution(value)
                        if cat=="2048sq": cat="4.2 MP"
                        match=re.search(r"\(([^)]+)\)",label)
                        ratio=match.group(1) if match else ""
                        if ratio:
                            presets.setdefault(cat,[]).append([value,ratio])
                    data["presets"]=presets
                except (ImportError,AttributeError,ValueError):
                    pass
                return data
            except Exception as exc:
                return {"ready": True, "settings_ready":False, "message": str(exc)}
        @app.post("/api/prepare")
        def prepare(request: Request, body: dict):
            guard(request)
            self.wait_for_capture()
            data = info()
            if not data.get("settings_ready"):
                raise HTTPException(400, data.get("message","画像生成設定の取得待ちです。"))
            return data

        @app.post("/api/generate")
        def generate(request: Request, body: dict):
            guard(request)
            try:
                settings, model, _ = self.model_info()
                # Early validation, without resolving Gradio session; revalidate at dispatch.
                _, seed = self.prepare_task(body, copy.deepcopy(settings), model)
                body = dict(body, seed=seed)
                meta = body.get("metadata")
                if meta is not None and (not isinstance(meta, dict) or meta.get("format") != "moss-scene-metadata" or meta.get("version") != 1 or meta.get("source") != "wangp_output" or not isinstance(meta.get("scene"), dict) or not isinstance(meta["scene"].get("app"), dict) or len(json.dumps(meta, ensure_ascii=False).encode("utf-8")) > 8*1024*1024):
                    raise ValueError("シーンメタデータの形式またはサイズが不正です。")
            except Exception as exc:
                raise HTTPException(400, str(exc))
            with self.lock:
                now = time.monotonic()
                self.live_sessions = {k:v for k,v in self.live_sessions.items() if now-v<12}
                if len(self.live_sessions) != 1 or self.capture_session not in self.live_sessions:
                    raise HTTPException(409,"連携元のWanGP画面を1つ開いたままにしてください。")
                for r in self.jobs.values():
                    if r["state"] == "queued" and now > r["deadline"]:
                        r.update(state="failed",status="WanGPの応答待ちがタイムアウトしました。")
                if any(r["state"] in {"queued","running"} for r in self.jobs.values()):
                    raise HTTPException(409, "連携生成が実行中です。")
                while len(self.jobs)>=8:
                    self.jobs.pop(next(iter(self.jobs)))
                id=uuid4().hex
                record=dict(state="queued",status="WanGPの応答待ち",progress=0,seed=seed,seed_verified=False,
                            preview=None,path=None,revision=0,handle=None,cancel_requested=False,
                            body=body, request_session=self.capture_session, deadline=now+20)
                self.jobs[id]=record
            return {"id":id}
        @app.post("/api/open-folder")
        def open_folder(request: Request, body: dict):
            guard(request)
            folder = self.output_folder()
            if folder is None or not folder.is_dir():
                raise HTTPException(409, "先に1枚生成してください。")
            try:
                if os.name == "nt":
                    import subprocess
                    subprocess.Popen(["explorer.exe", str(folder.resolve())])
                else:
                    import subprocess
                    subprocess.Popen(["xdg-open", str(folder)])
            except OSError as exc:
                raise HTTPException(500, str(exc))
            return {"ok": True, "folder":str(folder)}
        @app.post("/api/pick-output-image")
        def pick_output_image(request: Request, body: dict):
            guard(request)
            # A host desktop dialog is intentionally unavailable to LAN clients.
            if os.name != "nt" or request.url.hostname not in {"localhost", "127.0.0.1", "::1"} or not request.client or request.client.host not in {"127.0.0.1", "::1", "::ffff:127.0.0.1"}:
                raise HTTPException(501, "この接続ではWindowsのファイル選択を利用できません。")
            if not self.image_picker_lock.acquire(blocking=False):
                raise HTTPException(409, "画像選択画面はすでに開いています。")
            try:
                p = pick_windows_image(self.output_folder())
                if p is None:
                    return Response(status_code=204)
                if p.suffix.lower() not in IMAGE_SUFFIXES or not p.is_file():
                    raise HTTPException(400, "PNGまたはJPEGの画像を選択してください。")
                if p.stat().st_size > 100*1024*1024:
                    raise HTTPException(400, "画像が大きすぎます。")
                return FileResponse(p, headers={"Cache-Control":"no-store"})
            except (OSError, RuntimeError, ValueError) as exc:
                raise HTTPException(500, str(exc))
            finally:
                self.image_picker_lock.release()
        @app.get("/api/jobs/{id}")
        def status(id: str):
            with self.lock:
                r=lookup(id)
                if r["state"] == "queued" and time.monotonic() > r["deadline"]:
                    r.update(state="failed",status="WanGPの生成画面から応答がありません。元のWanGPタブを開いてください。")
                return {**{k:r[k] for k in ("state","status","progress","seed","seed_verified","revision")},
                        "image":r["path"] is not None or r["preview"] is not None}
        @app.get("/api/jobs/{id}/image")
        def image(id: str):
            with self.lock:
                r=lookup(id)
                if r["path"]:
                    return FileResponse(r["path"],headers={"Cache-Control":"no-store"})
                if r["preview"]:
                    return Response(r["preview"],media_type="image/jpeg",headers={"Cache-Control":"no-store"})
            raise HTTPException(404,"No preview")
        @app.post("/api/jobs/{id}/cancel")
        def cancel(id: str, request: Request):
            guard(request)
            with self.lock:
                r=lookup(id)
                r["cancel_requested"]=True
                if r["state"] == "queued":
                    r.update(state="cancelled",status="中止しました")
                job=r["handle"]
            if job is not None and not job.done:
                job.cancel()
            return {"ok":True}
        return app
