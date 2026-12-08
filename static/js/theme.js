(function () {
    const storageKey = 'library-theme';
    const root = document.documentElement;

    function applyTheme(theme) {
        root.setAttribute('data-theme', theme);

        document.querySelectorAll('[data-theme-toggle]').forEach((button) => {
            const icon = button.querySelector('[data-theme-icon]');
            const label = button.querySelector('[data-theme-label]');
            const isDark = theme === 'dark';

            if (icon) {
                icon.className = isDark ? 'bi bi-sun' : 'bi bi-moon-stars';
            }

            if (label) {
                label.textContent = isDark ? 'تم روشن' : 'تم تاریک';
            }

            button.setAttribute(
                'aria-label',
                isDark ? 'فعال کردن تم روشن' : 'فعال کردن تم تاریک'
            );
        });
    }

    function toggleTheme() {
        const nextTheme = root.getAttribute('data-theme') === 'dark'
            ? 'light'
            : 'dark';

        localStorage.setItem(storageKey, nextTheme);
        applyTheme(nextTheme);
    }

    document.addEventListener('DOMContentLoaded', function () {
        const savedTheme = localStorage.getItem(storageKey) || 'light';
        applyTheme(savedTheme);

        document.querySelectorAll('[data-theme-toggle]').forEach((button) => {
            button.addEventListener('click', toggleTheme);
        });
    });
})();
