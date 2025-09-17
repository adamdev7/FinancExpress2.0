document.addEventListener('DOMContentLoaded', function() {
    const introAnimation = document.querySelector('.intro-animation');
    const logoText = document.querySelector('.logo-link span');

    if (!introAnimation) return;

    function playLogoAnimation() {
        introAnimation.style.display = 'flex';
        introAnimation.style.opacity = '1';
        introAnimation.classList.remove('fade-out');
        setTimeout(() => {
            introAnimation.classList.add('fade-out');
            setTimeout(() => {
                window.location.href = '/';
            }, 500);
        }, 2500);
    }

    // Initial animation on page load
    if (!sessionStorage.getItem('introPlayed')) {
        playLogoAnimation();
        sessionStorage.setItem('introPlayed', 'true');
    } else {
        introAnimation.style.display = 'none';
    }

    // Logo click animation
    if (logoText) {
        logoText.addEventListener('click', function(e) {
            e.preventDefault();
            playLogoAnimation();
            setTimeout(() => {
                window.location.href = '/';
            }, 2500);
        });
    }

    // Initialize AOS animation library
    AOS.init({
        duration: 800,
        easing: 'ease',
        once: true,
        offset: 100
    });

    // Navigation scroll effect
    const header = document.getElementById('main-header');
    window.addEventListener('scroll', function() {
        if (window.scrollY > 50) {
            header.classList.add('scrolled');
        } else {
            header.classList.remove('scrolled');
        }
    });

    // Check initial scroll position
    if (window.scrollY > 50) {
        header.classList.add('scrolled');
    }

    // Mobile menu toggle
    const mobileToggle = document.getElementById('mobile-toggle');
    const mobileMenu = document.getElementById('mobile-menu');

    if (mobileToggle && mobileMenu) {
        mobileToggle.addEventListener('click', function() {
            if (mobileMenu.classList.contains('hidden')) {
                mobileMenu.classList.remove('hidden');
                mobileToggle.innerHTML = '<span class="sr-only">Close main menu</span><i class="fas fa-times"></i>';
                document.body.style.overflow = 'hidden';
            } else {
                mobileMenu.classList.add('hidden');
                mobileToggle.innerHTML = '<span class="sr-only">Open main menu</span><i class="fas fa-bars"></i>';
                document.body.style.overflow = '';
            }
        });

        // Close mobile menu when clicking on a link
        const mobileLinks = mobileMenu.querySelectorAll('.mobile-link');
        mobileLinks.forEach(link => {
            link.addEventListener('click', function() {
                mobileMenu.classList.add('hidden');
                mobileToggle.innerHTML = '<span class="sr-only">Open main menu</span><i class="fas fa-bars"></i>';
                document.body.style.overflow = '';
            });
        });

        // Close mobile menu when clicking outside
        document.addEventListener('click', function(event) {
            if (!mobileMenu.contains(event.target) && !mobileToggle.contains(event.target) && !mobileMenu.classList.contains('hidden')) {
                mobileMenu.classList.add('hidden');
                mobileToggle.innerHTML = '<span class="sr-only">Open main menu</span><i class="fas fa-bars"></i>';
                document.body.style.overflow = '';
            }
        });
    }

    // Smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const href = this.getAttribute('href');

            if (href !== '#') {
                e.preventDefault();

                const targetElement = document.querySelector(href);
                if (targetElement) {
                    window.scrollTo({
                        top: targetElement.offsetTop - 80,
                        behavior: 'smooth'
                    });
                }
            }
        });
    });

    // Scroll down button in hero section
    const scrollDownBtn = document.querySelector('.scroll-down');
    if (scrollDownBtn) {
        scrollDownBtn.addEventListener('click', function() {
            const nextSection = document.querySelector('.hero').nextElementSibling;
            if (nextSection) {
                window.scrollTo({
                    top: nextSection.offsetTop - 80,
                    behavior: 'smooth'
                });
            }
        });
    }

    // FAQ accordion
    const faqItems = document.querySelectorAll('.faq-question');
    if (faqItems.length > 0) {
        faqItems.forEach(item => {
            item.addEventListener('click', function() {
                const content = this.nextElementSibling;
                const icon = this.querySelector('.faq-icon');

                if (content.classList.contains('active')) {
                    content.classList.remove('active');
                    icon.style.transform = 'rotate(0deg)';
                } else {
                    // Close other open FAQs
                    document.querySelectorAll('.faq-content.active').forEach(openContent => {
                        openContent.classList.remove('active');
                        openContent.previousElementSibling.querySelector('.faq-icon').style.transform = 'rotate(0deg)';
                    });

                    content.classList.add('active');
                    icon.style.transform = 'rotate(45deg)';
                }
            });
        });
    }

    // Contact form submission
    const contactForm = document.getElementById('contact-form');
    if (contactForm) {
        contactForm.addEventListener('submit', function(e) {
            e.preventDefault();

            // Get form data
            const formData = new FormData(this);
            const formObject = {};
            formData.forEach((value, key) => {
                formObject[key] = value;
            });

            // Reset errors
            document.querySelectorAll('.form-error').forEach(error => {
                error.textContent = '';
            });

            // Validate form
            let isValid = true;

            // Required fields validation
            const requiredFields = ['name', 'email', 'message'];

            requiredFields.forEach(field => {
                const input = document.getElementById(field);
                const errorEl = document.getElementById(`${field}-error`);

                if (!formObject[field] || formObject[field].trim() === '') {
                    isValid = false;
                    if (errorEl) {
                        errorEl.textContent = 'This field is required';
                    }
                }
            });

            // Email validation
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (formObject.email && !emailRegex.test(formObject.email)) {
                isValid = false;
                const emailError = document.getElementById('email-error');
                if (emailError) {
                    emailError.textContent = 'Please enter a valid email address';
                }
            }

            if (isValid) {
                // Show loading state
                const submitBtn = contactForm.querySelector('button[type="submit"]');
                const originalBtnText = submitBtn.textContent;
                submitBtn.textContent = 'Sending...';
                submitBtn.disabled = true;

                // Submit form data
                fetch('/api/contact', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify(formObject)
                })
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        // Show success message
                        showToast('Message Sent', 'Thank you for contacting us! We will get back to you shortly.', 'success');

                        // Reset form
                        contactForm.reset();
                    } else {
                        // Show error message
                        showToast('Error', data.message || 'There was a problem sending your message. Please try again.', 'error');
                    }
                })
                .catch(error => {
                    showToast('Error', 'There was a problem sending your message. Please try again.', 'error');
                    console.error('Error:', error);
                })
                .finally(() => {
                    // Reset button state
                    submitBtn.textContent = originalBtnText;
                    submitBtn.disabled = false;
                });
            }
        });
    }

    // Toast notification
    window.showToast = function(title, message, type = 'success') {
        const toastContainer = document.querySelector('.toast-container');

        if (!toastContainer) {
            const container = document.createElement('div');
            container.className = 'toast-container';
            document.body.appendChild(container);
        }

        const toast = document.createElement('div');
        toast.className = `toast toast-${type}`;
        toast.innerHTML = `
            <div class="toast-content">
                <div class="toast-title">${title}</div>
                <div class="toast-message">${message}</div>
            </div>
        `;

        document.querySelector('.toast-container').appendChild(toast);

        // Auto remove after 4 seconds
        setTimeout(() => {
            toast.style.opacity = '0';
            setTimeout(() => {
                toast.remove();
            }, 300);
        }, 4000);
    }

    // Animate elements on scroll
    const fadeElements = document.querySelectorAll('.fade-in');

    function checkFade() {
        fadeElements.forEach(element => {
            const elementTop = element.getBoundingClientRect().top;
            const elementBottom = element.getBoundingClientRect().bottom;

            if (elementTop < window.innerHeight - 100 && elementBottom > 0) {
                element.classList.add('active');
            }
        });
    }

    // Run on initial load
    checkFade();

    // Run on scroll
    window.addEventListener('scroll', checkFade);
});

