# DyadLink 伴知 — Hackbridge × neXus AI Hackathon 2027 Submission

![DyadLink cover](static/welcome.jpg)

> **An AI companion who keeps lonely elders company — and, with their informed
> consent, turns everyday conversation into structured observation notes that
> families and clinicians can actually use.**

**Live demo: [dyadlink.streamlit.app](https://dyadlink.streamlit.app)** ·
Repo: this repository · Track: Voice & Multimodal (provisional)

---

## For judges: the 3-minute path

The initial round is a 5-minute pitch — here is the 3-minute hands-on version:

1. Open **[dyadlink.streamlit.app](https://dyadlink.streamlit.app)** — read the
   plain-language consent screen (this screen *is* the product philosophy).
2. On the home page, tap **📷 视频通话 (video call)**. A 3D companion, 小伴,
   picks up, greets you first, lip-syncs her spoken replies, and can be
   interrupted mid-sentence — the interface deliberately mirrors a phone call,
   not a chatbot.
3. Hang up, then open the **知情者观察 (informant observation) drawer** on the
   right edge: ECog-domain observations, speech-signal trends vs the user's
   *own* baseline, and a plain-language informant report.

Everything you see is a real cloud deployment, not a recording. 66 automated
tests guard the safety-critical paths.

---

## Why this project exists: a published research finding

This is not a hackathon-weekend idea in search of a problem. It is the
engineering answer to a peer-reviewable finding by our team:

- Working with **ADNI** — the largest public Alzheimer's cohort — we modelled
  cognitive-decline prediction and found something counter-intuitive: **the
  mere availability of an informant** (someone who can answer "how is she
  lately?") improved model discrimination **about twice as much as the
  informant's actual ECog questionnaire scores** (C-index **+0.052 vs +0.026**).
- And **roughly 1 in 4 participants had no informant at all**. They are not
  lower-risk — they are invisible to the entire assessment pipeline.
- Preprint: *doi:10.21203/rs.3.rs-10884877/v3*

The paper could only point at the hole. **DyadLink is an attempt to fill it:
if no human informant exists, a transparent AI companion can be one — with
the elder's knowledge and consent, never covertly.**

## What it is

Three layers, deliberately separated:

| Layer | Who it serves | What it does |
| --- | --- | --- |
| **Companion** | The elder | Proactive greetings, daily-life topics, voice/video calls with a 3D avatar, barge-in, Cantonese/Mandarin/Taiwan Mandarin/English. Large type, two buttons, zero learning cost. |
| **Observation** | The data | Speech acoustics (pauses, pitch variability), typed-language features, optional **on-device** camera cues (MediaPipe, ~30 aggregate metrics). Everything is compared against the user's **own longitudinal baseline** (EWMA z-scores) — never population thresholds. |
| **Informant output** | Family / clinicians | ECog-domain observation entries, trend charts, plain-language informant reports that *describe observations and explicitly refuse to diagnose*. |

## Ethics is the architecture, not a disclaimer

- **Consent-first, always.** Full-screen informed consent before anything
  runs; withdrawal wipes state. We reject the "stealth cognitive test"
  design pattern outright — deception destroys exactly the trust elder-care
  technology depends on.
- **Raw media never leaves the device.** Camera/mic analysis happens in the
  browser via MediaPipe; only aggregate numbers reach the server. Raw audio
  is never stored; video is never stored or uploaded.
- **No labels shown to the observed person.** Outputs go to authorised human
  reviewers. Crisis language triggers support resources *before* any
  observation flow.
- **Cohort numbers are fixed published results**, never computed live from
  the visitor — the demo cannot accidentally "diagnose" anyone.

## How it works

```
┌────────────┐   voice/video    ┌──────────────────────────────┐
│   Elder    │ ◄──────────────► │  Companion (DeepSeek + TTS)  │
└────────────┘                  │  3D VRM avatar, lip-synced   │
                                └───────────┬──────────────────┘
                                            │ utterances
                                ┌───────────▼──────────────────┐
                                │  On-device + server features │
                                │  acoustics · language · AV   │
                                └───────────┬──────────────────┘
                                            │ numbers only
                                ┌───────────▼──────────────────┐
                                │  Personal baseline (EWMA)    │
                                │  + scope/crisis/budget guard │
                                └───────────┬──────────────────┘
                                            │ observations, not verdicts
                                ┌───────────▼──────────────────┐
                                │  Informant drawer & reports  │
                                └──────────────────────────────┘
```

Key engineering points: streaming token replies with barge-in voice loop
(VAD + WAV upload, DeepSeek ASR), a layered safety stack (deterministic
scope guard → NVIDIA NIM semantic guard → medical pre-filter → crisis
override, all fail-open), API budget guards so a public demo cannot drain
keys, and token-keyed bounded persistence.

## What is proven vs. experimental (honesty section)

- ✅ Daily-use conversation, consent flow, personal-baseline statistics,
  safety guards, four-language UI — working and test-covered (66 tests).
- ✅ Video-call avatar pipeline — implemented and demoed live.
- ⚠️ MediaPipe capture quality on real elder devices, mainland-China CDN
  reachability — implemented, needs field verification.
- ❌ Not a diagnostic tool, not a risk predictor — by design, permanently.

## Prior-work disclosure

DyadLink v1 (UI/UX foundation, conversation engine) predates this hackathon;
v2 — the multimodal capture pipeline, personal-baseline statistics, safety
stack and deployment hardening — is the competition-period work. We disclose
this split per the competition's prior-work rules.

---

## 中文摘要

伴知 DyadLink 源于团队在 ADNI 队列的已发表研究发现：「有没有知情者」对认知
衰退预测的贡献是 ECog 量表分数的两倍（+0.052 vs +0.026），而约四分之一的
长者根本没有知情者。伴知让 AI 以**知情同意、完全透明**的方式成为那个
「知情者」：小伴以语音/视频通话陪伴长者日常聊天，装置端多模态观察只产出
汇总数字，与个人纵向基线比较后生成供家属与医生参考的观察笔记 —— 只描述
观察，绝不下诊断。线上demo：dyadlink.streamlit.app

---

*Built by the DyadLink team for Hackbridge × neXus AI Hackathon 2027.
Questions welcome — the demo is live and the code is in this repository.*
