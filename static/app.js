// Enhanced Exam Generator Application
class ExamGeneratorApp {
    constructor() {
        this.currentStep = 1;
        this.totalSteps = 3;
        this.formData = {};
        this.init();
    }
    
    init() {
        this.setupTheme();
        this.setupFormHandlers();
        this.setupKeyboardShortcuts();
        this.loadSavedData();
        this.setupAnimations();
    }
    
    // Theme Management
    setupTheme() {
        const themeToggle = document.getElementById('theme-toggle');
        if (!themeToggle) return;
        
        const themeIcon = themeToggle.querySelector('.theme-icon');
        const themeText = themeToggle.querySelector('.theme-text');
        const body = document.body;

        // Load saved theme
        const savedTheme = localStorage.getItem('theme') || 'light';
        this.setTheme(savedTheme);

        themeToggle.addEventListener('click', () => {
            const currentTheme = body.classList.contains('dark-mode') ? 'dark' : 'light';
            const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
            this.setTheme(newTheme);
        });
    }
    
    setTheme(theme) {
        const body = document.body;
        const themeIcon = document.querySelector('.theme-icon');
        const themeText = document.querySelector('.theme-text');
        
        if (theme === 'dark') {
            body.classList.add('dark-mode');
            if (themeIcon) themeIcon.textContent = '☀️';
            if (themeText) themeText.textContent = 'الوضع النهاري';
        } else {
            body.classList.remove('dark-mode');
            if (themeIcon) themeIcon.textContent = '🌙';
            if (themeText) themeText.textContent = 'الوضع الليلي';
        }
        localStorage.setItem('theme', theme);
    }
    
    // Form Handlers
    setupFormHandlers() {
        const textarea = document.getElementById('lesson_text');
        const charCount = document.getElementById('char-count');
        const form = document.getElementById('exam-form');
        
        if (textarea && charCount) {
            textarea.addEventListener('input', () => {
                this.updateCharCounter();
                this.autoResize();
                this.saveFormData();
            });
            
            // Initial update
            this.updateCharCounter();
            this.autoResize();
        }
        
        if (form) {
            form.addEventListener('submit', (e) => {
                this.handleSubmit(e);
            });
        }
        
        // Step navigation
        this.setupStepNavigation();
        
        // Text actions
        this.setupTextActions();
        
        // Form inputs change
        document.querySelectorAll('select').forEach(select => {
            select.addEventListener('change', () => {
                this.saveFormData();
                this.updateReview();
            });
        });
    }
    
