# Nano Banana 3 API — Python, Node.js and cURL examples (Gemini Nano Banana 3)

[![Get API key](https://img.shields.io/badge/Get%20API%20key-runblob.io-111827?style=flat-square)](https://runblob.io/?utm_source=github&utm_medium=readme&utm_campaign=nano-banana-3-api&utm_content=badge&utm_term=nano-banana-3-api&rb_cl=gh-nb3-api)
[![Nano Banana 3](https://img.shields.io/badge/Nano%20Banana%203-coming%20to%20Runblob-f5c518?style=flat-square)](#nano-banana-3-on-runblob)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg?style=flat-square)](https://www.python.org/)

**Nano Banana 3 API** client and examples: generate and edit images with Google's **Nano Banana 3** (`gemini-nano-banana-3`), **Nano Banana Pro** and **Nano Banana 2 / 2.1** through one REST API and one API key — [Runblob](https://runblob.io/?utm_source=github&utm_medium=readme&utm_campaign=nano-banana-3-api&utm_content=intro&utm_term=nano-banana-3-api&rb_cl=gh-nb3-api).

- Python client in one file (`nano_banana.py`), Node.js and cURL examples
- Text-to-image, image editing, multi-image composition (up to 10 reference images)
- 1K / 2K / 4K output, 11 aspect ratios, webhooks, idempotent retries
- Pay as you go, no subscription; cards, crypto and Russian cards / SBP accepted

<p align="center"><img src="assets/compare/nano-banana-3-info.jpg" width="49%" alt="Nano Banana 3 example: infographic with clean text"> <img src="assets/compare/nano-banana-3-city.jpg" width="49%" alt="Nano Banana 3 example: aerial photo of a coastal city"><br><sub>Made with Nano Banana 3 — <a href="#nano-banana-3-vs-nano-banana-pro-vs-21-vs-2--same-prompt-comparison">see the full same-prompt comparison with Nano Banana Pro, 2.1, 2 and Lite</a></sub></p>

> **Status — December 8, 2026:** Google released Nano Banana 3 today. It is coming to Runblob next, and Runblob will launch it **cheaper than Google's own API price** ($0.0336 per 1K image). Until the switch, every example here runs on **Nano Banana Pro** — change one line (`model=`) when Nano Banana 3 goes live. [Launch status / get notified →](https://runblob.io/en/models/nano-banana-3?utm_source=github&utm_medium=readme&utm_campaign=nano-banana-3-api&utm_content=status&utm_term=nano-banana-3-api&rb_cl=gh-nb3-api)

---

## Contents

- [Nano Banana 3 on Runblob](#nano-banana-3-on-runblob)
- [What's new in Nano Banana 3](#whats-new-in-nano-banana-3)
- [Nano Banana 3 API price](#nano-banana-3-api-price)
- [Quick start (Python)](#quick-start-python)
- [Image editing](#image-editing)
- [Node.js](#nodejs) · [cURL](#curl)
- [API reference](#api-reference)
- [Nano Banana 3 vs Nano Banana Pro vs Nano Banana 2.1](#nano-banana-3-vs-nano-banana-pro-vs-nano-banana-21)
- [Same prompt comparison: Nano Banana 3 vs Pro vs 2.1 vs 2 vs Lite (with images)](#nano-banana-3-vs-nano-banana-pro-vs-21-vs-2--same-prompt-comparison)
- [FAQ](#faq)
- [На русском](#nano-banana-3-api-на-русском)

---

## Nano Banana 3 on Runblob

| | |
| --- | --- |
| Google model id | `gemini-nano-banana-3` |
| Google release | December 8, 2026 (Gemini API, paid tier only — no free tier) |
| On Runblob | coming next — this repository is updated the day it goes live |
| Runblob launch price | below Google's list price of $0.0336 / 1K image |
| Live on Runblob today | Nano Banana Pro, Nano Banana 2.1, Nano Banana 2, Nano Banana 2 Lite, Nano Banana |

Star or watch this repository to see the switch: the client, examples and tables below get the Nano Banana 3 model name and its new modes (transparency, layers, SVG, masks, 8K) the same day.

## What's new in Nano Banana 3

From Google's announcement and the Gemini API model card:

| Feature | What it does |
| --- | --- |
| **Up to 8K** | Native `1K` (default) and `2K`; upscaling to `4K` and **`8K`** |
| **Transparent PNG** | Native alpha channel: product shots, icons, stickers and cutouts with a transparent background |
| **Layer decomposition** | Split one image into 3–6 full-canvas layers (background, objects, text) in a single call |
| **Layered SVG** | Editable `image/svg+xml` with live `<text>` and grouped layers, plus a flat PNG preview |
| **Object segmentation** | Extract one or several objects onto transparent PNGs |
| **Mask editing** | Edit only the white area of a binary mask; every other pixel stays unchanged |
| **Upscaling** | Upscale an existing image to 2K, 4K or 8K without changing the composition |
| **Depth, normals, segmentation maps** | Pixel-aligned perception maps for 3D and compositing workflows |
| **Brand control** | Recolor with HEX codes, restyle text by font name |
| **Thinking levels** | `minimal`, `medium` (default), `high` |
| **Search grounding** | Generation grounded in Google Web and Image Search |
| **Consistency** | Characters and products stay consistent across many edit turns |

Input: text, images and video. Output: images and text. Every image carries a SynthID watermark.

## Nano Banana 3 API price

Google's official Gemini API price for `gemini-nano-banana-3` (paid tier, December 2026):

| Resolution | Google Gemini API | Runblob |
| --- | --- | --- |
| 1K | $0.0336 | launch price below Google |
| 2K | $0.0504 | launch price below Google |
| 4K | $0.113 | launch price below Google |
| 8K | $0.3402 | launch price below Google |

Live on Runblob today — price per image, from:

| Model | 1K | 2K | 4K |
| --- | --- | --- | --- |
| Nano Banana Pro (`pro`) | **$0.013** | **$0.015** | **$0.018** |
| Nano Banana 2.1 (`v2_1`) | **$0.010** | **$0.011** | **$0.015** |
| Nano Banana 2 (`v2`) | **$0.010** | **$0.011** | **$0.0128** |
| Nano Banana 2 Lite (`v2_lite`) | **$0.006** | — | — |
| Nano Banana (`standard`) | **$0.0065** | — | — |

Prices on the Runblob Pro tier (up to −77%). Pay as you go, no subscription; a failed generation is refunded automatically. Current prices: [runblob.io](https://runblob.io/?utm_source=github&utm_medium=readme&utm_campaign=nano-banana-3-api&utm_content=pricing&utm_term=nano-banana-3-api&rb_cl=gh-nb3-api).

## Quick start (Python)

```bash
git clone https://github.com/runblob/nano-banana-3-api.git
cd nano-banana-3-api
pip install -r requirements.txt
export RUNBLOB_API_KEY="your_runblob_api_key"     # https://runblob.io/?utm_source=github&utm_medium=readme&utm_campaign=nano-banana-3-api&utm_content=quickstart&utm_term=nano-banana-3-api&rb_cl=gh-nb3-api
python examples/generate.py
```

```python
from nano_banana import NanoBanana

nb = NanoBanana()  # reads RUNBLOB_API_KEY

image = nb.generate(
    "A tiny glass greenhouse on a mossy forest floor, morning light, macro photo",
    model="pro",          # Nano Banana Pro today → Nano Banana 3 as soon as it is live
    quality="2k",         # standard (1K) | 2k | 4k
    aspect_ratio="16:9",
)
print(image["result_image_url"])
```

`generate()` submits the task and polls until it is done (usually 20–90 s). For servers, call `submit()` with a `callback_url` and receive a webhook instead of polling.

## Image editing

Pass up to 10 reference images (https URLs or base64) to edit a photo, keep a character consistent, or combine several images:

```python
image = nb.edit(
    "Keep the subject and composition exactly; change the lighting to a warm golden-hour sunset",
    images=["https://example.com/photo.jpg"],
    model="pro",
    quality="2k",
)
```

## Node.js

```js
const API = "https://platform.runblob.io/v1/gemini";
const headers = { Authorization: `Bearer ${process.env.RUNBLOB_API_KEY}`, "Content-Type": "application/json" };

const task = await fetch(`${API}/generate`, {
  method: "POST",
  headers,
  body: JSON.stringify({ prompt: "Product shot of matte black headphones on marble", model: "pro", quality: "2k" }),
}).then((r) => r.json());
// poll GET `${API}/generations/${task.task_uuid}` until status is "completed" → result_image_url
```

Full example: [`examples/generate.mjs`](examples/generate.mjs).

## cURL

```bash
curl -X POST https://platform.runblob.io/v1/gemini/generate \
  -H "Authorization: Bearer $RUNBLOB_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Isometric cutaway of a cozy ramen shop at night", "model": "pro", "quality": "2k", "aspect_ratio": "1:1"}'

# → {"task_uuid": "…", "status": "pending", "price": "0.0150"}

curl https://platform.runblob.io/v1/gemini/generations/TASK_UUID \
  -H "Authorization: Bearer $RUNBLOB_API_KEY"

# → {"task_uuid": "…", "status": "completed", "result_image_url": "https://…", "message": null}
```

Polling loop: [`examples/curl.sh`](examples/curl.sh).

## API reference

Base URL `https://platform.runblob.io/v1/gemini` · auth `Authorization: Bearer <API_KEY>`

| Method | Route | |
| --- | --- | --- |
| `POST` | `/generate` | create a task → `201 {task_uuid, status, price}` |
| `GET` | `/generations/{task_uuid}` | `{task_uuid, status, prompt, result_image_url, message}` |
| `GET` | `/generations?limit=50&offset=0` | your recent tasks |

Request body:

| Field | Required | Values |
| --- | --- | --- |
| `prompt` | yes | 1–4000 characters |
| `model` | no | `pro`, `v2_1`, `v2`, `v2_lite`, `standard` (default) — Nano Banana 3 added at launch |
| `quality` | no | `standard` (1K), `2k`, `4k` — 2K/4K on `pro`, `v2`, `v2_1` |
| `aspect_ratio` | no | `auto` (default), `21:9`, `16:9`, `4:3`, `3:2`, `1:1`, `9:16`, `3:4`, `2:3`, `5:4`, `4:5` |
| `images` | no | reference / edit images: https URLs or base64; up to 10 (`pro`, `v2`, `v2_1`, `v2_lite`), 4 (`standard`); JPEG, PNG, WEBP ≤ 20 MB |
| `temperature` | no | `0.0`–`1.0`, default `0.7` |
| `callback_url` | no | webhook URL, called once on `completed` or `failed` |

Header `Idempotency-Key: <uuid>` makes retries safe: the same key returns the same task and is charged once.

Statuses: `pending` → `processing` → `completed` | `failed`. Webhook body: `{"task_uuid", "status", "result_image_url", "message"}`.

Errors: `400` invalid input · `401` bad key · `402` `INSUFFICIENT_CREDITS` · `404` unknown task · `422` schema · `503` maintenance. Failure codes in `message`: `MODERATION_FAILED`, `TIMEOUT`, `NO_IMAGE`, `URL_UNAVAILABLE`, `INVALID_IMAGE`, `IMAGE_TOO_LARGE`, `UNSUPPORTED_IMAGE_FORMAT`, `API_ERROR`, `TASK_FAILED`.

## Nano Banana 3 vs Nano Banana Pro vs Nano Banana 2.1

| | Nano Banana 3 | Nano Banana Pro | Nano Banana 2.1 |
| --- | --- | --- | --- |
| Released | Dec 2026 | Nov 2025 | 2026 |
| Max resolution | 8K | 4K | 4K |
| Transparent PNG | native | — | — |
| Layers / layered SVG | yes | — | — |
| Mask editing | yes | prompt only | prompt only |
| Upscale existing image | 2K / 4K / 8K | — | — |
| Best for | precise editing, brand assets, design files | photoreal quality, text in images | fast, cheap bulk generation |
| On Runblob | coming next | live | live |

## Nano Banana 3 vs Nano Banana Pro vs 2.1 vs 2 — same prompt comparison

Five prompts written in the style of Google's Nano Banana 3 demos — stickers, typography, detail, infographics, brand colour — each run **once, unedited** on **Nano Banana 3** and on every Nano Banana model live on Runblob, on December 8, 2026.

- **Nano Banana 3** images were made in the **Gemini app** (Nano Banana 3 is not on the Runblob API yet): first result, no retries, only resized for the web.
- **Nano Banana Pro / 2.1 / 2 / 2 Lite** images were made through the Runblob API; prices are per image on the Runblob Pro tier.

### Sticker sheet

> **Prompt** (1:1): A sheet of six die-cut vinyl stickers on a plain white background: a banana astronaut, a banana skateboarding, a banana DJ with headphones, a banana wizard, a banana surfing a wave, a banana holding a coffee cup. Bold clean outlines, white sticker border around each, glossy finish, cute modern cartoon style.

<table>
<tr>
<td colspan="2" align="center"><img src="assets/compare/nano-banana-3-stickers.jpg" alt="Nano Banana 3 — sticker sheet" width="100%"><br><b>Nano Banana 3</b> · Gemini app · Google API $0.0336+ → <a href="#nano-banana-3-on-runblob">cheaper on Runblob soon</a></td>
</tr>
<tr>
<td width="50%" align="center"><img src="assets/compare/nano-banana-stickers-pro.jpg" alt="Nano Banana Pro — sticker sheet" width="100%"><br><b>Nano Banana Pro</b> · 2K · from $0.015</td>
<td width="50%" align="center"><img src="assets/compare/nano-banana-stickers-v2_1.jpg" alt="Nano Banana 2.1 — sticker sheet" width="100%"><br><b>Nano Banana 2.1</b> · 2K · from $0.011</td>
</tr>
<tr>
<td width="50%" align="center"><img src="assets/compare/nano-banana-stickers-v2.jpg" alt="Nano Banana 2 — sticker sheet" width="100%"><br><b>Nano Banana 2</b> · 2K · from $0.011</td>
<td width="50%" align="center"><img src="assets/compare/nano-banana-stickers-v2_lite.jpg" alt="Nano Banana 2 Lite — sticker sheet" width="100%"><br><b>Nano Banana 2 Lite</b> · 1K · from $0.006</td>
</tr>
</table>

**Nano Banana 3** draws all six with one consistent character design and adds small storytelling details (music notes, motion lines, sparkles) without being asked. Pro, 2.1 and 2 also hit all six characters with clean die-cut borders. Lite is the budget pick: one skater drifted into a non-banana kid and the cup reads “COFFCE”.

Beyond this test, Nano Banana 3 can return every sticker as a **transparent PNG** (`background: transparent`) or cut them out one by one with **segmentation** — print-ready, no background removal step.

### Typography poster

> **Prompt** (3:4): Minimalist Swiss-style concert poster. Large bold headline text "NANO BANANA" at the top, subtitle "LIVE IN TOKYO · 12.08.2026" below it, a single giant yellow banana built from simple geometric shapes in the center, off-white paper background, red and black accents, subtle print grain texture.

<table>
<tr>
<td colspan="2" align="center"><img src="assets/compare/nano-banana-3-poster.jpg" alt="Nano Banana 3 — Swiss-style poster with text" width="100%"><br><b>Nano Banana 3</b> · Gemini app · Google API $0.0336+ → <a href="#nano-banana-3-on-runblob">cheaper on Runblob soon</a></td>
</tr>
<tr>
<td width="50%" align="center"><img src="assets/compare/nano-banana-poster-pro.jpg" alt="Nano Banana Pro — Swiss-style poster with text" width="100%"><br><b>Nano Banana Pro</b> · 2K · from $0.015</td>
<td width="50%" align="center"><img src="assets/compare/nano-banana-poster-v2_1.jpg" alt="Nano Banana 2.1 — Swiss-style poster with text" width="100%"><br><b>Nano Banana 2.1</b> · 2K · from $0.011</td>
</tr>
<tr>
<td width="50%" align="center"><img src="assets/compare/nano-banana-poster-v2.jpg" alt="Nano Banana 2 — Swiss-style poster with text" width="100%"><br><b>Nano Banana 2</b> · 2K · from $0.011</td>
<td width="50%" align="center"><img src="assets/compare/nano-banana-poster-v2_lite.jpg" alt="Nano Banana 2 Lite — Swiss-style poster with text" width="100%"><br><b>Nano Banana 2 Lite</b> · 1K · from $0.006</td>
</tr>
</table>

**Nano Banana 3** sets the cleanest type of the five — huge headline, exact date, a real Swiss grid with small labels (one label, “01 / TOKYO”, is repeated). Its banana is flat rather than built from geometric shapes; Pro and 2 followed that part more literally. Pro, 2 and Lite keep the small print clean; 2.1 garbles some fine print (“BUINDING”).

Beyond this test, Nano Banana 3 exports a poster as a **layered SVG** with live `<text>` — fix a typo or change the date in a vector editor instead of regenerating — and restyles text by **font name**.

### Detail & realism

> **Prompt** (16:9): Wide aerial photograph of a dense coastal city at golden hour: hundreds of small boats in the harbor, a red lighthouse, narrow streets with tiny people, terracotta roofs, sharp detail everywhere, realistic DSLR photo.

<table>
<tr>
<td colspan="2" align="center"><img src="assets/compare/nano-banana-3-city.jpg" alt="Nano Banana 3 — aerial photo of a coastal city" width="100%"><br><b>Nano Banana 3</b> · Gemini app · Google API $0.0336+ → <a href="#nano-banana-3-on-runblob">cheaper on Runblob soon</a></td>
</tr>
<tr>
<td width="50%" align="center"><img src="assets/compare/nano-banana-city-pro.jpg" alt="Nano Banana Pro — aerial photo of a coastal city" width="100%"><br><b>Nano Banana Pro</b> · 2K · from $0.015</td>
<td width="50%" align="center"><img src="assets/compare/nano-banana-city-v2_1.jpg" alt="Nano Banana 2.1 — aerial photo of a coastal city" width="100%"><br><b>Nano Banana 2.1</b> · 2K · from $0.011</td>
</tr>
<tr>
<td width="50%" align="center"><img src="assets/compare/nano-banana-city-v2.jpg" alt="Nano Banana 2 — aerial photo of a coastal city" width="100%"><br><b>Nano Banana 2</b> · 2K · from $0.011</td>
<td width="50%" align="center"><img src="assets/compare/nano-banana-city-v2_lite.jpg" alt="Nano Banana 2 Lite — aerial photo of a coastal city" width="100%"><br><b>Nano Banana 2 Lite</b> · 1K · from $0.006</td>
</tr>
</table>

**Nano Banana 3** gives the most photographic result: atmospheric haze on the coastline, a red lighthouse on the breakwater, café umbrellas and tiny people that hold up when you zoom in. Pro and 2 are close behind on micro-detail; 2.1 is a bit painterly; Lite is softer at 1K.

Beyond this test, Nano Banana 3 goes up to **8K** (native 1K/2K, built-in upscaling to 4K/8K) and **upscales** an existing image without changing the composition.

### Infographic

> **Prompt** (16:9): Clean flat infographic titled 'How a banana ripens' with 5 numbered stages from green to brown, each stage labeled with a short caption and the number of days, white background, modern sans-serif typography.

<table>
<tr>
<td colspan="2" align="center"><img src="assets/compare/nano-banana-3-info.jpg" alt="Nano Banana 3 — infographic How a banana ripens" width="100%"><br><b>Nano Banana 3</b> · Gemini app · Google API $0.0336+ → <a href="#nano-banana-3-on-runblob">cheaper on Runblob soon</a></td>
</tr>
<tr>
<td width="50%" align="center"><img src="assets/compare/nano-banana-info-pro.jpg" alt="Nano Banana Pro — infographic How a banana ripens" width="100%"><br><b>Nano Banana Pro</b> · 2K · from $0.015</td>
<td width="50%" align="center"><img src="assets/compare/nano-banana-info-v2_1.jpg" alt="Nano Banana 2.1 — infographic How a banana ripens" width="100%"><br><b>Nano Banana 2.1</b> · 2K · from $0.011</td>
</tr>
<tr>
<td width="50%" align="center"><img src="assets/compare/nano-banana-info-v2.jpg" alt="Nano Banana 2 — infographic How a banana ripens" width="100%"><br><b>Nano Banana 2</b> · 2K · from $0.011</td>
<td width="50%" align="center"><img src="assets/compare/nano-banana-info-v2_lite.jpg" alt="Nano Banana 2 Lite — infographic How a banana ripens" width="100%"><br><b>Nano Banana 2 Lite</b> · 1K · from $0.006</td>
</tr>
</table>

**Nano Banana 3** produces a publish-ready infographic: title, subtitle, five stages, day ranges, two-line captions and a “starchy → sweeter” axis, with no typos. Every Nano Banana model gets the title, stages and day ranges right; 2.1 and 2 add richer captions, Pro keeps it minimal.

Beyond this test, Nano Banana 3 can ground infographics in **Google Search** for real facts and figures, and **thinking levels** (`minimal` / `medium` / `high`) trade speed for layout accuracy.

### Brand colour (HEX)

> **Prompt** (4:5): Studio product photo of a glossy ceramic coffee mug in vivid orange-red color (hex FF5A1F), standing on a light grey seamless background next to a ripe yellow banana. Soft daylight from the left, gentle shadow, minimal premium catalog style, sharp focus.

<table>
<tr>
<td colspan="2" align="center"><img src="assets/compare/nano-banana-3-mug.jpg" alt="Nano Banana 3 — orange ceramic mug product photo" width="100%"><br><b>Nano Banana 3</b> · Gemini app · Google API $0.0336+ → <a href="#nano-banana-3-on-runblob">cheaper on Runblob soon</a></td>
</tr>
<tr>
<td width="50%" align="center"><img src="assets/compare/nano-banana-mug-pro.jpg" alt="Nano Banana Pro — orange ceramic mug product photo" width="100%"><br><b>Nano Banana Pro</b> · 2K · from $0.015</td>
<td width="50%" align="center"><img src="assets/compare/nano-banana-mug-v2.jpg" alt="Nano Banana 2 — orange ceramic mug product photo" width="100%"><br><b>Nano Banana 2</b> · 2K · from $0.011</td>
</tr>
</table>

All three make a convincing catalog shot in the same orange-red range. Measured on the mug pixels, Nano Banana 3 and Pro land equally close to `#FF5A1F`, Nano Banana 2 a little darker — in a text-to-image prompt a HEX code is a hint for every model.

Exact colour is where Nano Banana 3's **edit modes** come in: **brand control** recolours an object to an exact HEX code, and **mask editing** changes only the masked area while every other pixel stays identical.

### Verdict

| | Nano Banana 3 | Nano Banana Pro | Nano Banana 2.1 | Nano Banana 2 | Nano Banana 2 Lite |
| --- | --- | --- | --- | --- | --- |
| Text & layout | best | very good | good, fine print slips | very good | good |
| Photorealism | best | very good | good | very good | fair (1K) |
| Follows every detail | very good | very good | good | very good | fair |
| Transparency, layers, SVG, masks, 8K | yes | — | — | — | — |
| Price per image | Google $0.0336+ · Runblob: lower, soon | from $0.013 | from $0.010 | from $0.010 | from $0.006 |

**Nano Banana 3** is the new quality leader and the only one with transparency, layers, SVG, masks and 8K. Until it is live on Runblob, use **Nano Banana Pro** for text and layouts and **Nano Banana 2 / 2.1** for near-Pro quality at a lower price; **2 Lite** is the cheapest way to draft. Switching to Nano Banana 3 will be the same request with a new `model` value.

Run the same prompts yourself: [`examples/generate.py`](examples/generate.py) — swap the prompt and `model=`.

## FAQ

**Is there a Nano Banana 3 API?**
Yes. Google released it on December 8, 2026 as `gemini-nano-banana-3` in the Gemini API (paid tier). Runblob adds it next, at a price below Google's.

**How much does the Nano Banana 3 API cost?**
At Google: $0.0336 (1K), $0.0504 (2K), $0.113 (4K), $0.3402 (8K) per image. On Runblob it launches below those prices.

**Is Nano Banana 3 free?**
Not in the API: Google offers no free tier for `gemini-nano-banana-3`. The Gemini app has limited free use for people 18+.

**Can I use Nano Banana 3 from Python or Node.js without a Google Cloud account?**
Yes — with a Runblob API key: one REST call, no GCP project, no billing setup with Google.

**Does it make transparent PNGs, layers and SVG?**
Nano Banana 3 does all three natively; they appear in this client at launch on Runblob.

**What can I use right now?**
Nano Banana Pro and Nano Banana 2 / 2.1 — the same request, the same code. When Nano Banana 3 is live, change `model=`.

**Is Nano Banana 3 better than Nano Banana Pro?**
In our same-prompt test — yes on typography, infographics and photorealism, and it adds transparency, layers, SVG, masks and 8K that Pro does not have. See the images in the [comparison](#nano-banana-3-vs-nano-banana-pro-vs-21-vs-2--same-prompt-comparison).

**Nano Banana Pro or Nano Banana 2 — which is better?**
See the [same-prompt comparison](#nano-banana-3-vs-nano-banana-pro-vs-21-vs-2--same-prompt-comparison): Nano Banana 3 leads on text and realism; among models live on Runblob, Pro is the most reliable with text, 2 and 2.1 are close on photos and illustrations for less, 2 Lite is the cheapest at 1K.

**Can I pay without a foreign card?**
Yes: Runblob accepts crypto and Russian bank cards / SBP besides regular cards.

---

## Nano Banana 3 API на русском

**Nano Banana 3** — новая модель Google для генерации и редактирования изображений (вышла 8 декабря 2026): 8K, прозрачный PNG, разбор картинки на слои, слоёный SVG с редактируемым текстом, правка по маске, апскейл до 8K.

- **Nano Banana 3 API на Runblob** появится следующей — **дешевле официальной цены Google** ($0,0336 за картинку 1K).
- Уже сейчас доступны Nano Banana Pro (от $0,013), Nano Banana 2.1 и 2 (от $0,010) — тот же запрос, тот же код, меняется только `model`.
- Без подписки, оплата по факту. Принимаем российские карты, СБП и криптовалюту — без зарубежной карты и без аккаунта Google Cloud.
- Ошибочные генерации возвращаются на баланс автоматически.
- [Страница Nano Banana 3 на Runblob — статус запуска и демо](https://runblob.io/ru/models/nano-banana-3?utm_source=github&utm_medium=readme&utm_campaign=nano-banana-3-api&utm_content=ru-page&utm_term=nano-banana-3-api&rb_cl=gh-nb3-api)
- [Сравнение Nano Banana 3 с Nano Banana Pro, 2.1, 2 и 2 Lite на одинаковых промптах](#nano-banana-3-vs-nano-banana-pro-vs-21-vs-2--same-prompt-comparison) — стикеры, постер с текстом, фото города, инфографика, точный цвет.

[Получить API-ключ →](https://runblob.io/?utm_source=github&utm_medium=readme&utm_campaign=nano-banana-3-api&utm_content=ru-cta&utm_term=nano-banana-3-api&rb_cl=gh-nb3-api)

---

## Related

- [Nano Banana 3 on Runblob](https://runblob.io/en/models/nano-banana-3?utm_source=github&utm_medium=readme&utm_campaign=nano-banana-3-api&utm_content=related-page&utm_term=nano-banana-3-api&rb_cl=gh-nb3-api) — launch status, official demos · [runblob/nano-banana-3](https://github.com/runblob/nano-banana-3) — guide, price, examples, prompts and FAQ
- [runblob/agent-skills](https://github.com/runblob/agent-skills) — Nano Banana, GPT Image, Kling, Seedance in Claude Code, Cursor, Codex and 15+ agents
- [runblob/cli](https://github.com/runblob/cli) — `npx runblob` image and video generation from the terminal, MCP server
- Runblob MCP server: `https://mcp.runblob.io` — Nano Banana in Claude, Cursor and any MCP client

Nano Banana, Gemini and SynthID are trademarks of Google LLC. This project is an independent API client by Runblob and is not affiliated with or endorsed by Google.

<!-- keywords: nano banana 3, nano banana 3 api, nano-banana-3, gemini nano banana 3, gemini-nano-banana-3, nano banana 3 api price, nano banana 3 python, nano banana 3 node, nano banana pro api, nano banana 2 api, nano banana 2.1, nano banana 2 lite, nano banana pro vs nano banana 2, nano banana 3 vs nano banana pro, nano banana comparison, nano banana examples, nano banana 3 examples, nano banana 3 vs nano banana 2, nano banana 3 review, gemini image api, nb3 -->
