document.addEventListener('DOMContentLoaded', function () {
    const mainImage = document.querySelector('.main-image-display img');
    const thumbnails = document.querySelectorAll('.gallery-thumb');

    thumbnails.forEach(thumb => {
        thumb.addEventListener('click', function () {
            // Cambia la fuente de la imagen principal a la fuente de la miniatura clicada
            mainImage.src = this.src;
        });
    });
});

document.addEventListener('DOMContentLoaded', function () {
    const toggleButton = document.querySelector('.menu-toggle');
    const nav = document.querySelector('.main-nav');

    if (toggleButton && nav) {
        toggleButton.addEventListener('click', () => {
            nav.classList.toggle('active');
            toggleButton.classList.toggle('is-open');
        });
    }
});