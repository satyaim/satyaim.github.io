(() => {
  const control = document.querySelector('.palette-control');
  const select = document.querySelector('#palette');
  const status = document.querySelector('#palette-status');
  const palettes = ['sage', 'sand', 'midnight'];
  const storageKey = 'portfolio-palette';

  function applyPalette(palette) {
    document.documentElement.dataset.palette = palette;
    select.value = palette;
  }

  try {
    const saved = localStorage.getItem(storageKey);
    if (palettes.includes(saved)) applyPalette(saved);
  } catch (error) {
    if (error.name !== 'SecurityError') throw error;
    status.textContent = 'Your palette choice cannot be saved in this browser.';
  }

  select.addEventListener('change', () => {
    applyPalette(select.value);
    try {
      localStorage.setItem(storageKey, select.value);
      status.textContent = '';
    } catch (error) {
      if (error.name !== 'SecurityError' && error.name !== 'QuotaExceededError') throw error;
      status.textContent = 'Your palette choice cannot be saved in this browser.';
    }
  });

  control.hidden = false;
})();
