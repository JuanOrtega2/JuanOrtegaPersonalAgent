const form = document.querySelector('#contact-form');
const status = document.querySelector('#status');
form.addEventListener('submit', async (event) => {
  event.preventDefault();
  const data = Object.fromEntries(new FormData(form));
  const message = 'Hola Juan, soy ' + data.name + '.\nCorreo: ' + data.email + '\n\n' + data.message;
  status.textContent = '';
  const label = document.createElement('label');
  label.textContent = 'Copia este mensaje y envíalo por LinkedIn';
  const field = document.createElement('textarea');
  field.value = message;
  field.rows = 6;
  field.readOnly = true;
  label.append(field);
  const link = document.createElement('a');
  link.href = 'https://www.linkedin.com/in/juan-ortega-06349521b';
  link.target = '_blank';
  link.rel = 'noopener noreferrer';
  link.className = 'primary';
  link.textContent = 'Abrir LinkedIn ↗';
  status.append(label, link);
  try { await navigator.clipboard.writeText(message); status.prepend('Mensaje copiado. '); } catch { field.select(); }
});

