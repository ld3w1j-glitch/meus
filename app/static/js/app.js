document.querySelectorAll('.checklist input[type="checkbox"]').forEach(box => {
  box.addEventListener('change', async () => {
    await fetch(`/api/checklist/${box.dataset.id}`, {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({done: box.checked})
    });
  });
});

function buildPreviewDoc(){
  const html = document.getElementById('htmlCode')?.value || '';
  const css = document.getElementById('cssCode')?.value || '';
  const js = document.getElementById('jsCode')?.value || '';
  return `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><style>${css}</style></head><body>${html}<script>${js} <\/script></body></html>`;
}
function updateEditorPreview(){
  const frame = document.getElementById('previewFrame');
  if(frame){ frame.srcdoc = buildPreviewDoc(); }
}
function syncAiFields(){
  const h = document.getElementById('htmlCode');
  const c = document.getElementById('cssCode');
  const j = document.getElementById('jsCode');
  const ah = document.getElementById('aiHtml');
  const ac = document.getElementById('aiCss');
  const aj = document.getElementById('aiJs');
  if(ah && h) ah.value = h.value;
  if(ac && c) ac.value = c.value;
  if(aj && j) aj.value = j.value;
}
['htmlCode','cssCode','jsCode'].forEach(id => {
  const el = document.getElementById(id);
  if(el){ el.addEventListener('input', () => { clearTimeout(window.__previewTimer); window.__previewTimer = setTimeout(updateEditorPreview, 350); }); }
});
document.getElementById('refreshPreview')?.addEventListener('click', updateEditorPreview);
document.addEventListener('DOMContentLoaded', updateEditorPreview);
