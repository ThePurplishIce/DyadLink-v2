"""Multimodal observation custom component (Streamlit components v2).

The browser-side modules live in ``components/vision/`` and are registered
once here as a trusted bidi component:

* ``avatar.js`` — 3D companion ("小伴"): a VRM character rendered with
  three.js / three-vrm from the app's local ``static/`` folder, shown as the
  remote participant of the video call.
* ``main.js`` — call session: camera + microphone are captured on-device
  with MediaPipe Face Landmarker and only aggregate numeric features are
  returned — no video or raw audio leaves the browser.

The frame is laid out like a video-call app: the avatar fills the stage,
the user's self-view floats in a corner (click to swap), and a round control
bar offers mute, camera, speaker and hang-up.
"""

from __future__ import annotations

from pathlib import Path

import streamlit as st
from streamlit.components.v2 import component as _v2_component

_JS_DIR = Path(__file__).resolve().parents[1] / "components" / "vision"

_ICON_MIC = (
    '<svg class="ic-on" viewBox="0 0 24 24"><path d="M12 14c1.66 0 3-1.34 3-3V5c0-1.66-1.34-3-3-3S9 3.34 9 5v6c0 1.66 1.34 3 3 3zm5.3-3c0 3-2.54 5.1-5.3 5.1S6.7 14 6.7 11H5c0 3.41 2.72 6.23 6 6.72V21h2v-3.28c3.28-.48 6-3.3 6-6.72h-1.7z"/></svg>'
    '<svg class="ic-off" viewBox="0 0 24 24"><path d="M19 11h-1.7c0 .74-.16 1.43-.43 2.05l1.23 1.23c.56-.98.9-2.09.9-3.28zm-4.02.17c0-.06.02-.11.02-.17V5c0-1.66-1.34-3-3-3S9 3.34 9 5v.18l5.98 5.99zM4.27 3L3 4.27l6.01 6.01V11c0 1.66 1.33 3 2.99 3 .22 0 .44-.03.65-.08l1.66 1.66c-.71.33-1.5.52-2.31.52-2.76 0-5.3-2.1-5.3-5.1H5c0 3.41 2.72 6.23 6 6.72V21h2v-3.28c.91-.13 1.77-.45 2.54-.9L19.73 21 21 19.73 4.27 3z"/></svg>'
)
_ICON_CAM = (
    '<svg class="ic-on" viewBox="0 0 24 24"><path d="M17 10.5V7c0-.55-.45-1-1-1H4c-.55 0-1 .45-1 1v10c0 .55.45 1 1 1h12c.55 0 1-.45 1-1v-3.5l4 4v-11l-4 4z"/></svg>'
    '<svg class="ic-off" viewBox="0 0 24 24"><path d="M21 6.5l-4 4V7c0-.55-.45-1-1-1H9.82L21 17.18V6.5zM3.27 2L2 3.27 4.73 6H4c-.55 0-1 .45-1 1v10c0 .55.45 1 1 1h12c.21 0 .39-.08.54-.18L19.73 21 21 19.73 3.27 2z"/></svg>'
)
_ICON_SPK = (
    '<svg class="ic-on" viewBox="0 0 24 24"><path d="M3 9v6h4l5 5V4L7 9H3zm13.5 3c0-1.77-1.02-3.29-2.5-4.03v8.05c1.48-.73 2.5-2.25 2.5-4.02zM14 3.23v2.06c2.89.86 5 3.54 5 6.71s-2.11 5.85-5 6.71v2.06c4.01-.91 7-4.49 7-8.77s-2.99-7.86-7-8.77z"/></svg>'
    '<svg class="ic-off" viewBox="0 0 24 24"><path d="M16.5 12c0-1.77-1.02-3.29-2.5-4.03v2.21l2.45 2.45c.03-.2.05-.41.05-.63zm2.5 0c0 .94-.2 1.82-.54 2.64l1.51 1.51C20.63 14.91 21 13.5 21 12c0-4.28-2.99-7.86-7-8.77v2.06c2.89.86 5 3.54 5 6.71zM4.27 3L3 4.27 7.73 9H3v6h4l5 5v-6.73l4.25 4.25c-.67.52-1.42.93-2.25 1.18v2.06c1.38-.31 2.63-.95 3.69-1.81L19.73 21 21 19.73l-9-9L4.27 3zM12 4L9.91 6.09 12 8.18V4z"/></svg>'
)
_ICON_CALL = (
    '<svg viewBox="0 0 24 24"><path d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/></svg>'
)
_ICON_HANGUP = (
    '<svg viewBox="0 0 24 24"><path d="M12 9c-1.6 0-3.15.25-4.6.72v3.1c0 .39-.23.74-.56.9-.98.49-1.87 1.12-2.66 1.85-.18.18-.43.28-.7.28-.28 0-.53-.11-.71-.29L.29 13.08c-.18-.17-.29-.42-.29-.7 0-.28.11-.53.29-.71C3.34 8.78 7.46 7 12 7s8.66 1.78 11.71 4.67c.18.18.29.43.29.71 0 .28-.11.53-.29.71l-2.48 2.48c-.18.18-.43.29-.71.29-.27 0-.52-.11-.7-.28-.79-.73-1.68-1.36-2.66-1.85-.33-.16-.56-.51-.56-.9v-3.1C15.15 9.25 13.6 9 12 9z"/></svg>'
)

