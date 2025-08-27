@echo off
chcp 65001 > nul
echo.
echo ========================================
echo    منصة توليد الاختبارات الذكية
echo    Smart Exam Generator Platform
echo ========================================
echo.

REM التحقق من وجود Python
python --version > nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python غير مثبت على النظام
    echo يرجى تثبيت Python من: https://python.org
    pause
    exit /b 1
)

echo ✅ تم العثور على Python

REM التحقق من وجود pip
pip --version > nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ pip غير متوفر
    pause
    exit /b 1
)

echo ✅ تم العثور على pip

REM تثبيت المكتبات المطلوبة
echo.
echo 📦 تثبيت المكتبات المطلوبة...
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo ❌ فشل في تثبيت المكتبات
    pause
    exit /b 1
)

echo ✅ تم تثبيت المكتبات بنجا��

REM التحقق من وجود مفتاح API
if not defined GEMINI_API_KEY (
    echo.
    echo ⚠️  تحذير: لم يتم العثور على مفتاح Google Gemini API
    echo.
    echo للحصول على مفتاح API:
    echo 1. اذهب إلى: https://makersuite.google.com/app/apikey
    echo 2. سجل الدخول بحساب Google
    echo 3. انقر على "Create API Key"
    echo 4. انسخ المفتاح
    echo.
    echo يمكنك إعداد المفتاح بإحدى الطرق التالية:
    echo 1. إنشاء ملف .env وإضافة: GEMINI_API_KEY=your_key_here
    echo 2. تعديل الكود في app.py مباشرة
    echo.
    set /p continue="Do you want to continue without API key? / هل تريد المتابعة بدون مفتاح API؟ (y/N): "
    if /i not "%continue%"=="y" (
        echo تم إلغاء التشغيل.
        pause
        exit /b 1
    )
)

REM تشغيل التطبيق
echo.
echo 🚀 بدء تشغيل منصة توليد الاختبارات الذكية...
echo 🌐 الرابط: http://localhost:5000
echo ⏹️  للإيقاف: اضغط Ctrl+C
echo.
echo ========================================
echo.

python run.py

echo.
echo 👋 تم إيقاف التطبيق
pause