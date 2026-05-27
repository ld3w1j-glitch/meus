document.querySelectorAll('.checklist input[type="checkbox"]').forEach(box => {
  box.addEventListener('change', async () => {
    await fetch(`/api/checklist/${box.dataset.id}`, {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({done: box.checked})
    });
  });
});
