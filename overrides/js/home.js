document.addEventListener('click', (event) => {
  // The native search dialog returns focus to this button when it closes.
  if (event.target.closest('.tellem-home-search')) document.querySelector('[data-md-component="search"]').click();
});
