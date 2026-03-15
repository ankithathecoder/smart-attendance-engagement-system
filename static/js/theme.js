function toggleTheme() {

let body = document.body;
let button = document.getElementById("themeButton");

if (body.classList.contains("dark")) {

body.classList.remove("dark");
localStorage.setItem("theme", "light");

button.innerHTML = "🌙 Dark Mode";

} else {

body.classList.add("dark");
localStorage.setItem("theme", "dark");

button.innerHTML = "☀ Light Mode";

}

}


// Apply saved theme when page loads
window.onload = function () {

let savedTheme = localStorage.getItem("theme");
let button = document.getElementById("themeButton");

if (savedTheme === "dark") {

document.body.classList.add("dark");

if(button){
button.innerHTML = "☀ Light Mode";
}

} else {

if(button){
button.innerHTML = "🌙 Dark Mode";
}

}

};