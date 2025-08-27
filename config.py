"""
إعدادات منصة توليد الاختبارات الذكية
Smart Exam Generator Configuration
"""

import os
from dotenv import load_dotenv

# تحميل متغيرات البيئة من ملف .env
load_dotenv()

class Config:
    """إعدادات التطبيق الأساسية"""
    
    # إعدادات Flask
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    # إعدادات Google Gemini API
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', 'YOUR_API_KEY_HERE')
    GEMINI_MODEL = os.getenv('GEMINI_MODEL', 'gemini-1.5-flash')
    
    # إعدادات التطبيق
    APP_HOST = os.getenv('APP_HOST', '0.0.0.0')
    APP_PORT = int(os.getenv('APP_PORT', 5000))
    
    # إعدادات توليد الأسئلة
    DEFAULT_QUESTIONS_COUNT = 10
    MIN_QUESTIONS_COUNT = 5
    MAX_QUESTIONS_COUNT = 25
    MIN_TEXT_LENGTH = 50
    MAX_TEXT_LENGTH = 10000
    
    # إعدادات الذكاء الاصطناعي
    AI_TIMEOUT = 30  # ثانية
    AI_MAX_RETRIES = 3
    
    # مستويات الصعوبة المتاحة
    DIFFICULTY_LEVELS = {
        'سهل': 'سهل ومناسب للمبتدئين والمرحلة الابتدائية',
        'متوسط': 'متوسط ومناسب للمرحلة المتوسطة والثانوية',
        'صعب': 'صعب ومناسب للمرحلة الجامعية والمتقدمة'
    }
    
    # خيارات عدد الأسئلة
    QUESTIONS_OPTIONS = [5, 10, 15, 20, 25]

    # خيارات اللغة المتاحة
    LANGUAGE_OPTIONS = {
        'ar': 'العربية',
        'en': 'English'
    }

    # اللغة الافتراضية
    DEFAULT_LANGUAGE = 'ar'
    
    @classmethod
    def get_prompt_template(cls, language: str = 'ar') -> str:
        """إرجاع قالب الـ Prompt المستخدم مع الذكاء الاصطناعي حسب اللغة"""

        if language == 'en':
            return """You are an expert teacher in education and assessment. From the following text, generate {num_questions} multiple choice questions (MCQ), difficulty level: {difficulty_desc}.

Question Requirements:
1. Each question has exactly 4 options (A, B, C, D)
2. Clearly identify the correct answer
3. Questions cover the main and important concepts in the text
4. Wrong options are logical and reasonable (cleverly distract the student)
5. Avoid repeating ideas or similar questions
6. Use clear language appropriate for the educational level
7. Focus on understanding, not just memorization

The format should be exactly as follows:
Question 1: [Question text]
A) [First option]
B) [Second option]
C) [Third option]
D) [Fourth option]
Correct Answer: [Correct letter]

Question 2: [Question text]
A) [First option]
B) [Second option]
C) [Third option]
D) [Fourth option]
Correct Answer: [Correct letter]

... and so on

Text to generate questions from:
{lesson_text}"""

        else:  # Arabic (default)
            return """أنت معلم خبير في التعليم والتقييم. من النص التالي، ولّد {num_questions} سؤال اختيار من متعدد (MCQ)، مستوى {difficulty_desc}.

متطلبات الأسئلة:
1. كل سؤال له 4 خيارات بالضبط (أ، ب، ج، د)
2. تحديد الإجابة الصحيحة بوضوح
3. الأسئلة تغطي المفاهيم الأساسية والمهمة في النص
4. الخيارات الخاطئة منطقية ومعقولة (تُشتت الطالب بذكاء)
5. تجنب تكرار الأفكار أو الأسئلة المتشابهة
6. استخدام لغة واضحة ومناسبة للمستوى التعليمي
7. التركيز على الفهم وليس الحفظ فقط

يجب أن يكون التنسيق كالتالي بالضبط:
السؤال 1: [نص السؤال]
أ) [الخيار الأول]
ب) [الخيار الثاني]
ج) [الخيار الثالث]
د) [الخيار الرابع]
الإجابة الصحيحة: [الحرف الصحيح]

السؤال 2: [نص السؤال]
أ) [الخيار الأول]
ب) [الخيار الثاني]
ج) [الخيار الثالث]
د) [الخيار الرابع]
الإجابة الصحيحة: [الحرف الصحيح]

... وهكذا

النص المراد توليد الأسئلة منه:
{lesson_text}"""

class DevelopmentConfig(Config):
    """إعدادات بيئة التطوير"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """إعدادات بيئة الإنتاج"""
    DEBUG = False
    TESTING = False
    
    # إعدادات أمان إضافية للإنتاج
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'

class TestingConfig(Config):
    """إعدادات بيئة الاختبار"""
    DEBUG = True
    TESTING = True
    WTF_CSRF_ENABLED = False

# خريطة البيئات
config_map = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

def get_config(env_name: str = None) -> Config:
    """الحصول على إعدادات البيئة المحددة"""
    if env_name is None:
        env_name = os.getenv('FLASK_ENV', 'default')
    
    return config_map.get(env_name, DevelopmentConfig)