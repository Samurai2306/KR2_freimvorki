document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('.toggle-btn').forEach(function (btn) {
        btn.addEventListener('click', function () {
            var el = document.getElementById(btn.getAttribute('data-target'));
            if (!el) return;
            el.hidden = !el.hidden;
            btn.textContent = el.hidden ? 'Подробнее' : 'Скрыть';
        });
    });
});
