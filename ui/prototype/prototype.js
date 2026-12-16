(() => {
  "use strict";
  const descriptions = {
    "MAX Hub": "Центр приложений MAX. В этой демонстрации каталог и установка ещё не подключены.",
    "MAX AI": "Помощник MAX AI. Подключение API и выполнение системных команд пока не реализованы.",
    "Файлы": "Макет файлового менеджера. Доступ к реальным файлам устройства не предоставляется.",
    "Настройки": "Демонстрационные настройки интерфейса. Системные параметры устройства не меняются.",
    "Галерея": "Макет галереи. Фотографии устройства не читаются.",
    "Музыка": "Макет музыкального приложения. Воспроизведение пока не реализовано.",
    "Фото": "Макет просмотра фотографий.",
    "Связь": "Макет центра подключённых устройств MAX.",
    "Ещё": "Дополнительные приложения появятся в следующих версиях прототипа."
  };

  let dialog = document.querySelector("#app-dialog");
  if (!dialog) {
    dialog = document.createElement("dialog");
    dialog.id = "app-dialog";
    dialog.className = "app-dialog glass";
    dialog.innerHTML = '<button class="dialog-close" type="button" aria-label="Закрыть">×</button><p class="eyebrow">MAX OS APP</p><h2 class="dialog-title"></h2><p class="dialog-description"></p><p class="dialog-footnote">Интерактивный UI-прототип · Системная функция пока не подключена</p>';
    document.body.append(dialog);
  }

  document.querySelectorAll("[data-app]").forEach((button) => {
    button.addEventListener("click", () => {
      const name = button.dataset.app || button.textContent.trim();
      dialog.querySelector(".dialog-title").textContent = name;
      dialog.querySelector(".dialog-description").textContent = descriptions[name] || "Демонстрационный экран приложения MAX.";
      if (typeof dialog.showModal === "function") dialog.showModal();
      else dialog.setAttribute("open", "");
    });
  });

  dialog.querySelector(".dialog-close").addEventListener("click", () => {
    if (typeof dialog.close === "function") dialog.close();
    else dialog.removeAttribute("open");
  });
  dialog.addEventListener("click", (event) => {
    if (event.target === dialog && typeof dialog.close === "function") dialog.close();
  });

  document.querySelectorAll("[data-toggle]").forEach((button) => {
    button.setAttribute("aria-pressed", button.classList.contains("active") ? "true" : "false");
    button.addEventListener("click", () => {
      const active = button.classList.toggle("active");
      button.setAttribute("aria-pressed", String(active));
    });
  });

  const range = document.querySelector("[data-brightness]");
  const fill = document.querySelector("[data-brightness-fill]");
  const output = document.querySelector("[data-brightness-value]");
  if (range && fill) {
    const update = () => {
      fill.style.width = range.value + "%";
      if (output) output.textContent = range.value + "%";
    };
    range.addEventListener("input", update);
    update();
  }
})();
