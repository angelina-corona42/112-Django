// HOME PAGE JAVASCRIPT
console.log("Home JavaScript is connected!");
// THE DEVELOPER JOURNAL - HOME PAGE

// Displays a greeting based on the visitor's local time.
function displayGreeting() {

    // Creates a Date object containing the current date and time.
    const currentTime = new Date();

    // Retrieves the current hour using the 24-hour format.
    const hour = currentTime.getHours();

    // Stores the greeting message.
    let greeting;

    // CONDITIONAL STATEMENTS
    // Determines which greeting should be displayed.

    if (hour < 12) {
        greeting = "Good Morning!";
    } else if (hour < 18) {
        greeting = "Good Afternoon!";
    } else {
        greeting = "Good Evening!";
    }

    // DOM MANIPULATION
    // Finds the HTML element using its unique ID.
    const welcomeMessage = document.getElementById("welcome-message");

    // Updates the element if it exists.
    if (welcomeMessage) {
        welcomeMessage.textContent = greeting + " Welcome to my journal.";
    }
}

// Calls the function when the JavaScript file loads.
displayGreeting();
