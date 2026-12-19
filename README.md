# Auditor Frontend

Herramienta interna de Manuel Ferrer García para detectar problemas frontend vendibles en dominios públicos y priorizar empresas a las que ofrecer una auditoría exprés.

## Uso

```bash
python3 auditor.py ejemplo.com otra-empresa.es
python3 auditor.py --file dominios.txt --json > resultados.json
```

Solo lectura pública: HTML, cabeceras y tiempos de respuesta. No ataca webs, no escanea puertos y no accede a zonas privadas.

## Qué detecta

- Lentitud, peso del documento y exceso de scripts.
- Accesibilidad automática básica: imágenes sin alt, idioma, estructura de encabezados.
- SEO básico y móvil: título, descripción, viewport.
- Cabeceras de seguridad ausentes.
- Stack probable: Angular, React/Next, Vue/Nuxt, WordPress.
- Puntuación de oportunidad para priorizar contactos comerciales.

## Landing

`index.html` es la página pública de la auditoría exprés, pensada para GitHub Pages.
