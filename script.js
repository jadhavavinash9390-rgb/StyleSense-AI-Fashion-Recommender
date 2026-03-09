function getRecommendation(){

let occasion = document.getElementById("occasion").value;
let style = document.getElementById("style").value;
let weather = document.getElementById("weather").value;

fetch("http://127.0.0.1:5000/recommend", {

method: "POST",
headers: {
"Content-Type": "application/json"
},

body: JSON.stringify({
occasion: occasion,
style: style,
weather: weather
})

})

.then(response => response.json())
.then(data => {

document.getElementById("result").innerHTML =
"Recommended Outfit: " + data.outfit;

});


}