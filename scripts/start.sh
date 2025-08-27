#!/bin/bash

# تعيين الترميز
export LANG=ar_SA.UTF-8
export LC_ALL=ar_SA.UTF-8

echo ""
echo "========================================"
echo "   منصة توليد الاختبارات الذكية"
echo "   Smart Exam Generator Platform"
echo "========================================"
echo ""

# التحقق من وجود Python
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo "❌ Python غير مثبت على النظام"
        echo "يرجى تثبيت Python من: https://python.org"
        exit 1
    else
        PYTHON_CMD="python"
    fi
else
    PYTHON_CMD="python3"
fi

echo "✅ تم العثور على Python"

# التحقق من وجود pip
if ! command -v pip3 &> /dev/null; then
    if ! command -v pip &> /dev/null; then
        echo "❌ pip غير متوفر"
        exit 1
    else
        PIP_CMD="pip"
    fi
else
    PIP_CMD="pip3"
fi

echo "✅ تم العثور ��لى pip"

# تثبيت المكتبات المطلوبة
echo ""
echo "📦 تثبيت المكتبات المطلوبة..."
$PIP_CMD install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ فشل في تثبيت المكتبات"
    exit 1
fi

echo "✅ تم تثبيت المكتبات بنجاح"

# التحقق من وجود مفتاح API
if [ -z "$GEMINI_API_KEY" ]; then
    echo ""
    echo "⚠️  تحذير: لم يتم العثور على مفتاح Google Gemini API"
    echo ""
    echo "للحصول على مفتاح API:"
    echo "1. اذهب إلى: https://makersuite.google.com/app/apikey"
    echo "2. سجل الدخول بحساب Google"
    echo "3. انقر على \"Create API Key\""
    echo "4. انسخ المفتاح"
    echo ""
    echo "يمكنك إعداد المفتاح بإحدى الطرق التالية:"
    echo "1. إنشاء ملف .env وإضافة: GEMINI_API_KEY=your_key_here"
    echo "2. تعيين متغير البيئة: export GEMINI_API_KEY=your_key_here"
    echo "3. تعديل الكود في app.py مباشرة"
    echo ""
    read -p "هل تريد المتابعة بدون مفتاح API؟ (y/N): " continue
    if [[ ! $continue =~ ^[Yy]$ ]]; then
        echo "تم إلغاء التشغيل."
        exit 1
    fi
fi

# تشغيل التطبيق
echo ""
echo "🚀 بدء تشغيل منصة توليد الاختبارات الذكية..."
echo "🌐 الرابط: http://localhost:5000"
echo "⏹️  للإيقاف: اضغط Ctrl+C"
echo ""
echo "========================================"
echo ""

$PYTHON_CMD run.py

echo ""
echo "👋 تم إيقاف التطبيق"