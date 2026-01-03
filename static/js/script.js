document.querySelectorAll(".nav-link").forEach(link => {
    link.addEventListener("click", () => {
        document.querySelector(".navbar-collapse").classList.remove("show");
    });
});

document.addEventListener('DOMContentLoaded', () => {
    const flashMessages = document.querySelectorAll('.alert');

    if (flashMessages.length > 0) {
        setTimeout(() => {
            flashMessages.forEach(alert => {
                alert.classList.remove('show'); 
                alert.classList.add('hide');    

                setTimeout(() => {
                    alert.remove();
                }, 500); 
            });
        }, 3000); 
    }
});



