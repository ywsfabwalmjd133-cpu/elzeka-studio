# Elzeka Studio v2 — استوديو الموشن جرافيك والـ 3D لقناة «الذكاء بالمصري»

نسخة معاد بناؤها بالكامل (فرع `v2-motion-studio`) تحوّل المشروع من أدوات إدارة عامة غير مرتبطة بالفيديو إلى **استوديو موشن جرافيك مبني على 4 طبقات وقوالب جاهزة** يتيح لأي AI Agent (Claude / Gemini / Codex) إنتاج فيديوهات YouTube Shorts بجودة تتفوق على أسلوب قناة **متقن | Mutqin** بدون بناء كل مشهد من الصفر.

## ماذا تغيّر في v2؟
- **مصدر واحد للحقيقة (`tools.json`):** استُبدلت الأدوات القديمة بأدوات الموشن جرافيك الـ 10 الفعلية + 3 مكتبات قوالب إضافية (`Remocn` و`HyperFrames` و`Manim`)، وتم ربط `studio/lib/tools.ts` به مباشرة لإزالة الازدواجية.
- **هوية القناة ودليل المخرج الذكي:**
  - `video/config/channel-profile.json` يثبّت كل القواعد المجربة لقناة `@elzeka-belmasry` (صوت مصري `gemini-2.5-flash-preview-tts` بصوت `Orus` على `-14 LUFS`، بدون موسيقى خلفية، خط دبي و`dir="rtl"`، إعدادات Blender 5.3.1 `BLENDER_EEVEE` و`AgX`، منع `NoiseEffect` في Postprocessing 6.39.6، وفلاجات Puppeteer لـ RTX 3050، وقفلة القناة المميزة).
  - `video/prompts/AI-DIRECTOR-PROMPT.md` جاهز لنسخه أو إعطائه لأي AI Agent.
- **إصلاح أخطاء `video/`:**
  - إصلاح سكربت `preview` وتوحيد `--png` (مع دعم `--out` كاسم بديل).
  - إزالة المسارات الثابتة (`/tmp/bpy313` و`noca`/`medallion`) واكتشاف `python` تلقائياً على Windows وLinux/macOS.
  - إضافة `video/requirements.txt` وسكربتات `tts_gemini.py` و`analyze_beats.py` و`verify_output.py`.
- **تثبيت وتحقق + CI:** سكربتات `install/install-motion-stack.ps1` و`.sh` و`verify.ps1` وملف `.github/workflows/ci.yml` و`.gitignore` لمنع تخزين ملفات MP4 ضخمة في Git.

## طريقة رفع الفرع `v2-motion-studio` على GitHub من جهازك
```bash
git clone https://github.com/ywsfabwalmjd133-cpu/elzeka-studio.git
cd elzeka-studio
git checkout -b v2-motion-studio
# انسخ محتويات هذا الملف المضغوط فوق المجلد (مع استبدال الملفات المتطابقة)
git add .
git commit -m "feat: rebuild elzeka-studio v2 around 4-layer motion graphics stack"
git push -u origin v2-motion-studio
```

بعد الرفع، افتح GitHub وراجع الفرع `v2-motion-studio` أو اعمل Pull Request على `main`.