// Function to toggle service details
function toggleService(element) {
    const serviceBlock = element.closest('.service-block');
    const isCurrentlyActive = serviceBlock.classList.contains('active');
    
    // Close all other service blocks
    const allServiceBlocks = document.querySelectorAll('.service-block');
    allServiceBlocks.forEach(block => {
        if (block !== serviceBlock) {
            block.classList.remove('active');
            // Also close any open steps within the closing service
            const openSteps = block.querySelectorAll('.step-accordion.step-active');
            openSteps.forEach(step => {
                step.classList.remove('step-active');
                const stepContent = step.querySelector('.step-content');
                const stepIcon = step.querySelector('.step-toggle-icon');
                if (stepContent) {
                    stepContent.style.maxHeight = '0';
                }
                if (stepIcon) {
                    stepIcon.style.transform = 'rotate(0deg)';
                }
            });
        }
    });
    
    // Toggle current service
    if (isCurrentlyActive) {
        serviceBlock.classList.remove('active');
    } else {
        serviceBlock.classList.add('active');
    }
}

// Function to toggle individual step accordion
function toggleStep(element) {
    const featureGroup = element.closest('.feature-group');
    const content = featureGroup.querySelector('.step-content');
    const icon = element.querySelector('.step-toggle-icon');
    const serviceBlock = featureGroup.closest('.service-block');
    
    // Check if current step is already active
    const isCurrentlyActive = featureGroup.classList.contains('step-active');
    
    // Close all other steps in the same service block
    const allSteps = serviceBlock.querySelectorAll('.step-accordion');
    allSteps.forEach(step => {
        const stepContent = step.querySelector('.step-content');
        const stepIcon = step.querySelector('.step-toggle-icon');
        
        if (step !== featureGroup) {
            step.classList.remove('step-active');
            if (stepIcon) {
                stepIcon.style.transform = 'rotate(0deg)';
            }
            if (stepContent) {
                stepContent.style.maxHeight = '0';
            }
        }
    });
    
    // Toggle current step
    if (isCurrentlyActive) {
        // Close current step
        featureGroup.classList.remove('step-active');
        icon.style.transform = 'rotate(0deg)';
        content.style.maxHeight = '0';
    } else {
        // Open current step
        featureGroup.classList.add('step-active');
        icon.style.transform = 'rotate(180deg)';
        // Calculate the actual height needed, with some extra space
        const actualHeight = content.scrollHeight + 20;
        content.style.maxHeight = actualHeight + 'px';
    }
}