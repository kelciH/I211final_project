//toggle the user menu on click
document.getElementById("main-navbar-user").addEventListener("click", function (e) {
    e.preventDefault();
    document.getElementById("user-dropdown-menu").classList.toggle("show");
})

// hide the user menu when a user clicks off the menu
window.addEventListener("click", function (e) {
    if (!e.target.matches('#main-navbar-user')) {
        const user_menu = document.getElementById("user-dropdown-menu");
        if (user_menu.classList.contains("show")) {
            user_menu.classList.remove("show");
        }
    }
})