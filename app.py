from flask import Flask, render_template, request, jsonify, flash
import google.generativeai as genai
import os
import re
from typing import List, Dict
from config import get_config

# إنشاء التطبيق مع الإعدادات
config = get_config()
app = Flask(__name__)
app.config.from_object(config)

# إعداد Google Gemini API
genai.configure(api_key=config.GEMINI_API_KEY)

def generate_demo_questions(lesson_text: str, num_questions: int, difficulty: str, language: str = 'ar') -> str:
    """
    توليد أسئلة تجريبية للعرض التوضيحي
    """
    # استخدام طول النص لتخصيص السؤال الأول
    text_length = len(lesson_text)

    if language == 'en':
        demo_questions = f"""Question 1: Approximately how many characters are in the given text?
A) Less than {text_length//2}
B) About {text_length}
C) More than {text_length*2}
D) Not specified
Correct Answer: B

Question 2: What is the main topic of the given text?
A) Mathematics
B) Science
C) History
D) Language
Correct Answer: B

Question 3: How many questions are required in this test?
A) {num_questions - 2}
B) {num_questions - 1}
C) {num_questions}
D) {num_questions + 1}
Correct Answer: C

Question 4: What is the difficulty level set for this test?
A) Very easy
B) {difficulty}
C) Very hard
D) Not specified
Correct Answer: B"""

        # إضافة المزيد من الأسئلة حسب العدد المطلوب
        for i in range(5, num_questions + 1):
            demo_questions += f"""

Question {i}: This is demo question number {i} based on the given text?
A) First option
B) Second option
C) Third option
D) Fourth option
Correct Answer: A"""

    else:  # Arabic (default)
        demo_questions = f"""السؤال 1: كم عدد الأحرف تقريباً في النص المعطى؟
أ) أقل من {text_length//2}
ب) حوالي {text_length}
ج) أكثر من {text_length*2}
د) غير محدد
الإجابة الصحيحة: ب

السؤال 2: ما هو الموضوع الرئيسي في النص المعطى؟
أ) الرياضيات
ب) العلوم
ج) التاريخ
د) اللغة العربية
الإجابة الصحيحة: ب

السؤال 3: كم عدد الأسئلة المطلوبة في هذا الاختبار؟
أ) {num_questions - 2}
ب) {num_questions - 1}
ج) {num_questions}
د) {num_questions + 1}
الإجابة الصحيحة: ج

السؤال 4: ما هو مستوى الصعوبة المحدد لهذا الاختبار؟
أ) سهل جداً
ب) {difficulty}
ج) صعب جداً
د) غير محدد
الإجابة الصحيحة: ب"""

        # إضافة المزيد من الأسئلة حسب العدد المطلوب
        for i in range(5, num_questions + 1):
            demo_questions += f"""

السؤال {i}: هذا سؤال تجريبي رقم {i} مبني على النص المعطى؟
أ) خيار أول
ب) خيار ثاني
ج) خيار ثالث
د) خيار رابع
الإجابة الصحيحة: أ"""

    return demo_questions

