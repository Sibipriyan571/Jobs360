
const searchForm = document.getElementById("jobSearchForm");

if (searchForm) {
    searchForm.addEventListener("submit", function (event) {

        const searchFields = searchForm.querySelectorAll('input:not([type="hidden"]):not([type="submit"]), select');

        const hasSearchCriteria = Array.from(searchFields).some(field => field.value.trim() !== "");

        if (!hasSearchCriteria) {
            event.preventDefault();
            alert("Please enter a job title or select at least one filter.");
        }

    });
}
