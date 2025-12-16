// Dark Mode Toggle
function toggleTheme() {
    document.body.classList.toggle('dark-mode');
    const isDark = document.body.classList.contains('dark-mode');
    localStorage.setItem('darkMode', isDark);
    
    // Update charts if they exist
    if (typeof updateChartTheme === 'function') {
        updateChartTheme();
    }
}

// Load theme preference on page load
document.addEventListener('DOMContentLoaded', function() {
    const darkMode = localStorage.getItem('darkMode') === 'true';
    if (darkMode) {
        document.body.classList.add('dark-mode');
    }
});

// Popup Notification System
function showPopup(message, type = 'success') {
    // Remove existing popup if any
    const existingPopup = document.querySelector('.popup');
    if (existingPopup) {
        existingPopup.remove();
    }

    // Create new popup
    const popup = document.createElement('div');
    popup.className = `popup ${type} show`;
    popup.textContent = message;
    document.body.appendChild(popup);

    // Auto-hide after 3 seconds
    setTimeout(() => {
        popup.classList.remove('show');
        setTimeout(() => popup.remove(), 300);
    }, 3000);
}

// Form validation
function validatePredictionForm() {
    const age = document.getElementById('age').value;
    const bmi = document.getElementById('bmi').value;
    const bp = document.getElementById('blood_pressure').value;
    const sugar = document.getElementById('sugar_level').value;
    const cholesterol = document.getElementById('cholesterol').value;

    if (!age || !bmi || !bp || !sugar || !cholesterol) {
        showPopup('Please fill in all fields', 'error');
        return false;
    }

    if (age < 1 || age > 120) {
        showPopup('Age must be between 1 and 120', 'error');
        return false;
    }

    if (bmi < 10 || bmi > 60) {
        showPopup('BMI must be between 10 and 60', 'error');
        return false;
    }

    if (bp < 60 || bp > 200) {
        showPopup('Blood pressure must be between 60 and 200', 'error');
        return false;
    }

    if (sugar < 40 || sugar > 400) {
        showPopup('Sugar level must be between 40 and 400', 'error');
        return false;
    }

    if (cholesterol < 100 || cholesterol > 400) {
        showPopup('Cholesterol must be between 100 and 400', 'error');
        return false;
    }

    return true;
}

// Add form validation to prediction form
document.addEventListener('DOMContentLoaded', function() {
    const predictionForm = document.querySelector('.prediction-form');
    if (predictionForm) {
        predictionForm.addEventListener('submit', function(e) {
            if (!validatePredictionForm()) {
                e.preventDefault();
            }
        });
    }
});

// Smooth scroll for navigation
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

// Progress bar animation on result page
document.addEventListener('DOMContentLoaded', function() {
    const progressFill = document.querySelector('.progress-fill');
    if (progressFill) {
        const targetWidth = progressFill.style.width;
        progressFill.style.width = '0%';
        setTimeout(() => {
            progressFill.style.width = targetWidth;
        }, 100);
    }
});

// Input focus effects
document.querySelectorAll('input').forEach(input => {
    input.addEventListener('focus', function() {
        this.parentElement.classList.add('focused');
    });
    
    input.addEventListener('blur', function() {
        this.parentElement.classList.remove('focused');
    });
});

// Number input increment/decrement
document.querySelectorAll('input[type="number"]').forEach(input => {
    input.addEventListener('wheel', function(e) {
        e.preventDefault();
    });
});

// Auto-hide alerts
document.addEventListener('DOMContentLoaded', function() {
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            alert.style.transform = 'translateY(-20px)';
            setTimeout(() => alert.remove(), 300);
        }, 5000);
    });
});

// Loading state for buttons
document.querySelectorAll('form').forEach(form => {
    form.addEventListener('submit', function(e) {
        const submitBtn = this.querySelector('button[type="submit"]');
        if (submitBtn) {
            submitBtn.disabled = true;
            submitBtn.innerHTML = '<span>Processing...</span>';
        }
    });
});

// Logout confirmation
const logoutButtons = document.querySelectorAll('a[href*="logout"]');
logoutButtons.forEach(button => {
    button.addEventListener('click', function(e) {
        if (!confirm('Are you sure you want to logout?')) {
            e.preventDefault();
        }
    });
});

// BMI Calculator Helper
function calculateBMI(weight, height) {
    return (weight / ((height / 100) ** 2)).toFixed(1);
}

// Add tooltips to form fields
document.addEventListener('DOMContentLoaded', function() {
    const tooltips = {
        age: 'Enter patient age in years',
        bmi: 'Body Mass Index: weight(kg) / height(m)²',
        blood_pressure: 'Systolic blood pressure in mmHg',
        sugar_level: 'Fasting blood glucose level in mg/dL',
        cholesterol: 'Total cholesterol level in mg/dL'
    };

    Object.keys(tooltips).forEach(key => {
        const input = document.getElementById(key);
        if (input) {
            input.setAttribute('title', tooltips[key]);
        }
    });
});

// Console welcome message
console.log('%c HealthPredict AI ', 'background: #3b82f6; color: white; font-size: 20px; padding: 10px;');
console.log('%c Disease Prediction System ', 'background: #10b981; color: white; font-size: 14px; padding: 5px;');
console.log('Built with Flask, SQLite, and Machine Learning');