# Juan Ortega Personal Agent

Landing personal en español para servicios de IA y soluciones digitales.

## Ejecutar localmente

```bash
python3 server.py
```

Abre http://127.0.0.1:8000. No requiere dependencias externas.

## Contacto

El formulario guarda consultas en `contacts.sqlite3` (configurable mediante `CONTACT_DB`). Consulta la tabla `contacts` con SQLite. Los datos se almacenan únicamente en el servidor; no se envían correos automáticamente.

La web está en `web/`. Para publicar el formulario se necesita un servidor de producción y almacenamiento persistente. GitHub Pages por sí solo sirve los archivos estáticos y no ejecuta la API Python.

El puerto local se puede cambiar con `PORT`. El retrato procede de la imagen proporcionada por Juan.
