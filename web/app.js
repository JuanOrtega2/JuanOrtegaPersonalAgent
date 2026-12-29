const form = document.querySelector('#contact-form');
const status = document.querySelector('#status');
form.addEventListener('submit', async (event) => {
  event.preventDefault();
  const button = form.querySelector('button');
  button.disabled = true;
  status.textContent = 'Enviando…';
  try {
    const response = await fetch('/api/contact', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(Object.fromEntries(new FormData(form)))});
    if (!response.ok) throw new Error('No se pudo enviar la consulta.');
    form.reset();
    status.textContent = 'Consulta recibida. Gracias por escribir.';
  } catch {
    status.textContent = 'No se pudo enviar. Inténtalo de nuevo más tarde.';
  } finally { button.disabled = false; }
});