_VISION_CSS = """
.dlv { font-family: inherit; }
.dlv svg { width: 1.5rem; height: 1.5rem; fill: currentColor; display: block; }

/* ---- call stage: 3D avatar fills the frame, self-view floats on top ---- */
.dlv-stage {
  position: relative;
  width: 100%;
  max-width: 760px;
  aspect-ratio: 16 / 10;
  margin: 0 auto;
  border-radius: 1.1rem;
  overflow: hidden;
  background: #0f2233;
  box-shadow: 0 10px 30px rgba(10, 30, 45, 0.28);
  user-select: none;
}
@media (max-width: 560px) { .dlv-stage { aspect-ratio: 3 / 4; } }
.dlv-tile { position: absolute; overflow: hidden; transition: all 0.28s ease; }
.dlv-tile.main { inset: 0; z-index: 1; border-radius: 0; }
.dlv-tile.small {
  z-index: 3;
  top: 3.6rem;
  right: 0.8rem;
  width: 26%;
  max-width: 11rem;
  aspect-ratio: 4 / 3;
  border-radius: 0.8rem;
  border: 2px solid rgba(255, 255, 255, 0.85);
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.4);
  cursor: pointer;
}
.dlv-avatar-tile {
  background:
    radial-gradient(ellipse at 28% 18%, rgba(70, 150, 165, 0.65) 0, transparent 55%),
    radial-gradient(ellipse at 85% 85%, rgba(40, 90, 140, 0.6) 0, transparent 60%),
    linear-gradient(160deg, #1b4560, #0f2233);
}
.dlv-avatar { position: absolute; inset: 0; }
.dlv-avatar-canvas { width: 100%; height: 100%; display: block; }
.dlv-avatar-fallback {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
}
.dlv-avatar-fallback[hidden] { display: none; }
.dlv-avatar-fallback span {
  width: 36%;
  aspect-ratio: 1;
  max-width: 11rem;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #168a78, #35c4ac);
  color: #fff;
  font-size: 3.4rem;
  font-weight: 800;
  box-shadow: 0 0 0 0 rgba(53, 196, 172, 0.5);
}
.dlv.speaking .dlv-avatar-fallback span { animation: dlv-pulse 1.1s infinite; }
@keyframes dlv-pulse {
  0% { box-shadow: 0 0 0 0 rgba(53, 196, 172, 0.55); }
  100% { box-shadow: 0 0 0 1.6rem rgba(53, 196, 172, 0); }
}
.dlv-video {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transform: scaleX(-1);
  display: block;
  background: #0b1a27;
}
.dlv-cam-off {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #14293a;
  color: #8fa6b6;
}
.dlv-cam-off[hidden] { display: none; }
.dlv-cam-off svg { width: 2rem; height: 2rem; }
.dlv-cam-off .ic-on { display: none; }
.dlv-cam-off .ic-off { display: block; }
.dlv-wave {
  position: absolute;
  left: 0; right: 0; bottom: 0;
  width: 100%;
  height: 1.5rem;
  background: linear-gradient(180deg, transparent, rgba(8, 24, 36, 0.7));
}
.dlv-mutebadge {
  position: absolute;
  left: 0.35rem;
  top: 0.35rem;
  width: 1.5rem;
  height: 1.5rem;
  border-radius: 50%;
  background: #e5484d;
  color: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
}
.dlv-mutebadge[hidden] { display: none; }
.dlv-mutebadge svg { width: 1rem; height: 1rem; }
.dlv-mutebadge .ic-on { display: none; }
.dlv-mutebadge .ic-off { display: block; }

/* ---- top bar ---- */
.dlv-topbar {
  position: absolute;
  z-index: 4;
  left: 0; right: 0; top: 0;
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  padding: 0.8rem 1rem 1.6rem;
  background: linear-gradient(180deg, rgba(8, 22, 34, 0.7), transparent);
  color: #fff;
  pointer-events: none;
}
.dlv-peer-name { display: block; font-size: 1.15rem; font-weight: 800; letter-spacing: 0.02em; }
.dlv-statusrow { display: flex; align-items: center; gap: 0.45rem; margin-top: 0.15rem; }
.dlv-face {
  width: 0.6rem;
  height: 0.6rem;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.4);
  flex: none;
  transition: background 0.2s, box-shadow 0.2s;
}
.dlv-face.on { background: #35c4ac; box-shadow: 0 0 8px rgba(53, 196, 172, 0.9); }
.dlv-status { font-size: 0.88rem; font-weight: 600; opacity: 0.92; min-height: 1.2em; }
.dlv-timer {
  font-variant-numeric: tabular-nums;
  font-size: 1rem;
  font-weight: 700;
  padding: 0.2rem 0.7rem;
  border-radius: 999px;
  background: rgba(8, 22, 34, 0.55);
  border: 1px solid rgba(255, 255, 255, 0.18);
}
.dlv-timer[hidden] { display: none; }

/* ---- subtitles ---- */
.dlv-caption {
  position: absolute;
  z-index: 4;
  left: 50%;
  bottom: 6.6rem;
  transform: translateX(-50%);
  width: min(88%, 34rem);
  padding: 0.5rem 0.9rem;
  border-radius: 0.8rem;
  background: rgba(8, 22, 34, 0.68);
  color: #fff;
  text-align: center;
  font-size: 1.02rem;
  font-weight: 650;
  line-height: 1.45;
  backdrop-filter: blur(4px);
}
.dlv-caption:empty { display: none; }

/* ---- control bar ---- */
.dlv-controlbar {
  position: absolute;
  z-index: 5;
  left: 50%;
  bottom: 0.9rem;
  transform: translateX(-50%);
  display: flex;
  align-items: flex-start;
  gap: 1rem;
  padding: 0.65rem 1.2rem 0.5rem;
  border-radius: 1.6rem;
  background: rgba(8, 22, 34, 0.62);
  border: 1px solid rgba(255, 255, 255, 0.14);
  backdrop-filter: blur(8px);
}
.dlv-ctl[hidden], .dlv-tile[hidden] { display: none; }
.dlv-ctl { display: flex; flex-direction: column; align-items: center; gap: 0.25rem; width: 4.2rem; }
.dlv-ctl-lbl {
  color: #e6f0f5;
  font-size: 0.74rem;
  font-weight: 700;
  text-align: center;
  line-height: 1.15;
  min-height: 1.7em;
}
.dlv-round {
  position: relative;
  width: 3.2rem;
  height: 3.2rem;
  border: none;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(255, 255, 255, 0.16);
  color: #fff;
  cursor: pointer;
  padding: 0;
  transition: transform 0.12s, background 0.15s, box-shadow 0.15s;
}
.dlv-mic { box-shadow: 0 0 0 calc(var(--lvl, 0) * 0.45rem) rgba(53, 196, 172, 0.45); }
.dlv-round:hover:not(:disabled) { background: rgba(255, 255, 255, 0.28); transform: scale(1.06); }
.dlv-round:active:not(:disabled) { transform: scale(0.94); }
.dlv-round:disabled { opacity: 0.4; cursor: default; }
.dlv-round .ic-off { display: none; }
.dlv-round.off { background: #fff; color: #18344a; }
.dlv-round.off .ic-on { display: none; }
.dlv-round.off .ic-off { display: block; }
.dlv-start, .dlv-stop { width: 3.7rem; height: 3.7rem; box-shadow: none; }
.dlv-start { background: #1fb86a; }
.dlv-start:hover:not(:disabled) { background: #26cf78; }
.dlv-stop { background: #e5484d; }
.dlv-stop:hover:not(:disabled) { background: #f05a5f; }
.dlv-start[hidden], .dlv-stop[hidden] { display: none; }
.dlv-round:focus-visible { outline: 3px solid #35c4ac; outline-offset: 2px; }

/* ---- observe-mode progress (unused in calls) ---- */
.dlv-progress {
  position: absolute;
  z-index: 4;
  left: 0; right: 0; bottom: 0;
  height: 0.3rem;
  background: rgba(255, 255, 255, 0.2);
}
.dlv-progress-fill { height: 100%; width: 0%; background: #35c4ac; transition: width 0.2s linear; }
.dlv.call .dlv-progress { display: none; }
.dlv.voice .dlv-face { display: none; }

/* ---- call-ended overlay ---- */
.dlv-done {
  position: absolute;
  z-index: 6;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 1rem 1.2rem 7rem;
  text-align: center;
  color: #fff;
  font-size: 1.15rem;
  font-weight: 700;
  line-height: 1.5;
  background: rgba(8, 22, 34, 0.55);
  backdrop-filter: blur(3px);
  pointer-events: none;
}
.dlv-done[hidden] { display: none; }

/* ---- below the stage ---- */
.dlv-aux {
  display: flex;
  align-items: center;
  justify-content: center;
  flex-wrap: wrap;
  gap: 0.6rem;
  margin-top: 0.5rem;
}
.dlv-duration {
  font-size: 1rem;
  font-weight: 600;
  padding: 0.4rem 0.6rem;
  border: 1px solid #c7d6e0;
  border-radius: 0.7rem;
  background: #fff;
  color: #18344a;
}
.dlv-duration[hidden] { display: none; }
.dlv-note { text-align: center; color: #526d80; font-size: 0.9rem; }
.dlv-unmute {
  padding: 0.35rem 1rem;
  border: 1px solid #c7d6e0;
  border-radius: 999px;
  background: #fff;
  color: #244b69;
  font-size: 0.85rem;
  font-weight: 700;
  cursor: pointer;
}
.dlv-unmute[hidden] { display: none; }
.dlv-error {
  margin-top: 0.6rem;
  padding: 0.7rem 0.9rem;
  border: 1px solid #f0c4c4;
  border-left: 5px solid #b03030;
  border-radius: 0.8rem;
  background: #fdecec;
  color: #6d1f1f;
  font-size: 0.95rem;
  font-weight: 600;
}
.dlv-error[hidden] { display: none; }
@media (prefers-reduced-motion: reduce) {
  .dlv-tile, .dlv-round { transition: none; }
  .dlv.speaking .dlv-avatar-fallback span { animation: none; }
}
"""