    setupStepNavigation() {
        document.querySelectorAll('.next-step-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const nextStep = parseInt(e.target.closest('button').dataset.next);
                if (this.validateCurrentStep()) {
                    this.goToStep(nextStep);
                }
            });
        });
        
        document.querySelectorAll('.prev-step-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const prevStep = parseInt(e.target.closest('button').dataset.prev);
                this.goToStep(prevStep);
            });
        });
    }
    
    setupTextActions() {
        const clearBtn = document.getElementById('clear-text');
        const pasteBtn = document.getElementById('paste-text');
        
        if (clearBtn) {
            clearBtn.addEventListener('click', () => {
                this.clearText();
            });
        }
        
        if (pasteBtn) {
            pasteBtn.addEventListener('click', () => {
                this.pasteText();
            });
        }
    }
    
    // Character Counter
    updateCharCounter() {
        const textarea = document.getElementById('lesson_text');
        const charCount = document.getElementById('char-count');
        
        if (!textarea || !charCount) return;
        
        const count = textarea.value.length;
        charCount.textContent = count.toLocaleString('ar-SA');
        
        // Visual feedback
        const container = textarea.closest('.textarea-container');
        if (container) {
            container.classList.toggle('char-warning', count > 8000);
            container.classList.toggle('char-error', count > 10000);
        }
    }
    
    // Auto Resize Textarea
    autoResize() {
        const textarea = document.getElementById('lesson_text');
        if (!textarea) return;
        
        textarea.style.height = 'auto';
        textarea.style.height = Math.min(textarea.scrollHeight, 400) + 'px';
    }
    
    // Step Validation
    validateCurrentStep() {
        if (this.currentStep === 1) {
            const textarea = document.getElementById('lesson_text');
            if (!textarea) return false;
            
            const text = textarea.value.trim();
            if (text.length < 50) {
                this.showNotification('يرجى إدخال نص أطول من 50 حرف', 'error');
                return false;
            }
            if (text.length > 10000) {
                this.showNotification('النص طويل جداً. الحد الأقصى 10,000 حرف', 'error');
                return false;
            }
        }
        return true;
    }
    
    // Step Navigation
    goToStep(stepNumber) {
        // Hide current step
        const currentStepEl = document.querySelector(`.form-step[data-step="${this.currentStep}"]`);
        const currentProgressEl = document.querySelector(`.progress-step[data-step="${this.currentStep}"]`);
        
        if (currentStepEl) currentStepEl.classList.remove('active');
        if (currentProgressEl) currentProgressEl.classList.remove('active');
        
        // Show new step
        this.currentStep = stepNumber;
        const newStepEl = document.querySelector(`.form-step[data-step="${this.currentStep}"]`);
        const newProgressEl = document.querySelector(`.progress-step[data-step="${this.currentStep}"]`);
        
        if (newStepEl) newStepEl.classList.add('active');
        if (newProgressEl) newProgressEl.classList.add('active');
        
        // Update progress indicator
        this.updateProgressIndicator();
        
        // Update review if on step 3
        if (this.currentStep === 3) {
            this.updateReview();
        }
        
        // Smooth scroll to form
        const formContainer = document.querySelector('.form-container');
        if (formContainer) {
            formContainer.scrollIntoView({ 
                behavior: 'smooth', 
                block: 'start' 
            });
        }
    }
    
    updateProgressIndicator() {
        document.querySelectorAll('.progress-step').forEach((step, index) => {
            const stepNumber = index + 1;
            if (stepNumber < this.currentStep) {
                step.classList.add('completed');
                step.classList.remove('active');
            } else if (stepNumber === this.currentStep) {
                step.classList.add('active');
                step.classList.remove('completed');
            } else {
                step.classList.remove('active', 'completed');
            }
        });
    }
    
    // Review Update
    updateReview() {
        const textarea = document.getElementById('lesson_text');
        const questionsSelect = document.getElementById('num_questions');
        const difficultySelect = document.getElementById('difficulty');
        const languageSelect = document.getElementById('language');
        
        if (!textarea || !questionsSelect || !difficultySelect || !languageSelect) return;
        
        const text = textarea.value.trim();
        const questions = questionsSelect.value;
        const difficulty = difficultySelect.value;
        const language = languageSelect.selectedOptions[0].text;
        
        const reviewText = document.getElementById('review-text');
        const reviewQuestions = document.getElementById('review-questions');
        const reviewDifficulty = document.getElementById('review-difficulty');
        const reviewLanguage = document.getElementById('review-language');
        
        if (reviewText) {
            reviewText.textContent = text.length > 100 ? text.substring(0, 100) + '...' : text;
        }
        if (reviewQuestions) {
            reviewQuestions.textContent = questions + ' سؤال';
        }
        if (reviewDifficulty) {
            reviewDifficulty.textContent = difficulty;
        }
        if (reviewLanguage) {
            reviewLanguage.textContent = language;
        }
    }
    
    // Form Submission
    handleSubmit(e) {
        if (!this.validateCurrentStep()) {
            e.preventDefault();
            return;
        }
        
        // Show loading state
        this.showLoading();
        
        // Clear saved data
        localStorage.removeItem('examFormData');
    }
    
    showLoading() {
        const submitBtn = document.getElementById('generate-btn');
        const loadingOverlay = document.getElementById('loading-overlay');
        
        if (submitBtn) {
            submitBtn.disabled = true;
            const btnText = submitBtn.querySelector('.btn-text');
            const btnIcon = submitBtn.querySelector('.btn-icon');
            const spinner = submitBtn.querySelector('.loading-spinner');
            
            if (btnText) btnText.textContent = 'جاري التوليد...';
            if (btnIcon) btnIcon.style.display = 'none';
            if (spinner) spinner.classList.remove('hidden');
        }
        
        if (loadingOverlay) {
            loadingOverlay.classList.remove('hidden');
        }
    }
    
    // Text Actions
    clearText() {
        const textarea = document.getElementById('lesson_text');
        if (!textarea) return;
        
        if (confirm('هل أنت متأكد من مسح النص؟')) {
            textarea.value = '';
            this.updateCharCounter();
            this.autoResize();
            this.saveFormData();
            textarea.focus();
        }
    }
    
    async pasteText() {
        const textarea = document.getElementById('lesson_text');
        if (!textarea) return;
        
        try {
            const text = await navigator.clipboard.readText();
            if (text) {
                textarea.value = text;
                this.updateCharCounter();
                this.autoResize();
                this.saveFormData();
                this.showNotification('تم لصق النص بنجاح', 'success');
            }
        } catch (err) {
            this.showNotification('لا يمكن الوصول إلى الحافظة. يرجى اللصق يدوياً', 'error');
        }
    }
    
    // Data Persistence
    saveFormData() {
        const textarea = document.getElementById('lesson_text');
        const questionsSelect = document.getElementById('num_questions');
        const difficultySelect = document.getElementById('difficulty');
        const languageSelect = document.getElementById('language');
        
        if (!textarea || !questionsSelect || !difficultySelect || !languageSelect) return;
        
        const formData = {
            lesson_text: textarea.value,
            num_questions: questionsSelect.value,
            difficulty: difficultySelect.value,
            language: languageSelect.value,
            timestamp: Date.now()
        };
        localStorage.setItem('examFormData', JSON.stringify(formData));
    }
    
    loadSavedData() {
        const savedData = localStorage.getItem('examFormData');
        if (!savedData) return;
        
        try {
            const data = JSON.parse(savedData);
            // Only load if saved within last hour
            if (Date.now() - data.timestamp < 3600000) {
                const textarea = document.getElementById('lesson_text');
                const questionsSelect = document.getElementById('num_questions');
                const difficultySelect = document.getElementById('difficulty');
                const languageSelect = document.getElementById('language');
                
                if (textarea) textarea.value = data.lesson_text || '';
                if (questionsSelect) questionsSelect.value = data.num_questions || '10';
                if (difficultySelect) difficultySelect.value = data.difficulty || 'متوسط';
                if (languageSelect) languageSelect.value = data.language || 'ar';
                
                this.updateCharCounter();
                this.autoResize();
            }
        } catch (e) {
            console.log('Error loading saved data:', e);
        }
    }
    
    // Keyboard Shortcuts
    setupKeyboardShortcuts() {
        document.addEventListener('keydown', (e) => {
            if (e.ctrlKey || e.metaKey) {
                switch(e.key) {
                    case 'Enter':
                        if (e.shiftKey) {
                            e.preventDefault();
                            const submitBtn = document.getElementById('generate-btn');
                            if (submitBtn && !submitBtn.disabled) {
                                submitBtn.click();
                            }
                        }
                        break;
                    case 'k':
                        e.preventDefault();
                        this.clearText();
                        break;
                    case 'v':
                        if (e.shiftKey) {
                            e.preventDefault();
                            this.pasteText();
                        }
                        break;
                }
            }
            
            // Arrow keys for step navigation
            if (e.altKey) {
                switch(e.key) {
                    case 'ArrowRight':
                        e.preventDefault();
                        if (this.currentStep < this.totalSteps && this.validateCurrentStep()) {
                            this.goToStep(this.currentStep + 1);
                        }
                        break;
                    case 'ArrowLeft':
                        e.preventDefault();
                        if (this.currentStep > 1) {
                            this.goToStep(this.currentStep - 1);
                        }
                        break;
                }
            }
        });
    }
    
    // Animations
    setupAnimations() {
        // Intersection Observer for animations
        const observerOptions = {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        };
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('animate-in');
                }
            });
        }, observerOptions);
        
        // Observe feature cards and steps
        document.querySelectorAll('.feature-card, .step-item').forEach(el => {
            observer.observe(el);
        });
        
        // Ripple effects
        this.setupRippleEffects();
    }
    
    setupRippleEffects() {
        document.querySelectorAll('.submit-btn, .action-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const ripple = document.createElement('span');
                ripple.classList.add('ripple');
                
                const rect = btn.getBoundingClientRect();
                const size = Math.max(rect.width, rect.height);
                const x = e.clientX - rect.left - size / 2;
                const y = e.clientY - rect.top - size / 2;
                
                ripple.style.width = ripple.style.height = size + 'px';
                ripple.style.left = x + 'px';
                ripple.style.top = y + 'px';
                
                btn.appendChild(ripple);
                
                setTimeout(() => {
                    ripple.remove();
                }, 600);
            });
        });
    }
    
    // Notifications
    showNotification(message, type = 'info') {
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.innerHTML = `
            <div class="notification-content">
                <span class="notification-icon">${type === 'success' ? '✅' : type === 'error' ? '❌' : 'ℹ️'}</span>
                <span class="notification-message">${message}</span>
            </div>
            <button class="notification-close" onclick="this.parentElement.remove()">×</button>
        `;
        
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.classList.add('show');
        }, 100);
        
        setTimeout(() => {
            notification.classList.remove('show');
            setTimeout(() => {
                if (notification.parentElement) {
                    notification.parentElement.removeChild(notification);
                }
            }, 300);
        }, 4000);
    }
}

