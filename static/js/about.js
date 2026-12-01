function downloadResume() {
    var resumeUrl = "/static/documents/Angelina Corona Resume.pdf"; // Replace with the actual URL of your resume file
    var link = document.createElement("a");
        link.href = resumeUrl;
        link.download = "Angelina_Corona_Resume.pdf"; // Specify the desired filename for the downloaded file
        link.click();

}