// Small interactions for briefing scope selection and form feedback scrolling.
document.addEventListener("DOMContentLoaded", () => {
  const pills = document.querySelectorAll(".scope-pill");
  const scopeInput = document.querySelector('input[name="scope"]');

  pills.forEach((pill) => {
    pill.addEventListener("click", () => {
      pills.forEach((item) => {
        item.classList.remove("active");
        item.setAttribute("aria-pressed", "false");
      });
      pill.classList.add("active");
      pill.setAttribute("aria-pressed", "true");
      if (scopeInput) scopeInput.value = pill.dataset.scope;
    });
  });

  if (document.body.dataset.feedback === "true") {
    const target = document.getElementById("contact");
    if (target) target.scrollIntoView({ behavior: "instant", block: "start" });
  }
});
