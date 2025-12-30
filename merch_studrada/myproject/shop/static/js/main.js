// Логіка для вибору розмірів у картці товару
document.querySelectorAll('.size-btn').forEach(btn => {
    btn.addEventListener('click', function() {
        document.querySelector('.size-btn.active')?.classList.remove('active');
        this.classList.add('active');
    });
});

// Плавний перехід між сторінками (імітація для фронтенду)
function navigateTo(url) {
    document.body.style.opacity = '0';
    setTimeout(() => {
        window.location.href = url;
    }, 300);
}

// Подія для кнопки "Оформити"
const orderBtn = document.querySelector('.btn-blue');
if(orderBtn) {
    orderBtn.addEventListener('click', () => {
        alert('Замовлення прийнято! Дякуємо.');
    });
}


document.querySelectorAll('.size-item').forEach(item => {
    item.addEventListener('click', function() {
        document.querySelectorAll('.size-item').forEach(el => el.classList.remove('active'));
        this.classList.add('active');
    });
});

document.querySelectorAll('.color-dot').forEach(item => {
    item.addEventListener('click', function() {
        document.querySelectorAll('.color-dot').forEach(el => el.classList.remove('active'));
        this.classList.add('active');
    });
});