if (sessionStorage.getItem("showPay")) {
  document.getElementById("paymentBox").style.display = "block";
}
document.getElementById("bookingForm").addEventListener("submit", async function(e) {
  e.preventDefault();

  const data = {
    name: document.getElementById("name").value,
    phone: document.getElementById("phone").value,
    package: document.getElementById("place").value,
    date: document.getElementById("date").value,
    people: ""
  };

  const res = await fetch("http://127.0.0.1:5000/api/bookings", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(data)
  });

  if (res.ok) {
    sessionStorage.setItem("showPay", "1");
    alert("Booking saved! Pay advance Rs.500");
document.getElementById("paymentBox").style.display = "block";
document.getElementById("paymentBox").scrollIntoView();
    e.target.reset();
  } else {
    alert("Booking failed, try again");
  }
});