document.addEventListener("DOMContentLoaded", function () {

  var banners = document.querySelectorAll(".alert-success, .alert-info");
  banners.forEach(function (banner) {
    setTimeout(function () {
      banner.style.display = "none";
    }, 8000);
  });

  var toggles = document.querySelectorAll(".toggle-password");
  toggles.forEach(function (button) {
    button.addEventListener("click", function () {
      var input = button.parentElement.querySelector("input");
      var showing = input.type === "text";
      input.type = showing ? "password" : "text";
      button.classList.toggle("is-visible", !showing);
      button.setAttribute("aria-pressed", showing ? "false" : "true");
      button.setAttribute("aria-label", showing ? "Show password" : "Hide password");
    });
  });
});