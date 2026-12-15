/* Small progressive-enhancement helpers for the catalog UI. */
document.addEventListener("DOMContentLoaded", () => {
  window.setTimeout(() => {
    document.querySelectorAll(".flash-stack .alert").forEach((alert) => {
      const instance = window.bootstrap?.Alert.getOrCreateInstance(alert);
      instance?.close();
    });
  }, 5200);
});
