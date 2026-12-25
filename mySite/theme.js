(() => {
  const KEY = "kb-python-theme";
  const root = document.documentElement;

  const read = () => {
    try {
      return localStorage.getItem(KEY) === "dark" ? "dark" : "light";
    } catch {
      return "light";
    }
  };

  root.dataset.theme = read();

  document.addEventListener("DOMContentLoaded", () => {
    const button = document.querySelector("[data-theme-toggle]");
    if (!button) {
      return;
    }

    const sync = () => {
      const dark = root.dataset.theme === "dark";
      button.setAttribute("aria-label", dark ? "Switch to light theme" : "Switch to dark theme");
      button.title = dark ? "Light theme" : "Dark theme";
      button.querySelector("span").textContent = dark ? "☀" : "☾";
    };

    button.addEventListener("click", () => {
      root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
      try {
        localStorage.setItem(KEY, root.dataset.theme);
      } catch {
        // The choice still applies for this visit.
      }
      sync();
    });

    sync();
  });
})();