def generate_mcq_questions(lesson_text: str, num_questions: int, difficulty: str, language: str = 'ar') -> str:
    """
    توليد أسئلة اختيار من متعدد باستخدام Google Gemini
    """
    try:
        # التحقق من مفتاح API
        if not config.GEMINI_API_KEY or config.GEMINI_API_KEY == 'YOUR_API_KEY_HERE':
            note = "\n\n⚠️ ملاحظة: هذه أسئلة تجريبية. لتوليد أسئلة حقيقية، يرجى إضافة مفتاح Google Gemini API في ملف .env" if language == 'ar' else "\n\n⚠️ Note: These are demo questions. To generate real questions, please add Google Gemini API key in .env file"
            return generate_demo_questions(lesson_text, num_questions, difficulty, language) + note

        # إعداد النموذج مع معالجة أخطاء أفضل
        try:
            model = genai.GenerativeModel('gemini-1.5-flash')
        except Exception as model_error:
            print(f"خطأ في إعداد النموذج: {str(model_error)}")
            # جرب نموذج بديل
            try:
                model = genai.GenerativeModel('gemini-pro')
            except Exception as fallback_error:
                print(f"خطأ في النموذج البديل: {str(fallback_error)}")
                note = "\n\n⚠️ ملاحظة: لا يمكن الوصول إلى نموذج Gemini. تم عرض أسئلة تجريبية." if language == 'ar' else "\n\n⚠️ Note: Cannot access Gemini model. Demo questions displayed."
                return generate_demo_questions(lesson_text, num_questions, difficulty, language) + note

        # الحصول على وصف مستوى الصعوبة
        difficulty_desc = config.DIFFICULTY_LEVELS.get(
            difficulty,
            config.DIFFICULTY_LEVELS['متوسط']
        )

        # إنشاء الـ Prompt باستخدام القالب من الإعدادات
        prompt = config.get_prompt_template(language).format(
            num_questions=num_questions,
            difficulty_desc=difficulty_desc,
            lesson_text=lesson_text
        )

        # إرسال الطلب إلى Gemini مع معالجة أخطاء محسنة
        try:
            response = model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.7,
                    max_output_tokens=2048,
                )
            )

            if response.text:
                return response.text
            else:
                note = "\n\n⚠️ ملاحظة: لم يتم الحصول على إجابة من Gemini. تم عرض أسئلة تجريبية." if language == 'ar' else "\n\n⚠️ Note: No response from Gemini. Demo questions displayed."
                return generate_demo_questions(lesson_text, num_questions, difficulty, language) + note

        except Exception as generation_error:
            error_msg = str(generation_error)
            print(f"خطأ في توليد المحتوى: {error_msg}")

            # إرجاع أسئلة تجريبية مع رسالة الخطأ
            demo_result = generate_demo_questions(lesson_text, num_questions, difficulty, language)

            # رسائل خطأ مخصصة
            if "API_KEY_INVALID" in error_msg:
                note = "\n\n⚠️ ملاحظة: مفتاح API غير صحيح. تم عرض أسئلة تجريبية." if language == 'ar' else "\n\n⚠️ Note: Invalid API key. Demo questions displayed."
                return demo_result + note
            elif "QUOTA_EXCEEDED" in error_msg:
                note = "\n\n⚠️ ملاحظة: تم تجاوز حد الاستخدام المسموح. تم عرض أسئلة تجريبية." if language == 'ar' else "\n\n⚠️ Note: Usage quota exceeded. Demo questions displayed."
                return demo_result + note
            elif "PERMISSION_DENIED" in error_msg:
                note = "\n\n⚠️ ملاحظة: لا يوجد صلاحية للوصول إلى API. تم عرض أسئلة تجريبية." if language == 'ar' else "\n\n⚠️ Note: No permission to access API. Demo questions displayed."
                return demo_result + note
            else:
                note = f"\n\n⚠️ ملاحظة: حدث خطأ ({error_msg[:100]}...). تم عرض أسئلة تجريبية." if language == 'ar' else f"\n\n⚠️ Note: Error occurred ({error_msg[:100]}...). Demo questions displayed."
                return demo_result + note

    except Exception as e:
        print(f"خطأ عام في توليد الأسئلة: {str(e)}")
        note = f"\n\n⚠️ ملاحظة: حدث خطأ غير متوقع. تم عرض أسئلة تجريبية." if language == 'ar' else f"\n\n⚠️ Note: Unexpected error occurred. Demo questions displayed."
        return generate_demo_questions(lesson_text, num_questions, difficulty, language) + note

def parse_questions(generated_text: str, language: str = 'ar') -> List[Dict]:
    """
    تحليل النص المولد وتحويله إلى قائمة من الأسئلة المنظمة
    """
    questions = []
    
    # تقسيم النص إلى أسئلة منفصلة حسب اللغة
    if language == 'en':
        question_blocks = re.split(r'Question \d+:', generated_text)
    else:  # Arabic
        question_blocks = re.split(r'السؤال \d+:', generated_text)
    
    for i, block in enumerate(question_blocks[1:], 1):  # تجاهل الجزء الأول الفارغ
        lines = [line.strip() for line in block.strip().split('\n') if line.strip()]
        
        if len(lines) >= 6:  # سؤال + 4 خيارات + إجابة
            question_text = lines[0]
            options = {}
            correct_answer = ""
            
            # استخراج الخيارات حسب اللغة
            if language == 'en':
                for line in lines[1:5]:
                    if line.startswith(('A)', 'B)', 'C)', 'D)')):
                        letter = line[0]
                        text = line[3:].strip()
                        options[letter] = text

                # استخراج الإجابة الصحيحة للإنجليزية
                for line in lines:
                    if 'Correct Answer' in line:
                        # البحث عن الحرف في السطر
                        for letter in ['A', 'B', 'C', 'D']:
                            if letter in line:
                                correct_answer = letter
                                break
            else:  # Arabic
                for line in lines[1:5]:
                    if line.startswith(('أ)', 'ب)', 'ج)', 'د)')):
                        letter = line[0]
                        text = line[3:].strip()
                        options[letter] = text

                # استخراج الإجابة الصحيحة للعربية
                for line in lines:
                    if 'الإجابة الصحيحة' in line or 'الإجابة:' in line:
                        # البحث عن الحرف في السطر
                        for letter in ['أ', 'ب', 'ج', 'د']:
                            if letter in line:
                                correct_answer = letter
                                break
            
            if question_text and len(options) == 4 and correct_answer:
                questions.append({
                    'number': i,
                    'question': question_text,
                    'options': options,
                    'correct_answer': correct_answer
                })
    
    return questions

@app.route('/')
def index():
    """الصفحة الرئيسية"""
    # تمرير الإعدادات إلى القالب
    return render_template('index.html',
                         questions_options=config.QUESTIONS_OPTIONS,
                         difficulty_levels=list(config.DIFFICULTY_LEVELS.keys()),
                         language_options=config.LANGUAGE_OPTIONS)

