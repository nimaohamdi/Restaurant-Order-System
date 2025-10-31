document.addEventListener('DOMContentLoaded', () => {
    const addButtons = document.querySelectorAll('.add-order');
    addButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const li = btn.parentElement;
            const id = li.getAttribute('data-id');
            const qty = li.querySelector('.quantity').value;
            console.log(`Add to order: ${id}, quantity: ${qty}`);
        });
    });
});
