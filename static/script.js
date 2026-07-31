document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector("form");

    form.addEventListener("submit", function (event) {

        const category = document.querySelector('select[name="category"]').value;
        const difficulty = document.querySelector('select[name="difficulty"]').value;

        if (category === "" || difficulty === "") {

            alert("Please select both Category and Difficulty.");

            event.preventDefault();

        }

    });

});