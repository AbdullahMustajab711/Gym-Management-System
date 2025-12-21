const btn = document.getElementById("themeToggle");

if (localStorage.theme === "light") {
  document.documentElement.classList.add("light");
}

btn.onclick = () => {
  document.documentElement.classList.toggle("light");
  localStorage.theme =
    document.documentElement.classList.contains("light") ? "light" : "dark";
};
