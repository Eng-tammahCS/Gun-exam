# 🎯 منصة توليد الاختبارات الذكية

## 📋 نظرة عامة

منصة ذكية لتوليد اختبارات الاختيار من متعدد باستخدام الذكاء الاصطناعي. تحويل أي نص تعليمي إلى اختبار تفاعلي بثوانٍ معدودة.

## ✨ الميزات الرئيسية

- 🤖 **توليد ذكي**: استخدام Google Gemini AI لتوليد أسئلة عالية الجودة
- 🌐 **دعم متعدد اللغات**: العربية والإنجليزية مع محاذاة صحيحة
- 👁️ **تحكم مرن**: إظهار/إخفاء حل كل سؤال بشكل منفصل
- 📱 **تصميم متجاوب**: يعمل على جميع الأجهزة
- 🌙 **الوضع الليلي**: تجربة مريحة للعينين
- 📋 **نسخ وتصدير**: حفظ الاختبارات بصيغ مختلفة
- ⚡ **سريع وموثوق**: يعمل مع وبدون API

## 🚀 التشغيل السريع

### 1. التثبيت
```bash
# استنساخ المشروع
git clone [repository-url]
cd exam-generator

# تثبيت المتطلبات
pip install -r requirements.txt
```

### 2. الإعداد (اختياري)
```bash
# إضافة مفتاح Google Gemini API (اختياري)
# إنشاء ملف .env وإضافة:
GOOGLE_API_KEY=your_api_key_here
```

### 3. التشغيل
```bash
# تشغيل التطبيق
python run.py

# أو استخدام الملفات المساعدة
# Windows: scripts/start.bat
# Linux/Mac: scripts/start.sh
```

### 4. الاستخدام
1. افتح المتصفح على `http://localhost:5000`
2. أدخل النص التعليمي
3. اختر الإعدادات (عدد الأسئلة، الصعوبة، اللغة)
4. اضغط "ولّد الاختبار"
5. استخدم أزرار العين 👁️ لإظهار/إخفاء الحلول

## 📁 هيكل المشروع

```
exam-generator/
├── 📄 app.py              # التطبيق الرئيسي
├── ⚙️ config.py           # إعدادات التطبيق
├── 🚀 run.py              # ملف التشغيل
├── 📋 requirements.txt    # متطلبات Python
├── 📁 templates/          # قوالب HTML
│   ├── index.html         # الصفحة الرئيسية
│   └── result.html        # صفحة النتائج
├── 📁 static/             # ملفات CSS/JS
│   └── style.css          # ملف التصميم
├── 📁 docs/               # التوثيق
├── 📁 scripts/            # ملفات مساعدة
├── 📁 tests/              # ملفات الاختبار
└── 📁 assets/             # ملفات تجريبية
```

## 🛠️ التقنيات المستخدمة

- **Backend**: Python, Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **AI**: Google Gemini API
- **Styling**: CSS Grid, Flexbox, CSS Variables
- **Features**: RTL/LTR Support, Dark Mode, Responsive Design

## 📚 التوثيق

- 📖 [دليل الإعداد](docs/API_SETUP.md)
- 🌐 [دعم اللغات](docs/LANGUAGE_FEATURE.md)
- 👁️ [ميزة إخفاء/إظهار الحلول](docs/INDIVIDUAL_ANSWER_TOGGLE.md)
- 📊 [حالة المشروع](docs/PROJECT_STATUS.md)

## 🧪 الاختبار

```bash
# اختبار التثبيت
python scripts/check_installation.py

# اختبار API
python tests/test_api.py

# اختبار بسيط
python tests/simple_test.py
```

## 🤝 المساهمة

نرحب بالمساهمات! يرجى:
1. Fork المشروع
2. إنشاء branch جديد
3. إضافة التحسينات
4. إرسال Pull Request

## 📄 الترخيص

هذا المشروع مفتوح المصدر ومتاح للاستخدام التعليمي.

## 📞 الدعم

للدعم والاستفسارات، يرجى فتح Issue في المستودع.

---

**تم التطوير بـ ❤️ لخدمة التعليم والمعلمين**
