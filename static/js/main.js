// ==================== GENERAL UTILITIES ====================

console.log('🚀 FastAPI system loaded!');

// Show toast feedback
function showToast(message, type = 'success') {
    const toastHTML = `
        <div class="toast align-items-center text-white bg-${type} border-0" role="alert">
            <div class="d-flex">
                <div class="toast-body">
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
            </div>
        </div>
    `;

    // Add toast to body
    const toastContainer = document.getElementById('toast-container') || createToastContainer();
    toastContainer.insertAdjacentHTML('beforeend', toastHTML);

    // Initialize and show
    const toastElement = toastContainer.lastElementChild;
    const toast = new bootstrap.Toast(toastElement, { delay: 3000 });
    toast.show();

    // Remove after closing
    toastElement.addEventListener('hidden.bs.toast', () => {
        toastElement.remove();
    });
}

function createToastContainer() {
    const container = document.createElement('div');
    container.id = 'toast-container';
    container.style.position = 'fixed';
    container.style.top = '20px';
    container.style.right = '20px';
    container.style.zIndex = '9999';
    document.body.appendChild(container);
    return container;
}

// Confirm action
function confirmAction(message) {
    return confirm(message);
}

// Format date
function formatDate(dateISO) {
    const date = new Date(dateISO);
    return date.toLocaleDateString('en-US', {
        day: '2-digit',
        month: '2-digit',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

// ==================== FORM VALIDATIONS ====================

// Validate email
function validateEmail(email) {
    const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return regex.test(email);
}

// Validate required field
function validateRequiredField(value) {
    return value.trim() !== '';
}

// Add visual validation feedback
function addValidationFeedback(input, valid, message) {
    input.classList.remove('is-valid', 'is-invalid');
    input.classList.add(valid ? 'is-valid' : 'is-invalid');

    // Remove previous feedback
    const previousFeedback = input.parentElement.querySelector('.invalid-feedback');
    if (previousFeedback) {
        previousFeedback.remove();
    }

    // Add new feedback if invalid
    if (!valid && message) {
        const feedbackDiv = document.createElement('div');
        feedbackDiv.className = 'invalid-feedback';
        feedbackDiv.textContent = message;
        input.parentElement.appendChild(feedbackDiv);
    }
}

// ==================== API INTERACTIONS ====================

// Make async request
async function makeRequest(url, options = {}) {
    try {
        const response = await fetch(url, {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            ...options
        });

        if (!response.ok) {
            throw new Error(`HTTP Error! Status: ${response.status}`);
        }

        return await response.json();
    } catch (error) {
        console.error('Request error:', error);
        showToast('Error communicating with server', 'danger');
        throw error;
    }
}

// ==================== VISUAL EFFECTS ====================

// Animate counter (growing number animation)
function animateCounter(element, finalValue, duration = 1000) {
    const initialValue = 0;
    const increment = finalValue / (duration / 16);
    let currentValue = initialValue;

    const timer = setInterval(() => {
        currentValue += increment;
        if (currentValue >= finalValue) {
            clearInterval(timer);
            element.textContent = Math.round(finalValue);
        } else {
            element.textContent = Math.round(currentValue);
        }
    }, 16);
}

// Smooth scroll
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

// ==================== INITIALIZATION ====================

document.addEventListener('DOMContentLoaded', () => {
    console.log('📄 DOM loaded');

    // Activate Bootstrap tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(el => new bootstrap.Tooltip(el));

    // Activate Bootstrap popovers
    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(el => new bootstrap.Popover(el));
});

// ==================== EXPORT GLOBAL FUNCTIONS ====================

window.FastAPIUtils = {
    showToast,
    confirmAction,
    formatDate,
    validateEmail,
    validateRequiredField,
    addValidationFeedback,
    makeRequest,
    animateCounter
};