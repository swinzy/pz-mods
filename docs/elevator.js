// Lights the button of the floor that is on the screen, and shows the floor on the display.
const buttons = new Map([...document.querySelectorAll(".panel a")].map((a) => [a.hash.slice(1), a]));
const display = document.querySelector(".display span");
const observer = new IntersectionObserver((entries) => {
  for (const { isIntersecting, target } of entries) {
    if (!isIntersecting) continue;
    for (const button of buttons.values()) button.removeAttribute("aria-current");
    buttons.get(target.id).setAttribute("aria-current", "true");
    display.textContent = target.id;
  }
}, { rootMargin: "-45% 0px -55% 0px" });
for (const id of buttons.keys()) observer.observe(document.getElementById(id));
