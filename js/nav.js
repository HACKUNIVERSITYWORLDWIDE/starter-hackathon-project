// ==========================================================
// nav.js — opens and closes the mobile menu
// ==========================================================

const toggle = document.querySelector(".nav-toggle");
const list = document.querySelector(".nav-list");

toggle.addEventListener("click", () => {
  const isOpen = list.classList.toggle("is-open");
  // aria-expanded tells screen readers whether the menu is open
  toggle.setAttribute("aria-expanded", String(isOpen));
});

// Close the menu with the Escape key
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && list.classList.contains("is-open")) {
    list.classList.remove("is-open");
    toggle.setAttribute("aria-expanded", "false");
    toggle.focus();
  }
});