_VISION_HTML = f"""
<div class="dlv">
  <div class="dlv-stage">
    <div class="dlv-tile dlv-avatar-tile main">
      <div class="dlv-avatar"></div>
      <div class="dlv-avatar-fallback" hidden><span>伴</span></div>
    </div>
    <div class="dlv-tile dlv-self-tile small" role="button" tabindex="0">
      <video class="dlv-video" autoplay muted playsinline></video>
      <div class="dlv-cam-off" hidden>{_ICON_CAM}</div>
      <canvas class="dlv-wave"></canvas>
      <span class="dlv-mutebadge" hidden>{_ICON_MIC}</span>
    </div>
    <div class="dlv-topbar">
      <div class="dlv-peer">
        <span class="dlv-peer-name"></span>
        <span class="dlv-statusrow">
          <span class="dlv-face"></span>
          <span class="dlv-status"></span>
        </span>
      </div>
      <div class="dlv-timer" hidden>00:00</div>
    </div>
    <div class="dlv-caption"></div>
    <div class="dlv-controlbar">
      <div class="dlv-ctl">
        <button type="button" class="dlv-round dlv-mic" disabled>{_ICON_MIC}</button>
        <span class="dlv-ctl-lbl dlv-mic-lbl"></span>
      </div>
      <div class="dlv-ctl">
        <button type="button" class="dlv-round dlv-cam" disabled>{_ICON_CAM}</button>
        <span class="dlv-ctl-lbl dlv-cam-lbl"></span>
      </div>
      <div class="dlv-ctl">
        <button type="button" class="dlv-round dlv-spk" disabled>{_ICON_SPK}</button>
        <span class="dlv-ctl-lbl dlv-spk-lbl"></span>
      </div>
      <div class="dlv-ctl">
        <button type="button" class="dlv-round dlv-start">{_ICON_CALL}</button>
        <button type="button" class="dlv-round dlv-stop" hidden>{_ICON_HANGUP}</button>
        <span class="dlv-ctl-lbl dlv-end-lbl"></span>
      </div>
    </div>
    <div class="dlv-progress"><div class="dlv-progress-fill"></div></div>
    <div class="dlv-done" hidden></div>
  </div>
  <div class="dlv-aux">
    <select class="dlv-duration" aria-label="duration">
      <option value="15">15 s</option>
      <option value="30" selected>30 s</option>
      <option value="60">60 s</option>
    </select>
    <span class="dlv-note"></span>
    <button type="button" class="dlv-unmute" hidden></button>
  </div>
  <div class="dlv-error" hidden></div>
</div>
"""


