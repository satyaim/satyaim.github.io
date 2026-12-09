(() => {
  const control = document.querySelector('.palette-control');
  const options = control.querySelectorAll('input[name="palette"]');
  const status = document.querySelector('#palette-status');
  const palettes = ['sage', 'sand', 'midnight'];
  const storageKey = 'portfolio-palette';

  function applyPalette(palette) {
    document.documentElement.dataset.palette = palette;
    options.forEach((option) => {
      option.checked = option.value === palette;
    });
  }

  try {
    const saved = localStorage.getItem(storageKey);
    if (palettes.includes(saved)) applyPalette(saved);
  } catch (error) {
    if (error.name !== 'SecurityError') throw error;
    status.textContent = 'Your palette choice cannot be saved in this browser.';
  }

  control.addEventListener('change', (event) => {
    if (!event.target.matches('input[name="palette"]')) return;
    const palette = event.target.value;
    if (!palettes.includes(palette)) return;
    applyPalette(palette);
    try {
      localStorage.setItem(storageKey, palette);
      status.textContent = '';
    } catch (error) {
      if (error.name !== 'SecurityError' && error.name !== 'QuotaExceededError') throw error;
      status.textContent = 'Your palette choice cannot be saved in this browser.';
    }
  });

  control.hidden = false;
})();
