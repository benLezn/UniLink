// Toggle password visibility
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