(() => {
  "use strict";
  const time = document.querySelector("[data-watch-time]");
  const date = document.querySelector("[data-watch-date]");
  if (!time || !date) return;

  const render = () => {
    const now = new Date();
    time.textContent = new Intl.DateTimeFormat("ru-RU", {
      hour: "2-digit", minute: "2-digit", hour12: false
    }).format(now);
    date.textContent = new Intl.DateTimeFormat("ru-RU", {
      weekday: "long", day: "numeric", month: "long"
    }).format(now).toLocaleUpperCase("ru-RU");
  };
  render();
  window.setInterval(render, 1000);
})();
