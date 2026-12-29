# Juan Ortega Personal Agent

Landing personal en español con diseño adaptable y una versión alternativa.

## Vista local

```bash
python3 server.py
```

Abre http://127.0.0.1:8000. La versión alternativa está en /alternative.html.

## Publicación

Los archivos estáticos están en `web/`. En Vercel, publica el contenido de esa carpeta. El formulario público prepara un mensaje para enviarlo por LinkedIn.

El servidor Python incluye una API local de contacto con almacenamiento SQLite para uso local.
