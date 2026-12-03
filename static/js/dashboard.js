// Sort ticket cards by submission date
function sortTickets() {

    const ticketList = document.getElementById("ticket-list");
    const sortOption = document.getElementById("ticket-sort");

    // Stop if the sorting elements do not exist
    if (!ticketList || !sortOption) {
        return;
    }

    const tickets = Array.from(ticketList.querySelectorAll(".ticket-card"));

    tickets.sort(function(a, b) {

        const dateA = new Date(a.dataset.createdAt);
        const dateB = new Date(b.dataset.createdAt);

        if (sortOption.value === "newest") {
            return dateB - dateA;
        }

        return dateA - dateB;
    });

    tickets.forEach(function(ticket) {
        ticketList.appendChild(ticket);
    });
}

// Sort tickets whenever the dropdown changes
const sortOption = document.getElementById("ticket-sort");

if (sortOption) {
    sortOption.addEventListener("change", sortTickets);
}

// Sort tickets by newest first when the page loads
sortTickets();