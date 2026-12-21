/**
 * TEMPTATION Restaurant - Main Interactive Script
 */

document.addEventListener('DOMContentLoaded', function () {
    // 1. Navbar Sticky & Scroll Effect
    const navbar = document.querySelector('.navbar-temptation');
    window.addEventListener('scroll', function () {
        if (window.scrollY > 50) {
            navbar?.classList.add('scrolled');
        } else {
            navbar?.classList.remove('scrolled');
        }
    });

    // 2. Auto-dismiss Bootstrap Alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert-dismissible');
    alerts.forEach(function (alert) {
        setTimeout(function () {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });

    // 3. Gallery Lightbox Preview Modal
    const lightboxModal = document.getElementById('galleryLightboxModal');
    if (lightboxModal) {
        lightboxModal.addEventListener('show.bs.modal', function (event) {
            const triggerEl = event.relatedTarget;
            const imgSrc = triggerEl.getAttribute('data-img-src');
            const imgTitle = triggerEl.getAttribute('data-img-title');
            const imgCategory = triggerEl.getAttribute('data-img-category');

            const modalImage = lightboxModal.querySelector('#lightboxImage');
            const modalTitle = lightboxModal.querySelector('#lightboxTitle');
            const modalCategory = lightboxModal.querySelector('#lightboxCategory');

            if (modalImage) modalImage.src = imgSrc;
            if (modalTitle) modalTitle.textContent = imgTitle;
            if (modalCategory) modalCategory.textContent = imgCategory;
        });
    }

    // 4. Smooth scrolling for hash anchors
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const targetId = this.getAttribute('href');
            if (targetId && targetId !== '#') {
                const targetElement = document.querySelector(targetId);
                if (targetElement) {
                    e.preventDefault();
                    targetElement.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            }
        });
    });

    // 5. Client-side numeric & phone input sanitization
    document.querySelectorAll('input[type="tel"]').forEach(input => {
        input.addEventListener('input', function () {
            this.value = this.value.replace(/[^0-9+\-\s]/g, '');
        });
    });

    document.querySelectorAll('input[inputmode="numeric"]:not([type="number"])').forEach(input => {
        input.addEventListener('input', function () {
            this.value = this.value.replace(/\D/g, '');
        });
    });
});
