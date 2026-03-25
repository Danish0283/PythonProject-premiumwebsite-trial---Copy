// ============================================
// CHIARO - Premium Restaurant Website JavaScript
// ============================================

document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

function initializeApp() {
    // Initialize features
    setupMenuFilters();
    setupGalleryModal();
    setupFormValidation();
    setupScrollAnimations();
    setupMenuSearch();
}

// ============================================
// MENU FILTERING
// ============================================

function setupMenuFilters() {
    const filterButtons = document.querySelectorAll('[data-filter]');

    filterButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            e.preventDefault();

            const category = this.getAttribute('data-filter');
            const url = new URL(window.location);
            url.searchParams.set('category', category);
            window.location = url.toString();
        });
    });
}

// ============================================
// GALLERY MODAL
// ============================================

function setupGalleryModal() {
    const galleryItems = document.querySelectorAll('.gallery-item');

    galleryItems.forEach((item, index) => {
        item.addEventListener('click', function() {
            openGalleryModal(index);
        });
    });

    // Close modal on escape
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape') {
            closeGalleryModal();
        }
    });
}

function openGalleryModal(index) {
    const items = document.querySelectorAll('.gallery-item img');

    if (items[index]) {
        const modal = createModal(items[index].src);
        document.body.appendChild(modal);

        setTimeout(() => {
            modal.classList.add('active');
        }, 10);
    }
}

function closeGalleryModal() {
    const modal = document.querySelector('.gallery-modal.active');
    if (modal) {
        modal.classList.remove('active');
        setTimeout(() => {
            modal.remove();
        }, 300);
    }
}

function createModal(imageSrc) {
    const modal = document.createElement('div');
    modal.className = 'gallery-modal';
    modal.innerHTML = `
        <div class="gallery-modal-content">
            <span class="gallery-modal-close">&times;</span>
            <img src="${imageSrc}" alt="Gallery Image">
        </div>
    `;

    modal.querySelector('.gallery-modal-close').addEventListener('click', closeGalleryModal);
    modal.addEventListener('click', function(e) {
        if (e.target === this) {
            closeGalleryModal();
        }
    });

    return modal;
}

// ============================================
// FORM VALIDATION
// ============================================

function setupFormValidation() {
    const forms = document.querySelectorAll('form');

    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            if (!validateForm(this)) {
                e.preventDefault();
            }
        });
    });
}

function validateForm(form) {
    let isValid = true;
    const inputs = form.querySelectorAll('input[required], textarea[required], select[required]');

    inputs.forEach(input => {
        if (!validateField(input)) {
            isValid = false;
        }
    });

    return isValid;
}

function validateField(field) {
    const value = field.value.trim();
    let isValid = true;

    // Remove previous error message
    const errorMsg = field.parentElement.querySelector('.error-message');
    if (errorMsg) {
        errorMsg.remove();
    }

    // Validate based on field type
    if (!value) {
        showFieldError(field, 'This field is required');
        isValid = false;
    } else if (field.type === 'email' && !isValidEmail(value)) {
        showFieldError(field, 'Please enter a valid email address');
        isValid = false;
    } else if (field.type === 'tel' && !isValidPhone(value)) {
        showFieldError(field, 'Please enter a valid phone number');
        isValid = false;
    } else if (field.type === 'number' && isNaN(value)) {
        showFieldError(field, 'Please enter a valid number');
        isValid = false;
    }

    return isValid;
}

function showFieldError(field, message) {
    field.classList.add('is-invalid');
    const errorMsg = document.createElement('small');
    errorMsg.className = 'error-message';
    errorMsg.textContent = message;
    field.parentElement.appendChild(errorMsg);
}

function isValidEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

function isValidPhone(phone) {
    const re = /^[\d\s\-\+\(\)]{10,}$/;
    return re.test(phone);
}

// ============================================
// SCROLL ANIMATIONS
// ============================================

function setupScrollAnimations() {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    // Observe all cards and menu items
    const elements = document.querySelectorAll('.card, .menu-card, .gallery-item, .about-container');
    elements.forEach(el => observer.observe(el));
}

// ============================================
// MENU SEARCH
// ============================================

function setupMenuSearch() {
    const searchInput = document.getElementById('menu-search');
    if (!searchInput) return;

    let debounceTimer;
    searchInput.addEventListener('input', function(e) {
        clearTimeout(debounceTimer);

        const query = e.target.value.trim();
        const resultsContainer = document.getElementById('search-results');

        if (!resultsContainer) return;

        if (query.length < 2) {
            resultsContainer.innerHTML = '';
            return;
        }

        debounceTimer = setTimeout(() => {
            searchMenu(query, resultsContainer);
        }, 300);
    });
}

function searchMenu(query, resultsContainer) {
    fetch(`/api/search?q=${encodeURIComponent(query)}`)
        .then(response => response.json())
        .then(data => {
            if (data.length === 0) {
                resultsContainer.innerHTML = '<p class="no-results">No items found</p>';
                return;
            }

            const html = data.map(item => `
                <div class="search-result">
                    <img src="${item.image}" alt="${item.name}" class="search-result-image">
                    <div class="search-result-info">
                        <h4>${item.name}</h4>
                        <p class="search-result-category">${item.category}</p>
                        <p class="search-result-price">₹${item.price}</p>
                    </div>
                </div>
            `).join('');

            resultsContainer.innerHTML = html;
        })
        .catch(error => console.error('Search error:', error));
}

// ============================================
// LAZY LOADING IMAGES
// ============================================

function setupLazyLoading() {
    const images = document.querySelectorAll('img[data-src]');

    if ('IntersectionObserver' in window) {
        const imageObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.src = img.dataset.src;
                    img.removeAttribute('data-src');
                    imageObserver.unobserve(img);
                }
            });
        });

        images.forEach(img => imageObserver.observe(img));
    } else {
        // Fallback for older browsers
        images.forEach(img => {
            img.src = img.dataset.src;
            img.removeAttribute('data-src');
        });
    }
}

// ============================================
// SMOOTH SCROLL
// ============================================

document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        const href = this.getAttribute('href');
        if (href !== '#') {
            e.preventDefault();
            const target = document.querySelector(href);
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        }
    });
});

// ============================================
// UTILITY FUNCTIONS
// ============================================

function showNotification(message, type = 'success') {
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    document.body.appendChild(notification);

    setTimeout(() => {
        notification.classList.add('show');
    }, 10);

    setTimeout(() => {
        notification.classList.remove('show');
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

function formatCurrency(value) {
    return new Intl.NumberFormat('en-IN', {
        style: 'currency',
        currency: 'INR'
    }).format(value);
}

