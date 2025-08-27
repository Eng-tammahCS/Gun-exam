#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
اختبار Google Gemini API
"""

import google.generativeai as genai
from dotenv import load_dotenv
import os

# تحميل متغيرات البيئة
load_dotenv()

def test_gemini_api():
    """اختبار الاتصال بـ Google Gemini API"""
    
    # الحصول على مفتاح API
    api_key = os.getenv('GEMINI_API_KEY')
    
    if not api_key or api_key == 'YOUR_API_KEY_HERE':
        print("❌ لم يتم العثور على مفتاح API")
        return False
    
    print(f"🔑 مفتاح API: {api_key[:10]}...")
    
    try:
        # إعداد API
        genai.configure(api_key=api_key)
        
        # اختبار النماذج المتاحة
        print("📋 النماذج المتاحة:")
        for model in genai.list_models():
            if 'generateContent' in model.supported_generation_methods:
                print(f"  - {model.name}")
        
        # اختبار توليد محتوى بسيط
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        prompt = "اكتب سؤال اختيار من متعدد بسيط عن الرياضيات"
        
        print("\n🧪 اختبار توليد المحتوى...")
        print(f"📝 السؤال: {prompt}")
        
        response = model.generate_content(prompt)
        
        if response.text:
            print("✅ نجح الاختبار!")
            print(f"📄 الإجابة: {response.text[:200]}...")
            return True
        else:
            print("❌ لم يتم الحصول على إجابة")
            return False
            
    except Exception as e:
        print(f"❌ خطأ في الاختبار: {str(e)}")
        return False

if __name__ == '__main__':
    print("🚀 بدء اختبار Google Gemini API...")
    print("-" * 50)
    
    success = test_gemini_api()
    
    print("-" * 50)
    if success:
        print("🎉 API يعمل بنجاح!")
    else:
        print("💔 فشل في اختبار API")
