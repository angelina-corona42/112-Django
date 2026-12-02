
// THE DEVELOPER JOURNAL - CONTACT PAGE

// Function to copy the email address.
function copyEmail() {

    // Retrieves the email address from the HTML.
    const email = document.getElementById("contact-email").textContent.trim();

    // Selects the confirmation message.
    const copyMessage = document.getElementById("copy-message");

    // Checks whether the Clipboard API is available.
    if (!navigator.clipboard) {
        copyMessage.textContent = "Please copy the email manually.";
        return;
    }

    // Copies the email address to the clipboard.
    navigator.clipboard.writeText(email)

        // Executes if the email was successfully copied.
        .then(function() {

            copyMessage.textContent = "Email copied successfully!";

            // Removes the message after three seconds.
            setTimeout(function() {

                copyMessage.textContent = "";

            }, 3000);

        })

        // Executes if an error occurs.
        .catch(function() {

            copyMessage.textContent = "Unable to copy email.";

        });
}
