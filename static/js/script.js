document.addEventListener('DOMContentLoaded', () => {
    // --- Edit mode toggle ---
    document.querySelectorAll('.edit-btn').forEach((btn) => {
        btn.addEventListener('click', () => {
            const item = btn.closest('.task-item');
            item.querySelector('.view-mode').style.display = 'none';
            item.querySelector('.edit-form').style.display = 'flex';
            item.querySelector('.task-actions').style.display = 'none';
            item.querySelector('.edit-form input').focus();
        });
    });

    // --- Instant complete-toggle (no full page reload) ---
    document.querySelectorAll('.toggle-form').forEach((form) => {
        form.addEventListener('submit', async (e) => {
            e.preventDefault();
            const item = form.closest('.task-item');
            item.classList.toggle('completed');

            try {
                const res = await fetch(form.action, {
                    method: 'POST',
                    headers: { 'X-Requested-With': 'XMLHttpRequest' },
                });
                if (res.ok) {
                    updatePendingCount();
                }
            } catch (err) {
                // If the request fails, revert the optimistic UI change
                item.classList.toggle('completed');
            }
        });
    });

    // --- Animate out before delete actually submits ---
    document.querySelectorAll('.delete-btn').forEach((btn) => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            const form = btn.closest('form');
            const item = btn.closest('.task-item');
            item.classList.add('removing');
            setTimeout(() => form.submit(), 220);
        });
    });

    function updatePendingCount() {
        const pending = document.querySelectorAll('.task-item:not(.completed)').length;
        const el = document.getElementById('pending-count');
        if (el) el.textContent = pending;
    }
});