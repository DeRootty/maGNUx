# GCC-R01 — Certificación editorial y refundición documental

> [Aula GCC](README.md) · [Manual](manual/README.md) · [Registro vivo](manual/registro-bloques.md)

Aprobado por el autor el 05-12-2026. Base auditada: [bd6ef4f6](https://github.com/DeRootty/maGNUx/commit/bd6ef4f6b8bd08e2ba6042c7fe0e556abefce6c1). La cola de 383 fragmentos está agotada; no se certifica la edición. Estados: abierto, parcial, implementado pendiente de prueba, verificado; no se identifica verificación estructural con fidelidad lingüística ni evidencia experimental.

| ID | Trabajo | Estado / evidencia |
|---|---|---|
| GCC-R01.01 | Traducción íntegra informativa GPLv3 | Publicada: [cuatro partes](manual/gpl-informativa.md), original inglés intacto; revisión humana y cotejo pendientes. |
| GCC-R01.02 | Recuperación y cotejo de índices | Cobertura HTML oficial consolidada: [índices principales](manual/indices-html/README.md), 7269 ocurrencias, 6677 claves por categoría, cero filas sin destino español. Concordancia literal preservada; revisión lingüística de claves conceptuales y precisión semántica pendientes. |
| GCC-R01.03 | Auditor de navegación | Implementado: [3128697f](https://github.com/DeRootty/maGNUx/commit/3128697f22ea13e0f9ad91ba03fb563df3d4ec97); ejecución [47532005670](https://github.com/DeRootty/maGNUx/actions/runs/47532005670), selftest superado; 6613 referencias Git verificadas, 70 incertidumbres globales, 51 en GCC; cero roturas notificadas. |
| GCC-R01.04 | Cotejo bilingüe integral | Parcial: control estructural 383/383 sin incidencias y muestra 0365–0367, 0369, 0382–0383; falta cotejo bilingüe completo. |
| GCC-R01.05 | Atribuciones y condiciones GFDL 4 A–O | Parcial: [matriz de auditoría](manual/auditoria-gfdl.md), historial y aviso de modificaciones ajustados; confirmación de autoría y cotejo integral pendientes. |
| GCC-R01.06 | Refundición de protocolo | Publicado: [protocolo vigente](protocolo.md) y [archivo histórico](protocolo-historico.md). |
| GCC-R01.07 | Refundición de 208 fichas | Parcial: [catálogo consolidado](../../../notas/gcc/catalogo-fichas.md), 208 IDs preservados; revisión sustantiva pendiente. |
| GCC-R01.08 | Índice transversal de aplicabilidad | Parcial: [matriz inicial](../../../notas/gcc/indice-aplicabilidad.md); clasificación exhaustiva y validación pendientes. |
| GCC-R01.09 | Certificación de edición | Bloqueado hasta completar controles y revisión humana. |

## Evidencia del corte inicial

383 entradas consecutivas sin duplicados; 136 fichas comunes y 72 Gentoo; cinco cuadernos sincronizados. Índices previos: 6443 ocurrencias / 5962 claves. Auditoría [47525535388](https://github.com/DeRootty/maGNUx/actions/runs/47525535388): 6585 incertidumbres notificadas, 6540 en GCC, de ellas 6125 HTTP 429; cero roturas confirmadas en las líneas de incidencia analizadas. No se afirma que todas las anclas funcionen. No se ejecutan ensayos técnicos ni se alteran postulados del manifiesto.

## Segunda comprobación de navegación

Ejecución 47532005670: 299 Markdown analizados, 10514 enlaces, 6613 referencias Git satisfactorias, 478 URL externas únicas. 70 incertidumbres frente a 6585; 51 en GCC frente a 6540. La ejecución sigue siendo no satisfactoria por incertidumbres; no hay roturas confirmadas en las líneas de incidencia. Se mantiene la comprobación de anclas externas, protocolos y DNS; no se suprimen advertencias para certificar artificialmente.

## Control estructural repetible

Se añade [auditor de corpus](../../../../scripts/audit-gcc-corpus.py) y [flujo independiente](../../../../.github/workflows/gcc-corpus-audit.yml): compara los 383 IDs, cabeceras, intervalos y destinos con la exportación inmutable; inventaría candidatos de discrepancia entre marcadores explícitos de Texinfo y comentarios Markdown por destino. No certifica equivalencia de índices ni prosa; los candidatos requieren revisión. También se corrige el tratamiento de raíces de revisiones Git y se formatean literales de archivo/registro para evitar falsos enlaces. Las pruebas y auditorías se consideran pendientes hasta inspeccionar sus ejecuciones.

## Evidencia del auditor estructural

[47533151983](https://github.com/DeRootty/maGNUx/actions/runs/47533151983) superado; artefacto JSON histórico ID `15937659845` (su URL directa devolvió HTTP 404 en la auditoría posterior; consultar el registro de la ejecución enlazada). 383 filas y fragmentos, 0 incidencias estructurales, 6445 marcadores explícitos de cola, 1 candidato ausente (FDL, GNU Free Documentation License) y 0 candidatos Markdown adicionales. Se restaura el marcador y se consolida el índice con el suplemento y colaboradores. Se solicita nueva comprobación mediante push; no se afirma su resultado antes de inspeccionarlo.

## Cierre de cobertura de índices GCC-R01.02

[Concordancia oficial](manual/indices-html/README.md) y [evidencia](manual/indices-html/verificacion.json) publicadas. Generación inicial [47555069231](https://github.com/DeRootty/maGNUx/actions/runs/47555069231); mejora de correspondencias por nodos [47555226093](https://github.com/DeRootty/maGNUx/actions/runs/47555226093), éxito. 7269 filas con enlaces originales únicos, mismo orden y mismas claves en ambas ejecuciones, 7138 enlaces a nodos, 128 a secciones numeradas y tres anexos. Recuento de filas Markdown y JSON contrastado. Cero destinos sin resolver, no equivale a certificar la correspondencia semántica de cada término ni la traducción de claves naturales. No hay nuevos ensayos ni se modifican cuadernos o arquitectura. Se conserva el programa GCC-R01.04/05/07/08/09 abierto.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../README.md)

<!-- magnux:navigation:end -->