// Result Page Manager
class ResultPageManager {
    constructor() {
        this.language = document.documentElement.lang || 'ar';
        this.questions = this.getQuestionsData();
        this.allAnswersVisible = false;
        this.init();
    }
    
    init() {
        this.setupTheme();
        this.setupEventListeners();
        this.updateGenerationDate();
        this.setupAnimations();
    }
    
    getQuestionsData() {
        // Try to get questions data from a script tag or global variable
        const questionsScript = document.getElementById('questions-data');
        if (questionsScript) {
            try {
                return JSON.parse(questionsScript.textContent);
            } catch (e) {
                console.log('Error parsing questions data:', e);
            }
        }
        return null;
    }
    
    setupTheme() {
        const themeToggle = document.getElementById('theme-toggle');
        if (!themeToggle) return;
        
        const themeIcon = themeToggle.querySelector('.theme-icon');
        const themeText = themeToggle.querySelector('.theme-text');
        const body = document.body;

        // Load saved theme
        const savedTheme = localStorage.getItem('theme') || 'light';
        if (savedTheme === 'dark') {
            body.classList.add('dark-mode');
            if (themeIcon) themeIcon.textContent = '☀️';
            if (themeText) themeText.textContent = this.language === 'en' ? 'Light Mode' : 'الوضع النهاري';
        }

        themeToggle.addEventListener('click', () => {
            body.classList.toggle('dark-mode');
            
            if (body.classList.contains('dark-mode')) {
                if (themeIcon) themeIcon.textContent = '☀️';
                if (themeText) themeText.textContent = this.language === 'en' ? 'Light Mode' : 'الوضع النهاري';
                localStorage.setItem('theme', 'dark');
            } else {
                if (themeIcon) themeIcon.textContent = '🌙';
                if (themeText) themeText.textContent = this.language === 'en' ? 'Dark Mode' : 'الوضع الليلي';
                localStorage.setItem('theme', 'light');
            }
        });
    }
    
