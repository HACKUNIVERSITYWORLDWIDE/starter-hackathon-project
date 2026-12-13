// ==========================================================
// nav.js — открывает и закрывает мобильное меню
// ==========================================================

const toggle = document.querySelector(".nav-toggle");
const list = document.querySelector(".nav-list");

toggle.addEventListener("click", () => {
  const isOpen = list.classList.toggle("is-open");
  // aria-expanded сообщает экранному диктору, открыто ли меню
  toggle.setAttribute("aria-expanded", String(isOpen));
});

// Закрываем меню клавишей Escape
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && list.classList.contains("is-open")) {
    list.classList.remove("is-open");
    toggle.setAttribute("aria-expanded", "false");
    toggle.focus();
  }
});
