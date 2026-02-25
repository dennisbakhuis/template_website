(function() {
    'use strict';

    function initContactFormValidation(formId) {
        var form = document.getElementById(formId);
        if (!form) return;

        var submitBtn = form.querySelector('button[type="submit"]');

        function isFormValid() {
            var htmlValid = form.checkValidity();
            var turnstileValid = true;

            var turnstileContainer = form.querySelector('#turnstile-widget-container');
            if (turnstileContainer) {
                var turnstileToken = form.querySelector('#turnstile-token');
                turnstileValid = turnstileToken && turnstileToken.value.trim() !== '';
            }

            return htmlValid && turnstileValid;
        }

        function updateButtonState() {
            if (submitBtn) {
                submitBtn.disabled = !isFormValid();
            }
        }

        if (!form.dataset.validationInit) {
            form.dataset.validationInit = 'true';

            form.addEventListener('input', updateButtonState);
            form.addEventListener('change', updateButtonState);
        }

        updateButtonState();
    }

    function init() {
        initContactFormValidation('contact-form');
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }

    var observer = new MutationObserver(function() {
        requestAnimationFrame(init);
    });

    observer.observe(document.body || document.documentElement, {
        childList: true,
        subtree: true
    });
})();
