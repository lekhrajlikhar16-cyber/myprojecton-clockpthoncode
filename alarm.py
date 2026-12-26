
<!DOCTYPE html>
<html>
<head>
<title>Digital Clock & Alarm</title>
<style>
body {
  background:#101827; color:white; text-align:center;
  font-family:Arial; padding-top:80px;
}
.box {
  background:#1e293b; padding:35px; border-radius:20px;
  display:inline-block; box-shadow:0 0 25px #000;
}
h1 { color:#38bdf8; font-size:45px; }
input,button {
  padding:12px; margin:8px; border:0; border-radius:8px;
}
button { background:#38bdf8; cursor:pointer; }
</style>
</head>
<body>
<div class="box">
  <h2>Digital Clock ⏰</h2>
  <h1 id="clock"></h1>
  <h3>Set Alarm</h3>
  <input type="time" id="alarm">
  <button onclick="setAlarm()">Set Alarm</button>
  <p id="msg">No alarm set</p>
</div>

<script>
let alarmTime = "";

function updateClock() {
  let now = new Date();
  let time = now.toLocaleTimeString();
  document.getElementById("clock").innerText = time;

  if (alarmTime && now.getHours()+":"+
      String(now.getMinutes()).padStart(2,"0") === alarmTime) {
    alert("⏰ Wake Up! Alarm Time!");
    alarmTime = "";
    document.getElementById("msg").innerText = "Alarm completed";
  }
}

function setAlarm() {
  alarmTime = document.getElementById("alarm").value;
  document.getElementById("msg").innerText =
    alarmTime ? "Alarm set for " + alarmTime : "Please select a time";
}

setInterval(updateClock, 1000);
updateClock();
</script>
</body>
</html>