def _component_strings() -> dict[str, str]:
    from modules.i18n import tr

    return {
        "start": tr("mm_start"),
        "stop": tr("mm_stop"),
        "loading_model": tr("mm_loading_model"),
        "requesting_media": tr("mm_requesting_media"),
        "requesting_media_voice": tr("mm_requesting_media_voice"),
        "privacy_note": tr("mm_privacy_note"),
        "done_hint": tr("mm_done_hint"),
        "capturing": tr("mm_capturing"),
        "idle_hint": tr("mm_idle_hint"),
        "enable_sound": tr("mm_enable_sound"),
        "error_insecure": tr("mm_error_insecure"),
        "error_permission": tr("mm_error_permission"),
        "error_no_device": tr("mm_error_no_device"),
        "error_generic": tr("mm_error_generic"),
        "call_start": tr("call_start"),
        "call_end": tr("call_end"),
        "call_listening": tr("call_listening"),
        "call_waiting": tr("call_waiting"),
        "call_speaking": tr("call_speaking"),
        "call_error": tr("call_error"),
        "call_peer_name": tr("call_peer_name"),
        "call_connecting": tr("call_connecting"),
        "call_hangup": tr("call_hangup"),
        "call_mic_on": tr("call_mic_on"),
        "call_mic_off": tr("call_mic_off"),
        "call_cam_on": tr("call_cam_on"),
        "call_cam_off": tr("call_cam_off"),
        "call_spk_on": tr("call_spk_on"),
        "call_spk_off": tr("call_spk_off"),
        "call_ended": tr("call_ended"),
        "call_swap": tr("call_swap"),
    }


