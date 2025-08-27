# 🚀 دليل البدء السريع - منصة توليد الاختبارات الذكية

## 📋 الخطوات السريعة

### 1️⃣ تثبيت المتطلبات
```bash
pip install -r requirements.txt
```

### 2️⃣ إعداد مفتاح Google Gemini API

**احصل على مفتاح API:**
- اذهب إلى: https://makersuite.google.com/app/apikey
- سجل الدخول بحساب Google
- انقر على "Create API Key"
- انسخ المفتاح

**إعداد المفتاح (اختر إحدى الطرق):**

**الطريقة الأولى - متغير البيئة (الأكثر أماناً):**
```bash
# Windows
set GEMINI_API_KEY=your_api_key_here

# macOS/Linux
export GEMINI_API_KEY=your_api_key_here
```

**الطريقة الثانية - ملف .env:**
```bash
# أنشئ ملف .env في مجلد المشروع
echo "GEMINI_API_KEY=your_api_key_here" > .env
```

**الطريقة الثالثة - تعديل الكود:**
افتح `config.py` وغيّر:
```python
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', 'AIzaSyBVXiG1kbOqdCay44OK2cfXK37_BFzktms')
```

### 3️⃣ تشغيل التطبيق

**الطريقة السهلة:**
```bash
# Windows
start.bat

# macOS/Linux
./start.sh
```

**الطريقة اليدوية:**
```bash
python run.py
```

### 4️⃣ فتح المتصفح
اذهب إلى: http://localhost:5000

---

## 🎯 كيفية الاستخدام

1. **أدخل النص التعليمي** في المربع الكبير
2. **اختر عدد الأسئلة** (5-25 سؤال)
3. **اختر مستوى الصعوبة** (سهل/متوسط/صعب)
4. **انقر "ولّد الاختبار الآن"**
5. **انسخ أو صدّر النتيجة**

---

## 🔧 استكشاف الأخطاء

### ❌ خطأ: API key not valid
**الحل:** تأكد من صحة مفتاح API وأنه مفعّل

### ❌ خطأ: ModuleNotFoundError
**الحل:** 
```bash
pip install -r requirements.txt
```

### ❌ خطأ: Address already in use
**الحل:** غيّر المنفذ في `config.py`:
```python
APP_PORT = 5001
```

---

## 📁 ملفات مهمة

- `app.py` - التطبيق الرئيسي
- `config.py` - الإعدادات
- `templates/` - صفحات HTML
- `static/` - ملفات CSS
- `test_example.txt` - نص تجريبي للاختبار

---

## ���� نصائح

- **النص الأفضل:** 200-2000 حرف للحصول على أسئلة جيدة
- **المحتوى المناسب:** نصوص تعليمية واضحة ومنظمة
- **الوضع الليلي:** انقر على 🌙 في أعلى الصفحة
- **النسخ السريع:** استخدم زر "نسخ إلى الحافظة"

---

## 🆘 الدعم

إذا واجهت مشاكل:
1. راجع ملف `README.md` للتفاصيل الكاملة
2. تأكد من صحة مفتاح API
3. تحقق من اتصال الإنترنت
4. جرب النص التجريبي في `test_example.txt`

---

**🎉 استمتع بتوليد اختبارات ذكية!**