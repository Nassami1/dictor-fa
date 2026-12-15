# Dictor-FA — آفلاین گفتار به متن فارسی روی Rust (`tinyasr`)

[![Rust](https://img.shields.io/badge/Made%20with-Rust-orange.svg)](#)
[![Engine: tinyasr](https://img.shields.io/badge/Model-tinyasr%20(Zipformer2%20en--fa)-blue.svg)](#مدل-و-پشته)
[![VAD: Silero VAD](https://img.shields.io/badge/VAD-Silero%20VAD-green.svg)](#مدل-و-پشته)
[![Platform: Windows x64](https://img.shields.io/badge/Platform-Windows%2010%2F11%20x64-0078D6.svg)](#دانلود-و-اجرا)
[![Latest Release](https://img.shields.io/github/v/release/sefga/dictor-tinyasr?label=Release&color=2563EB)](https://github.com/sefga/dictor-tinyasr/releases/latest)
[![License: GPL-3.0-or-later](https://img.shields.io/badge/License-GPL--3.0--or--later-brightgreen.svg)](LICENSE)

**Dictor-FA** — دیکتهٔ گفتاری **کاملاً آفلاین** فارسی (و انگلیسی) برای **Windows 10/11 x64** روی Rust خالص: نگه دارید، صحبت کنید، رها کنید — متن در هر فیلد متنی (Notepad، Telegram، مرورگرها، ChatGPT، Obsidian، ترمینال‌ها) چسبانده می‌شود. بدون Python، Electron، FFmpeg، سرور محلی یا کارت گرافیک (**0 GB VRAM**)، بدون شبکه و بدون نیاز به دسترسی مدیر (no admin).

مدل **[tinyasr](https://github.com/dkaraush/tinyasr) (`en-fa`, Zipformer2, 60M پارامتر, `int4`)** با نقطه‌گذاری و حروف بزرگ داخلی، به‌همراه **Silero VAD**، داخل یک فایل اجرایی واحد (~۳۶ مگابایت) جاسازی شده است.

<p align="center">
  <sub>
    آخرین انتشار: <a href="https://github.com/sefga/dictor-tinyasr/releases/latest"><img src="https://img.shields.io/github/v/release/sefga/dictor-tinyasr?display_name=tag&amp;label=latest&amp;color=2563EB" alt="آخرین انتشار" valign="middle" /></a> ·
    همهٔ فایل‌ها: <a href="https://github.com/sefga/dictor-tinyasr/releases/latest">GitHub Releases</a> ·
    <a href="https://github.com/sefga/dictor-tinyasr/releases/latest/download/SHA256SUMS.txt"><code>SHA256SUMS.txt</code></a>
  </sub>
</p>

---

## دانلود و اجرا

- **نصب‌کننده (پیشنهادی):** [`dictor-fa-setup-0.3.1.exe`](https://github.com/sefga/dictor-tinyasr/releases/latest/download/dictor-fa-setup-0.3.1.exe) — نصب per-user در `%LOCALAPPDATA%\Programs\dictor-fa`، **بدون ادمین**، میانبر Start Menu (و Desktop اختیاری)، گزینهٔ autostart اختیاری. چون بیلد امضاشده نیست، SmartScreen ممکن است هشدار دهد: **More info → Run anyway**.
- **نسخهٔ پرتابل:** [`dictor-fa.exe`](https://github.com/sefga/dictor-tinyasr/releases/latest/download/dictor-fa.exe) — بدون نصب، بدون DLL، فقط اجرا کنید. آینهٔ داخل ریپو: [`dist/dictor-fa.exe`](dist/dictor-fa.exe).
- **macOS:** این فورک روی Windows متمرکز است؛ نسخهٔ macOS از شاخهٔ upstream (`sefga/dictor-tinyasr`) قابل ساخت است (به بخش «ساخت از سورس» نگاه کنید).

**اجرا:** پس از دانلود کافی است فایل را اجرا کنید — نیازی به نصب وابستگی نیست (CRT استاتیک، بدون `VCRUNTIME140.dll`). داده‌ها و تنظیمات در `%APPDATA%\TinyASR-FA` ذخیره می‌شوند (اگر پوشهٔ قدیمی `TinyASR Desktop` وجود داشته باشد، هنگام اولین اجرا به‌صورت خودکار مهاجرت می‌کند). کنار فایل اجرایی چیزی نوشته نمی‌شود.

### کنترل‌ها

| عمل | میانبر |
| :--- | :--- |
| نگه‌دارید برای صحبت، رها کنید برای ثبت | **Hold Right-Ctrl** |
| هندزفری (شروع/توقف با دوبار ضربه) | **Double-tap Left-Ctrl** |
| پشتیبان وقتی Right-Ctrl در دسترس نیست | **Ctrl+Win** |
| لغو دیکته | **Esc** |
| دیکته داخل خود برنامه (بدون hotkey/تری) | دکمهٔ **Hold to Talk** در بخش **DICTATE NOW** پنجرهٔ تنظیمات |

نگه‌داشتن کمتر از ۲۵۰ میلی‌ثانیه یک ضربهٔ عادی Ctrl است و هیچ چیزی را فعال نمی‌کند. در حین نگه‌داشتن، یک pill شناور کنار ماوس (بدون گرفتن فوکوس) با نقطهٔ قرمز ضربان‌دار، موج RMS زنده، تایمر و متن جزئی زنده نمایش داده می‌شود؛ با رها کردن، «Writing...» و سپس commit با beam-4 کامل انجام می‌شود.

### خط فرمان (CLI)

```powershell
dictor-fa transcribe <file> [--lang fa|en|auto] [--srt]
```

ترانسکریپت آفلاین هر فایل صوتی (WAV, MP3, M4A, Opus, Ogg Vorbis, FLAC, AIFF, CAF, MP4, WebM) به stdout؛ با `--srt` خروجی SubRip با تایمینگ کلمه‌ای. زبان پیش‌فرض در تنظیمات روی **Auto (FA+EN)** است.

---

## English summary

**Dictor-FA** is a **Rust-based** (`100% native Rust + Win32/Direct2D/WASAPI`), single-binary **offline Persian-first** speech-to-text & audio transcription app for **Windows 10/11 x64**, powered by **[tinyasr](https://github.com/dkaraush/tinyasr)** (**Zipformer2 `en-fa`**, 60M params, `int4`) and **Silero VAD**.

- **Downloads**: [Setup installer](https://github.com/sefga/dictor-tinyasr/releases/latest/download/dictor-fa-setup-0.3.1.exe) (per-user, no admin) · [Portable exe](https://github.com/sefga/dictor-tinyasr/releases/latest/download/dictor-fa.exe) (no install) · [All release assets](https://github.com/sefga/dictor-tinyasr/releases/latest)
- **Zero dependencies**: single ~36 MiB `dictor-fa.exe` (static CRT `+crt-static`, no `VCRUNTIME140.dll`; no Python/Electron/GPU required).
- **Hotkey**: hold **Right-Ctrl** (250 ms tap guard) to talk, release to commit; double-tap **Left-Ctrl** for hands-free (15-min cap); **Ctrl+Win** fallback; **Esc** cancels. In-app DICTATE NOW box works with no hotkey/tray at all.
- **Built for weak CPUs**: `threads = (cores - 1).clamp(1, 4)`, `low_cpu` on ≤4 cores with full `beam = 4` finalization, `Eco` badge in the pill; MMCSS `"Audio"` capture priority.
- **Data-safe & offline**: WAV checkpointing + crash recovery, clipboard snapshot/restore (preserves screenshots/files/HTML/RTF), pure-Rust file transcription via Symphonia.
- **License**: **GNU GPL v3.0 or later** (`GPL-3.0-or-later`). Source + `Cargo.lock` in repo.

---

## مدل و پشته

| مؤلفه | فناوری / مدل | جزئیات |
| :--- | :--- | :--- |
| **زبان و UI** | **Rust** + Win32 / Direct2D (Windows) | کد نیتیو خالص، بدون Electron/Node/Python و بدون DLL شخص ثالث |
| **موتور ASR** | **[`tinyasr`](https://github.com/dkaraush/tinyasr)** (`vendor/tinyasr/`, commit `074a3276`) | Rust خالص، zero dependency، SIMD، streaming + نهایی‌سازی `beam = 4` |
| **مدل آکوستیک** | **`en-fa`** (`Zipformer2`, 60M پارامتر, `int4`) | ~۲۸.۷ MiB gzip؛ نقطه‌گذاری و حروف بزرگ داخلی؛ آموزش روی YODAS v3 (`CC BY 3.0`) |
| **تشخیص گفتار (VAD)** | **Silero VAD** (`silero_vad.onnx.gz`) | برش سکوت و تعیین مرز جمله |
| **ضبط صدا** | **WASAPI** (`cpal`) + **MMCSS `"Audio"`** | نخ اختصاصی پیش‌پردازش 16kHz، صف lock-free |
| **دی‌کدر فایل** | **Symphonia** + **`symphonia-opus`** | Rust خالص، بدون FFmpeg |

## بهینه‌سازی برای سخت‌افزار ضعیف

1. **پروفایل خودکار CPU:** نخ‌های دی‌کودر `(هسته‌ها − ۱).clamp(1, 4)` — همیشه حداقل یک هسته برای سیستم آزاد است. روی ≤۴ هسته، `low_cpu` فعال می‌شود (بازخوانی کمتر هنگام دیکته) ولی متن نهایی همیشه با `beam = 4` کامل ساخته می‌شود.
2. **بدون کار در کال‌بک WASAPI:** کال‌بک فقط بسته‌های خام را در پول قفل‌-آزاد می‌ریزد (بدون allocation و resample) تا `Xrun`ها گفتار را از دست ندهند.
3. **حالت Auto (FA + EN):** پیش‌فرض دو‌زبانه با بار دی‌کودر کمتر.

## قابلیت‌ها و حفاظت داده

- **Pill شناور بدون گرفتن فوکوس** (`WS_EX_NOACTIVATE` + TOPMOST): نقطهٔ قرمز ضربان‌دار 2Hz، موج RMS، برچسب زبان + تایمر، متن جزئی زنده، نشان `Eco` روی CPU ضعیف. وضعیت‌ها: Listening → Writing → پنهان‌شدن خودکار ۶۰۰ms پس از commit موفق؛ خطا/بدون گفتار: پیام کهربایی «No speech — try again».
- **چسباندن امن:** متن با snapshot کامل کلیپ‌بورد (از جمله تصویر/فایل/HTML/RTF) چسبانده و کلیپ‌بورد پس از ۵۰۰ms بازگردانده می‌شود؛ در صورت شکست، متن در pill با راهنمای `Ctrl+C to copy` می‌ماند.
- **ضد crash:** چک‌پوینت دوره‌ای WAV + بازیابی از `draft.json` هنگام استارت. خطای نوشتن چک‌پوینت (مثلاً قفل AV) دیکته را نمی‌کشد — به `%TEMP%` fallback می‌کند.
- **بدون وابستگی به پنجرهٔ اصلی:** هوک سراسری به طول عمر برنامه گره خورده است، نه نمایش پنجره؛ minimize به tray هوک را متوقف نمی‌کند. تولتیپ tray میانبر فعال و وضعیت armed را نشان می‌دهد.
- **تک‌نمونهٔ per-user:** mutex و کلاس پنجره دارای هش SID کاربر هستند — با `dictor.exe` بالادستی و با اجرای elevated/admin برخورد نمی‌کنند؛ اجرای دوم فقط نمونهٔ موجود را focus می‌کند.

---

## ساخت از سورس (لوکال)

پیش‌نیاز Windows: **Rust (MSVC toolchain)** + **Visual Studio Build Tools** با **Windows SDK**. مدل‌ها و سورس `tinyasr` داخل ریپو هستند (`assets/models/`, `vendor/tinyasr/`)؛ به‌روزرسانی از بالادستی:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\fetch-models.ps1
cargo check --all-targets --locked --offline
cargo clippy --no-deps --all-targets --locked --offline -- -D warnings
cargo test --release --locked --offline
cargo build --release --locked --offline
```

خروجی: `target\release\dictor-fa.exe`. ساخت Setup:

```powershell
iscc installer\installer.iss   # Inno Setup 6؛ خروجی در installer\Output\
```

ساخت macOS (از سورس upstream، Apple Silicon):

```bash
cargo clippy --no-deps --all-targets --locked -- -D warnings
cargo test --release --locked
bash scripts/build-macos-app.sh --package
```

### CI

`.github/workflows/windows.yml`: روی هر push به `master` — build استاتیک-CRT + بررسی مدل + Clippy + smoke خط فرمان (silence) + آرتیفکت exe؛ جاب `installer` جداگانه Setup را با Inno می‌سازد. روی تگ `v*` یک GitHub Release با `dictor-fa.exe` + `dictor-fa-setup-<ver>.exe` + `SHA256SUMS.txt` + `LICENSE` + `NOTICE` منتشر می‌شود.

---

## مجوز و انتساب

این پروژه با مجوز **GNU GPL v3.0 or later** (`GPL-3.0-or-later`) منتشر می‌شود — متن کامل در [`LICENSE`](LICENSE). جزئیات در [`NOTICE`](NOTICE) و [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md):

| مؤلفه | مجوز | منبع |
| :--- | :--- | :--- |
| **tinyasr + مدل `en-fa.tzf.gz`** | `GPL-3.0-or-later` | [dkaraush/tinyasr](https://github.com/dkaraush/tinyasr) (commit `074a3276`); آموزش عمدتاً روی [ESPnet YODAS v3](https://huggingface.co/datasets/espnet/yodas3) — `CC BY 3.0` |
| **Silero VAD (`silero_vad.onnx.gz`)** | `MIT` | [snakers4/silero-vad](https://github.com/snakers4/silero-vad) |
| **Symphonia / symphonia-opus** | `MPL-2.0` | [pdeljanov/Symphonia](https://github.com/pdeljanov/Symphonia) |
| **cpal, windows-rs, crossbeam-channel, serde, flate2 و...** | `Apache-2.0` / `MIT` / `BSD` / `ISC` / `Zlib` / `Unlicense` | فهرست کامل و متن مجوزها در [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md)؛ نسخه‌های دقیق در `Cargo.lock` |
