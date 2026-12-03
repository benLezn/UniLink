// Find all password visibility buttons
const passwordButtons = document.querySelectorAll(".toggle-password");

passwordButtons.forEach(function(button) {

    button.addEventListener("click", function() {

        const passwordInput = document.getElementById(button.dataset.target);
        const icon = button.querySelector("img");

        if (passwordInput.type === "password") {

            passwordInput.type = "text";

            icon.src = icon.dataset.show;
            icon.alt = "Hide password";

        } else {

            passwordInput.type = "password";

            icon.src = icon.dataset.hide;
            icon.alt = "Show password";

        }

    });

});

// Check the registration form before submitting
const registerForm = document.getElementById("register-form");

if (registerForm) {

    registerForm.addEventListener("submit", function(event) {

    const password = document.getElementById("password").value;
    const confirmPassword = document.getElementById("confirm_password").value;

    const errorMessage = document.getElementById("error-message");

    // Check if passwords match
    if (password !== confirmPassword) {

        event.preventDefault();

        errorMessage.textContent = "Passwords do not match.";
        errorMessage.hidden = false;

    } else {

        errorMessage.hidden = true;

    }

});
}
