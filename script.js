
function searchJobs() {

    // Get the user's search input

    let searchValue = document.getElementById("jobSearch").value;

    // Check whether the input is empty

    if (searchValue === "") {

        alert("Please enter a job role");

    } else {

        alert("You searched for: " + searchValue);

    }

}
