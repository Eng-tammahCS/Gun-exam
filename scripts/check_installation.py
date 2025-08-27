#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
فحص صحة تثبيت منصة توليد الاختبارات الذكية
Smart Exam Generator Installation Check

هذا الملف يتحقق من صحة تثبيت جميع المتطلبات
"""

import sys
import os
import importlib
from typing import List, Tuple

def check_python_version() -> Tuple[bool, str]:
    """التحقق من إصدار Python"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        return True, f"✅ Python {version.major}.{version.minor}.{version.micro}"
    else:
        return False, f"❌ Python {version.major}.{version.minor}.{version.micro} (يتطلب 3.8 أو أحدث)"

def check_required_packages() -> List[Tuple[str, bool, str]]:
    """التحقق من المكتبات المطلوبة"""
    required_packages = [
        ('flask', 'Flask'),
        ('google.generativeai', 'Google Generative AI'),
        ('jinja2', 'Jinja2'),
        ('werkzeug', 'Werkzeug'),
        ('markupsafe', 'MarkupSafe'),
        ('itsdangerous', 'ItsDangerous'),
        ('click', 'Click'),
        ('blinker', 'Blinker')
    ]
    
    results = []
    for package_name, display_name in required_packages:
        try:
            module = importlib.import_module(package_name)
            version = getattr(module, '__version__', 'غير معروف')
            results.append((display_name, True, f"✅ {display_name} {version}"))
        except ImportError:
            results.append((display_name, False, f"❌ {display_name} غير مثبت"))
    
    return results

def check_project_files() -> List[Tuple[str, bool, str]]:
    """التحقق من وجود ملفات المشروع"""
    required_files = [
        ('app.py', 'الملف الرئيسي للتطبيق'),
        ('config.py', 'ملف الإعدادات'),
        ('run.py', 'ملف تشغيل التطبيق'),
        ('requirements.txt', 'قائمة المكتبات المطلوبة'),
        ('templates/index.html', 'الصفحة الرئيسية'),
        ('templates/result.html', 'صفحة النتائج'),
        ('static/style.css', 'ملف التنسيق'),
        ('README.md', 'ملف التوثيق'),
        ('QUICK_START.md', 'دليل البدء السريع')
    ]
    
    results = []
    for file_path, description in required_files:
        if os.path.exists(file_path):
            results.append((file_path, True, f"✅ {description}"))
        else:
            results.append((file_path, False, f"❌ {description} مفقود"))
    
    return results

def check_api_key() -> Tuple[bool, str]:
    """التحقق من وجود مفتاح API"""
    api_key = os.getenv('GEMINI_API_KEY')
    
    if api_key and api_key != 'YOUR_API_KEY_HERE':
        return True, "✅ مفتاح Google Gemini API موجود"
    else:
        return False, "⚠️  مفتاح Google Gemini API غير مُعدّ"

def check_directories() -> List[Tuple[str, bool, str]]:
    """التحقق من وجود المجلدات المطلوبة"""
    required_dirs = [
        ('templates', 'مجلد القوالب'),
        ('static', 'مجلد الملفات الثابتة')
    ]
    
    results = []
    for dir_path, description in required_dirs:
        if os.path.isdir(dir_path):
            results.append((dir_path, True, f"✅ {description}"))
        else:
            results.append((dir_path, False, f"❌ {description} مفقود"))
    
    return results

def main():
    """الدالة الرئيسية للفحص"""
    print("=" * 60)
    print("🔍 فحص صحة تثبيت منصة توليد الاختبارات الذكية")
    print("   Smart Exam Generator Installation Check")
    print("=" * 60)
    print()
    
    all_good = True
    
    # فحص إصدار Python
    print("🐍 فحص إصدار Python:")
    python_ok, python_msg = check_python_version()
    print(f"   {python_msg}")
    if not python_ok:
        all_good = False
    print()
    
    # فحص المكتبات المطلوبة
    print("📦 فحص المكتبات المطلوبة:")
    package_results = check_required_packages()
    for name, status, msg in package_results:
        print(f"   {msg}")
        if not status:
            all_good = False
    print()
    
    # فحص ملفات المشروع
    print("📁 فحص ملفات المشروع:")
    file_results = check_project_files()
    for name, status, msg in file_results:
        print(f"   {msg}")
        if not status:
            all_good = False
    print()
    
    # فحص المجلدات
    print("📂 فحص المجلدات:")
    dir_results = check_directories()
    for name, status, msg in dir_results:
        print(f"   {msg}")
        if not status:
            all_good = False
    print()
    
    # فحص مفتاح API
    print("🔑 فحص مفتاح API:")
    api_ok, api_msg = check_api_key()
    print(f"   {api_msg}")
    if not api_ok:
        print("   💡 للحصول على مفتاح API:")
        print("      1. ��ذهب إلى: https://makersuite.google.com/app/apikey")
        print("      2. سجل الدخول بحساب Google")
        print("      3. انقر على 'Create API Key'")
        print("      4. انسخ المفتاح وأعدّه في متغير البيئة GEMINI_API_KEY")
    print()
    
    # النتيجة النهائية
    print("=" * 60)
    if all_good and api_ok:
        print("🎉 ممتاز! جميع المتطلبات مثبتة بشكل صحيح")
        print("🚀 يمكنك الآن تشغيل التطبيق باستخدام: python run.py")
    elif all_good:
        print("⚠️  المتطلبات مثبتة ولكن مفتاح API غير مُعدّ")
        print("🔧 أعدّ مفتاح Google Gemini API ثم شغّل التطبيق")
    else:
        print("❌ يوجد مشاكل في التثبيت")
        print("🔧 يرجى حل المشاكل المذكورة أعلاه")
        
        if not all([status for _, status, _ in package_results]):
            print("📦 لتثبيت المكتبات المطلوبة: pip install -r requirements.txt")
    
    print("=" * 60)
    
    return all_good and api_ok

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)