def _avatar_base() -> str:
    """App-relative path of the ``static/`` folder (avatar model + bundle).

    Deliberately *relative* — the component resolves it against its own
    document URL, which keeps it correct at the local root (``/``), under a
    self-hosted ``baseUrlPath`` and under Streamlit Community Cloud's
    ``/~/+/`` mount prefix. A root-absolute ``/app/static`` path bypasses the
    mount prefix on Community Cloud and hits an auth redirect there.
    """
    return "app/static"


def mount_vision_observer(
    *,
    autostart: bool = False,
    key: str = "dyadlink_vision_observer",
    mode: str = "observe",
    call_reply: dict | None = None,
    video: bool = True,
):
    """Mount the observation component and return its ``ComponentResult``.

    ``autostart=True`` begins camera+mic capture as soon as the component
    mounts (used by the chat-page camera dialog). ``mode="call"`` enables
    the conversational loop: finished utterances are emitted as
    ``utterance`` state and replies arrive through ``data.call_reply``.
    ``on_result_change``/``on_utterance_change`` keep both attributes
    present on the result. ``video=False`` makes a voice-only call: no camera
    or face model, the avatar is the only picture.
    """
    return vision_observer(
        key=key,
        data={
            "strings": _component_strings(),
            "modelUrl": "",
            "autostart": autostart,
            "mode": mode,
            "call_reply": call_reply,
            "avatarBase": _avatar_base(),
            "video": video,
        },
        width="stretch",
        height="content",
        on_result_change=lambda: None,
        on_utterance_change=lambda: None,
    )


def _load_js() -> str:
    # avatar.js declares plain functions and is prepended to the component
    # module so main.js can use createAvatar()/loadThree().
    return "\n".join(
        (_JS_DIR / name).read_text(encoding="utf-8")
        for name in ("avatar.js", "main.js")
    )


vision_observer = _v2_component(
    name="dyadlink_vision_observer",
    html=_VISION_HTML,
    css=_VISION_CSS,
    js=_load_js(),
    isolate_styles=True,
)
