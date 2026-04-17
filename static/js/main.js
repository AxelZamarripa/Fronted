// static/js/main.js

document.addEventListener("DOMContentLoaded", () => {
  console.log("Página DiabetesZero cargada ✅");

  // Animación simple en botones
  const buttons = document.querySelectorAll(".btn, .btn-secondary");
  buttons.forEach(btn => {
    btn.addEventListener("click", () => {
      btn.classList.add("clicked");
      setTimeout(() => btn.classList.remove("clicked"), 300);
    });
  });

  // Validación de formulario de login
  const loginForm = document.querySelector("form[action='/login']");
  if (loginForm) {
    loginForm.addEventListener("submit", (e) => {
      const email = loginForm.querySelector("#email").value.trim();
      const password = loginForm.querySelector("#password").value.trim();

      if (!email || !password) {
        e.preventDefault();
        alert("Por favor, completa todos los campos.");
      }
    });
  }

  // Validación de formulario de registro
  const registroForm = document.querySelector("form[action='/registro']");
  if (registroForm) {
    registroForm.addEventListener("submit", (e) => {
      const nombre = registroForm.querySelector("#nombre").value.trim();
      const email = registroForm.querySelector("#email").value.trim();
      const password = registroForm.querySelector("#password").value.trim();
      const confirmPassword = registroForm.querySelector("#confirm_password").value.trim();

      if (!nombre || !email || !password || !confirmPassword) {
        e.preventDefault();
        alert("Por favor, completa todos los campos.");
        return;
      }

      if (password !== confirmPassword) {
        e.preventDefault();
        alert("Las contraseñas no coinciden.");
      }
    });
  }
});
