#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
تشغيل منصة توليد الاختبارات الذكية
Smart Exam Generator Platform Runner

هذا الملف يسهل تشغيل التطبيق مع إعدادات مختلفة
"""

import os
import sys
from app import app

def main():
    """تشغيل التطبيق الرئيسي"""
    
    # التحقق من وجود مفتاح API
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key or api_key == 'YOUR_API_KEY_HERE':
        print("⚠️  تحذير: لم يتم العثور على مفتاح Google Gemini API")
        print("📝 يرجى إعداد مفتاح API بإحدى الطرق التالية:")
        print("   1. إنشاء ملف .env وإضافة: GEMINI_API_KEY=your_key_here")
        print("   2. تعيين متغير البيئة: export GEMINI_API_KEY=your_key_here")
        print("   3. تعديل الكود في app.py مباشرة")
        print("🔗 للحصول على مفتاح API: https://makersuite.google.com/app/apikey")
        print()
        
        response = input("هل تريد المتابعة بدون مفتاح API؟ (y/N): ")
        if response.lower() not in ['y', 'yes', 'نعم']:
            print("تم إلغاء التشغيل.")
            sys.exit(1)
    
    # إعدادات التشغيل
    host = os.getenv('APP_HOST', '0.0.0.0')
    port = int(os.getenv('APP_PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    print("🚀 بدء تشغيل منصة توليد الاختبارات الذكية...")
    print(f"🌐 الرابط: http://localhost:{port}")
    print(f"🔧 وضع التطوير: {'مفعّل' if debug else 'معطّل'}")
    print("⏹️  للإيقاف: اضغط Ctrl+C")
    print("-" * 50)
    
    try:
        app.run(
            host=host,
            port=port,
            debug=debug,
            use_reloader=debug
        )
    except KeyboardInterrupt:
        print("\n👋 تم إيقاف التطبيق بنجاح!")
    except Exception as e:
        print(f"❌ خطأ في تشغيل التطبيق: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()