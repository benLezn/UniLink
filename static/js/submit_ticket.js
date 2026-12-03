
// Show or hide the custom subject field
const subjectDropdown = document.getElementById("subject");
const otherSubjectContainer = document.getElementById("other-subject-container");
const otherSubjectInput = document.getElementById("other-subject");

subjectDropdown.addEventListener("change", function() {
    if (subjectDropdown.value === "Other") {
        otherSubjectContainer.hidden = false;
        otherSubjectInput.disabled = false;
        otherSubjectInput.required = true;
    } else {
        otherSubjectContainer.hidden = true;
        otherSubjectInput.disabled = true;
        otherSubjectInput.required = false;
        otherSubjectInput.value = "";
    }
});

// Show the appropriate contact field
const responseOptions = document.querySelectorAll('input[name="contact_method"]');
const emailContainer = document.getElementById("email-container");
const phoneContainer = document.getElementById("phone-container");
const emailInput = document.getElementById("contact-email");
const phoneInput = document.getElementById("contact-phone");

responseOptions.forEach(function(option) {
    option.addEventListener("change", function() {
        if (option.value === "email") {
            emailContainer.hidden = false;
            phoneContainer.hidden = true;

            emailInput.disabled = false;
            emailInput.required = true;

            phoneInput.disabled = true;
            phoneInput.required = false;
            phoneInput.value = "";
        } else {
            phoneContainer.hidden = false;
            emailContainer.hidden = true;

            phoneInput.disabled = false;
            phoneInput.required = true;

            emailInput.disabled = true;
            emailInput.required = false;
            emailInput.value = "";
        }
    });
});

// Copy the tracking link to the clipboard
function copyTrackingLink() {
    const trackingElement = document.getElementById("tracking-link");
    const button = document.querySelector(".copy-tracking-button");

    if (!trackingElement || !button) {
        return;
    }

    const trackingLink = trackingElement.href;

    navigator.clipboard.writeText(trackingLink).then(function() {
        button.textContent = "Copied!";

        setTimeout(function() {
            button.textContent = "Copy Tracking Link";
        }, 2000);
    }).catch(function() {
        button.textContent = "Unable to copy";
    });
}
