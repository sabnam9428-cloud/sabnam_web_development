

/* =====================================
   1. DARK MODE / LIGHT MODE
===================================== */

const themeButton = document.getElementById("themeButton");

themeButton.addEventListener("click", function () {

    document.body.classList.toggle("dark-mode");

    if (document.body.classList.contains("dark-mode")) {

        themeButton.textContent = "🌙";

    } else {

        themeButton.textContent = "☀️";

    }

});


/* =====================================
   2. CONTACT FORM VALIDATION
===================================== */

const contactForm = document.getElementById("contactForm");

const nameInput = document.getElementById("name");

const emailInput = document.getElementById("email");

const messageInput = document.getElementById("message");

const errorMessage = document.getElementById("errorMessage");


contactForm.addEventListener("submit", function (event) {

    // Stop the form from refreshing the page
    event.preventDefault();

    const name = nameInput.value.trim();

    const email = emailInput.value.trim();

    const message = messageInput.value.trim();

    // Email validation pattern
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;


    if (name === "") {

        errorMessage.textContent = "Please enter your name.";

        errorMessage.style.color = "#e63946";

    }

    else if (email === "") {

        errorMessage.textContent = "Email field cannot be empty.";

        errorMessage.style.color = "#e63946";

    }

    else if (!emailPattern.test(email)) {

        errorMessage.textContent = "Please enter a valid email address.";

        errorMessage.style.color = "#e63946";

    }

    else if (message === "") {

        errorMessage.textContent = "Please enter your message.";

        errorMessage.style.color = "#e63946";

    }

    else {

        errorMessage.textContent =
            "Thank you! Your form has been validated successfully.";

        errorMessage.style.color = "#16a34a";

        contactForm.reset();

    }

});


/* =====================================
   3. BACK TO TOP BUTTON
===================================== */

const backToTop = document.getElementById("backToTop");

window.addEventListener("scroll", function () {

    if (window.scrollY > 300) {

        backToTop.style.display = "block";

    } else {

        backToTop.style.display = "none";

    }

});


backToTop.addEventListener("click", function () {

    window.scrollTo({

        top: 0,

        behavior: "smooth"

    });

});


/* =====================================
   4. MOBILE NAVIGATION MENU
===================================== */

const menuButton = document.getElementById("menuButton");

const navLinks = document.getElementById("navLinks");


menuButton.addEventListener("click", function () {

    navLinks.classList.toggle("active");

    if (navLinks.classList.contains("active")) {

        menuButton.textContent = "✕";

    } else {

        menuButton.textContent = "☰";

    }

});


// Close menu after clicking a navigation link

const navigationItems = navLinks.querySelectorAll("a");

navigationItems.forEach(function (item) {

    item.addEventListener("click", function () {

        navLinks.classList.remove("active");

        menuButton.textContent = "☰";

    });

});