@app.route('/generate', methods=['POST'])
def generate_exam():
    """توليد الاختبار"""
    try:
        # استلام البيانات من النموذج
        lesson_text = request.form.get('lesson_text', '').strip()
        num_questions = int(request.form.get('num_questions', config.DEFAULT_QUESTIONS_COUNT))
        difficulty = request.form.get('difficulty', 'متوسط')
        language = request.form.get('language', config.DEFAULT_LANGUAGE)
        
        # التحقق من صحة البيانات
        if not lesson_text:
            flash('يرجى إدخال نص الدرس', 'error')
            return render_template('index.html',
                                 questions_options=config.QUESTIONS_OPTIONS,
                                 difficulty_levels=list(config.DIFFICULTY_LEVELS.keys()),
                                 language_options=config.LANGUAGE_OPTIONS)
        
        if len(lesson_text) < config.MIN_TEXT_LENGTH:
            flash(f'النص قصير جداً. يرجى إدخال نص أطول من {config.MIN_TEXT_LENGTH} حرف لتوليد أسئلة مفيدة', 'error')
            return render_template('index.html',
                                 questions_options=config.QUESTIONS_OPTIONS,
                                 difficulty_levels=list(config.DIFFICULTY_LEVELS.keys()),
                                 language_options=config.LANGUAGE_OPTIONS)
        
        if len(lesson_text) > config.MAX_TEXT_LENGTH:
            flash(f'النص طويل جداً. يرجى إدخال نص أقصر من {config.MAX_TEXT_LENGTH} حرف', 'error')
            return render_template('index.html',
                                 questions_options=config.QUESTIONS_OPTIONS,
                                 difficulty_levels=list(config.DIFFICULTY_LEVELS.keys()),
                                 language_options=config.LANGUAGE_OPTIONS)
        
        if num_questions < config.MIN_QUESTIONS_COUNT or num_questions > config.MAX_QUESTIONS_COUNT:
            flash(f'عدد الأسئلة يجب أن يكون بين {config.MIN_QUESTIONS_COUNT} و {config.MAX_QUESTIONS_COUNT}', 'error')
            return render_template('index.html',
                                 questions_options=config.QUESTIONS_OPTIONS,
                                 difficulty_levels=list(config.DIFFICULTY_LEVELS.keys()),
                                 language_options=config.LANGUAGE_OPTIONS)
        
        # توليد الأسئلة
        generated_text = generate_mcq_questions(lesson_text, num_questions, difficulty, language)

        # تحليل الأسئلة
        questions = parse_questions(generated_text, language)
        
        if not questions:
            # إذا فشل التحليل، عرض النص الخام
            return render_template('result.html',
                                 raw_text=generated_text,
                                 questions=None,
                                 lesson_text=lesson_text[:100] + "...",
                                 language=language)
        
        return render_template('result.html',
                             questions=questions,
                             raw_text=generated_text,
                             lesson_text=lesson_text[:100] + "...",
                             language=language)
        
    except ValueError:
        flash('يرجى اختيار عدد صحيح من الأسئلة', 'error')
        return render_template('index.html',
                             questions_options=config.QUESTIONS_OPTIONS,
                             difficulty_levels=list(config.DIFFICULTY_LEVELS.keys()),
                             language_options=config.LANGUAGE_OPTIONS)
    except Exception as e:
        flash(f'حدث خطأ: {str(e)}', 'error')
        return render_template('index.html',
                             questions_options=config.QUESTIONS_OPTIONS,
                             difficulty_levels=list(config.DIFFICULTY_LEVELS.keys()),
                             language_options=config.LANGUAGE_OPTIONS)

@app.route('/api/copy-text', methods=['POST'])
def copy_text():
    """API لنسخ النص (للاستخدام مع JavaScript)"""
    try:
        _ = request.json.get('text', '')  # نحصل على النص ولكن لا نحتاجه فعلياً
        return jsonify({'success': True, 'message': 'تم نسخ النص بنجاح'})
    except Exception as e:
        return jsonify({'success': False, 'message': f'خطأ: {str(e)}'})

@app.errorhandler(404)
def not_found_error(_):
    """معالج خطأ 404"""
    return render_template('index.html'), 404

@app.errorhandler(500)
def internal_error(_):
    """معالج خطأ 500"""
    flash('حدث خطأ داخلي في الخادم. يرجى المحاولة لاحقاً', 'error')
    return render_template('index.html',
                         questions_options=config.QUESTIONS_OPTIONS,
                         difficulty_levels=list(config.DIFFICULTY_LEVELS.keys()),
                         language_options=config.LANGUAGE_OPTIONS), 500

if __name__ == '__main__':
    # التأكد من وجود مجلدات القوالب والملفات الثابتة
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    
    # تشغيل التطبيق
    app.run(
        debug=config.DEBUG,
        host=config.APP_HOST,
        port=config.APP_PORT
    )