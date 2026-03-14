document.querySelectorAll('.form-control').forEach(input => {
    input.addEventListener('focus', function() {
        this.parentElement.classList.add('focused');
    });
    
    input.addEventListener('blur', function() {
        this.parentElement.classList.remove('focused');
    });
});
// Animation du bouton de soumission
const form = document.getElementById('loginForm');
const submitBtn = document.getElementById('submitBtn');
form.addEventListener('submit', function(e) {
    submitBtn.innerHTML = '<span class="loading"></span> Connexion...';
    submitBtn.disabled = true;
});
// Validation côté client (optionnelle)
form.addEventListener('submit', function(e) {
    const username = document.querySelector('input[name="username"]').value;
    const password = document.querySelector('input[name="password"]').value;
    if (!username || !password) {
        e.preventDefault();
        alert('Veuillez remplir tous les champs');
        submitBtn.innerHTML = '<span>Se connecter</span> <i class="fas fa-arrow-right"></i>';
        submitBtn.disabled = false;
    }
});