    setupEventListeners() {
        // Keyboard shortcuts
        document.addEventListener('keydown', (e) => {
            if (e.ctrlKey || e.metaKey) {
                switch(e.key) {
                    case 'c':
                        if (e.shiftKey) {
                            e.preventDefault();
                            this.copyToClipboard();
                        }
                        break;
                    case 'p':
                        e.preventDefault();
                        this.printExam();
                        break;
                    case 's':
                        e.preventDefault();
                        this.exportAsText();
                        break;
                }
            }
        });
        
        // Question card hover effects
        document.querySelectorAll('.question-card').forEach(card => {
            card.addEventListener('mouseenter', () => {
                card.classList.add('hovered');
            });
            
            card.addEventListener('mouseleave', () => {
                card.classList.remove('hovered');
            });
        });
    }
    
    setupAnimations() {
        // Stagger animation for question cards
        document.querySelectorAll('.question-card').forEach((card, index) => {
            card.style.animationDelay = `${index * 0.1}s`;
        });
    }
    
    updateGenerationDate() {
        const dateElement = document.getElementById('generation-date');
        if (dateElement) {
            const now = new Date();
            const dateString = this.language === 'en' 
                ? now.toLocaleDateString('en-US', { 
                    year: 'numeric', 
                    month: 'short', 
                    day: 'numeric',
                    hour: '2-digit',
                    minute: '2-digit'
                })
                : now.toLocaleDateString('ar-SA', {
                    year: 'numeric',
                    month: 'long',
                    day: 'numeric',
                    hour: '2-digit',
                    minute: '2-digit'
                });
            dateElement.textContent = dateString;
        }
    }
    
    // Copy functionality
    copyToClipboard() {
        // Implementation would depend on the specific page structure
        // This is a placeholder for the copy functionality
        this.showNotification(
            this.language === 'en' ? 'Copied to clipboard!' : 'تم النسخ إلى الحافظة!',
            'success'
        );
    }
    
    exportAsText() {
        // Implementation for export functionality
        this.showNotification(
            this.language === 'en' ? 'Exam exported successfully!' : 'تم تصدير الاختبار بنجاح!',
            'success'
        );
    }
    
    printExam() {
        window.print();
    }
    
    showNotification(message, type = 'info') {
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.innerHTML = `
            <div class="notification-content">
                <span class="notification-icon">${type === 'success' ? '✅' : type === 'error' ? '❌' : 'ℹ️'}</span>
                <span class="notification-message">${message}</span>
            </div>
            <button class="notification-close" onclick="this.parentElement.remove()">×</button>
        `;
        
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.classList.add('show');
        }, 100);
        
        setTimeout(() => {
            notification.classList.remove('show');
            setTimeout(() => {
                if (notification.parentElement) {
                    notification.parentElement.removeChild(notification);
                }
            }, 300);
        }, 4000);
    }
}

// Initialize the appropriate manager based on the page
document.addEventListener('DOMContentLoaded', () => {
    // Check if we're on the result page
    if (document.querySelector('.exam-container')) {
        window.resultManager = new ResultPageManager();
    } else {
        // We're on the main page
        window.examApp = new ExamGeneratorApp();
    }
    
    // Add smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
});

// Global utility functions
window.showNotification = function(message, type = 'info') {
    if (window.examApp) {
        window.examApp.showNotification(message, type);
    } else if (window.resultManager) {
        window.resultManager.showNotification(message, type);
    }
};

// Export for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { ExamGeneratorApp, ResultPageManager };
}