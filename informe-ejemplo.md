# Informe de ejemplo — auditoría frontend exprés

Dominio analizado: ejemplo público. Este documento muestra el formato, no un cliente real.

## Resumen ejecutivo

Salud frontend: 71/100. Oportunidad de mejora: 29/100.
Problemas principales: falta meta description, estructura sin H1 y cabeceras de seguridad ausentes.

## Hallazgos priorizados

### 1. SEO y estructura
- Falta meta description: peor presentación en buscadores y redes.
- Sin H1 claro: jerarquía de contenido débil para usuarios y buscadores.
Arreglo: título y descripción únicos por página, un H1 por vista y jerarquía semántica.

### 2. Seguridad pública
- Faltan HSTS, CSP, X-Content-Type-Options y Referrer-Policy.
Arreglo: cabeceras en servidor/CDN, probadas en staging antes de producción.

### 3. Rendimiento y accesibilidad
- Revisión completa en auditoría de pago con Lighthouse y axe: Core Web Vitals, contraste, foco, etiquetas y navegación por teclado.

## Plan de acción

- Esta semana: metadatos, H1 y cabeceras de seguridad.
- Este mes: rendimiento y accesibilidad con métricas antes/después.
- Este trimestre: arquitectura, testing y estándares de equipo.

Precio auditoría completa: 490 €, precio cerrado, entrega en 48 horas.
