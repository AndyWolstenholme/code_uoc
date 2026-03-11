// Track which image is currently displayed
let imageToggle = false;
let imageVisible = true;

// Show text about Chester
function showInfo() {
    document.getElementById("info").textContent =
        "Chester is a historic city in northwest England, founded as a Roman fort in AD 79. " +
        "It is famous for its Roman walls, medieval Rows, Eastgate Clock, and Chester Zoo.";
}

// Switch between two images
function changeImage() {
    const img = document.getElementById("cityImage");

    if (imageToggle) {
        img.src = "https://upload.wikimedia.org/wikipedia/commons/a/a6/Chester%2C_The_Eastgate_Clock_-_geograph.org.uk_-_208862.jpg";
        img.alt = "Eastgate Clock, Chester";
    } else {
        img.src = "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0a/PART_OF_CITY_WALL_FROM_NORTHGATE_TO_PHOENIX_TOWER_seen_from_the_North_%281%29.jpg/2560px-PART_OF_CITY_WALL_FROM_NORTHGATE_TO_PHOENIX_TOWER_seen_from_the_North_%281%29.jpg";
        img.alt = "Chester Roman Walls";
    }

    imageToggle = !imageToggle;
}

// Show or hide the image
function toggleImage() {
    const img = document.getElementById("cityImage");

    if (imageVisible) {
        img.style.display = "none";
    } else {
        img.style.display = "block";
    }

    imageVisible = !imageVisible;
}

// Display the current date and time
function showDate() {
    const now = new Date();
    document.getElementById("dateOutput").textContent =
        "Current date and time: " +
        now.toLocaleString("en-GB");
}

