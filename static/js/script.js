let map, ambulanceMarker, userMarker, interval;
let userLat, userLon;

document.getElementById("callBtn").addEventListener("click", startSystem);

function startSystem() {

    navigator.geolocation.getCurrentPosition(async (position) => {

        userLat = position.coords.latitude;
        userLon = position.coords.longitude;

        document.getElementById("dashboard").style.display = "block";
        document.getElementById("statusText").innerText = "🚑 Ambulance Requested...";

        initMap();

        interval = setInterval(fetchData, 2000);

    }, () => {
        alert("Location access denied ❌");
    });
}

function initMap() {

    map = L.map('map').setView([userLat, userLon], 13);

    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(map);

    userMarker = L.marker([userLat, userLon])
        .addTo(map)
        .bindPopup("You (Patient)")
        .openPopup();
}

async function fetchData() {

    const res = await fetch(`/status?lat=${userLat}&lon=${userLon}`);
    const data = await res.json();

    if (data.error) {
        console.log(data.error);
        return;
    }

    let lat = data.location[0];
    let lon = data.location[1];

    // Convert to area name
    try {
        const placeRes = await fetch(
            `https://nominatim.openstreetmap.org/reverse?lat=${lat}&lon=${lon}&format=json`
        );
        const placeData = await placeRes.json();

        document.getElementById("location").innerText =
            placeData.address.city ||
            placeData.address.town ||
            placeData.address.village ||
            "Nearby Area";

    } catch {
        document.getElementById("location").innerText = "Fetching...";
    }

    document.getElementById("hospital").innerText = data.hospital;
    document.getElementById("eta").innerText = data.eta + " mins";

    if (ambulanceMarker) map.removeLayer(ambulanceMarker);

    ambulanceMarker = L.marker([lat, lon])
        .addTo(map)
        .bindPopup("Ambulance");

    map.setView([lat, lon], 14);

    if (data.eta < 0.05) {
        clearInterval(interval);
        document.getElementById("statusText").innerText = "🚨 Ambulance Arrived!";
        alert("Patient reached hospital");
    }
}