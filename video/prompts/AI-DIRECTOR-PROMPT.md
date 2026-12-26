# دليل المخرج الذكي (AI Director Playbook) — Elzeka Studio v2

هذا الملف موجَّه لأي AI Agent (Claude / Gemini / Codex) يعمل داخل **`elzeka-studio`**.
الهدف: **إنتاج فيديو YouTube Short (1080×1920، 30fps، 45–50 ثانية) لقناة «الذكاء بالمصري» (`@elzeka-belmasry`) بجودة تتجاوز قناة «متقن»** عبر **تركيب القوالب الجاهزة** من الطبقات الأربع بدلاً من كتابة كل شيء من الصفر.

## 1. اقرأ أولاً قبل كتابة أي كود
- `tools.json` — قائمة الأدوات الـ 10 الفعلية + إضافات القوالب ومساراتها.
- `video/config/channel-profile.json` — قواعد الصوت، الخطوط، Blender، Postprocessing، والقفلة.

## 2. قاعدة العمل الذهبية: استعن بالقوالب الجاهزة
لا ترسم أشكال 2D بدائية من الصفر. اسحب مكوّناتك من:
1. **الستايل والقوالب:** `Lemo-Opuscar` (`brick-toy`, `data-physical`, أيزومتريك، قصاصات ورق) + `pixelfx` (مؤثرات بيكسل بإضاءة) + `ClaudeAnimationBase` + مكتبات برومبتات `awesome-opus5-5-videos` و`opus-video-prompts`.
2. **الفيزياء والإضاءة:** `react-three-rapier` + `react-postprocessing` (**Bloom + ChromaticAberration + Vignette فقط**؛ ممنوع `NoiseEffect`).
3. **الـ 3D:** `Three.js` للمشاهد الأيزومترية + **Blender 5.3.1 headless** لـ 4–5 مشاهد 3D غنية بالألوان والحركة (`BLENDER_EEVEE`، Gradient World، `AgX`، `Emission 2.0–2.4`).
4. **الإيقاع والكاميرا:** `librosa` (`beats.json`) + `video-shotcraft` (مثل `crane-rise-reveal` و`beat-cut-moves`).

## 3. قواعد لا تُكسر أبداً
- **صوت بدون موسيقى خلفية:** تعليق مصري عبر `gemini-2.5-flash-preview-tts` (صوت `Orus`) + SFX + نبض خفيف فقط، مضبوط على `-14 LUFS`.
- **العربي RTL:** لفّ أي نص أو رقم إنجليزي في `<span class="ltr">`. لا تضع `text-shadow` على `background-clip: text`؛ استخدم `filter: drop-shadow`.
- **الأداء:** في Puppeteer على Windows/RTX 3050 استخدم `--use-gl=angle --use-angle=d3d11`.
- **طبقة المؤثرات:** `#px-canvas` بـ `z-index` أعلى من الكروت.
- **قفلة القناة المميزة:** اللوجو + حلقة دوارة + الماوس يدوس اشتراك على `getBoundingClientRect()` + جرس يهتز + confetti + لايك + تعليق + كروت `card1–card3` + علم مصر SVG.
- **ممنوع الكتابة فوق الفيديوهات القديمة:** أنشئ دائماً فولدر جديد لكل حلقة داخل `outputs/`.

## 4. خطوات التنفيذ والتحقق (إلزامي)
1. اكتب **الستوري بورد** وزّع فيه اللقطات على بطاقات `video-shotcraft`.
2. ولّد التعليق المصري وحلّل الإيقاع (`beats.json`).
3. أنتج **Preview Frames** لكل مشهد ولكل جزء HTML وتأكد من عدم وجود تداخل أو قصّ.
4. رندر نسختين:
   - الماستر: `CRF 17`
   - نسخة الرفع: `CRF 22`
5. شغّل `python video/scripts/verify_output.py <path-to-mp4>` للتحقق من `ffprobe` و`ebur128` (~`-14 LUFS`) واستخرج فريمات من الفيديو النهائي لمراجعتها بعينك.
