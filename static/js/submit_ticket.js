
// Copy the tracking link to the clipboard
function copyTrackingLink() {

    const trackingLink = document.getElementById("tracking-link").href;

    const button = document.querySelector(".copy-tracking-button");

    navigator.clipboard.writeText(trackingLink).then(function() {

        button.textContent = "Copied!";

        setTimeout(function() {
            button.textContent = "Copy Tracking Link";
        }, 2000);

    });
}
