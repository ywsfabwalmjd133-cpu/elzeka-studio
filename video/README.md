# محرك الفيديو — Elzeka Studio v2

تم إصلاح جميع تعارضات النسخة السابقة (سكربت `preview`، وتوحيد `--png` بدلاً من `--out`، وإزالة المسارات الثابتة الخاصة ببيئة `/tmp/bpy313`، واكتشاف `python` تلقائياً على Windows وLinux/macOS).

## المتطلبات
- **Node.js** >= 20
- **Python** >= 3.11 مع تثبيت `pip install -r requirements.txt`
- **FFmpeg** و **FFprobe** مضافين في الـ `PATH`
- **Google Chrome** (للريندر عبر Puppeteer)
- **Blender 5.3.1** (اختياري لمشاهد الـ 3D؛ يدعم تمرير المسار عبر `BLENDER_BIN`)
- متغير البيئة `GEMINI_API_KEY` لتوليد الصوت المصري عبر `gemini-2.5-flash-preview-tts` (صوت `Orus`)

## الأوامر
```bash
# معاينة إطار محدد (يكتب افتراضياً في out/preview-3.0.png)
node scripts/build.mjs --content content/episode.json --preview 3.0 --png out/preview-3.0.png

# تشغيل خط الإنتاج الكامل
node scripts/build.mjs --content content/episode.json

# تشغيل خطوة محددة (tts | beats | verify)
node scripts/build.mjs --content content/episode.json --step tts
node scripts/build.mjs --content content/episode.json --step beats
node scripts/build.mjs --verify out/final-upload.mp4
```

## متغيرات البيئة الاختيارية
- `BLENDER_BIN`: مسار `blender.exe` أو `blender`
- `CHROME_PATH`: مسار Chrome لتشغيل Puppeteer
- `PYTHON_BIN`: مسار Python المفضل (افتراضياً يختبر `python` على Windows و`python3` على Linux/macOS)
