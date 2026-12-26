# Informe de enlaces Markdown

> [🏠 Inicio](README.md)

## AX-06 — Rectificación del grafo y referencias, 26-12-2026

**Base:** [ad1743dc](https://github.com/DeRootty/maGNUx/commit/ad1743dc3c80693dbf9a2004def67038aca17e38), cierre de AX-05. Se ejecutaron sin cambios los generadores y auditores versionados, con Python y las dependencias fijadas en los workflows. El clone completo permite resolver también las referencias Git históricas. Se mantienen los tres controles separados: grafo de navegación, integridad interna y disponibilidad externa HTTP.

| Comprobación | Base AX-05 | Tras regenerar (antes de incorporar esta memoria de seguimiento) |
|---|---:|---:|
| Markdown versionados y alcanzables desde raíz | 1080/1080 | 1080/1080 |
| Huérfanos | 0 | 0 |
| Retorno a raíz (incluida la raíz) | 1079 | 1079 |
| Sin retorno directo obligatorio a raíz | 739 | 0 |
| Sin retorno obligatorio al índice padre | 136 | 0 |
| Sin entrada desde índice padre | 125 | 0 |
| Relaciones dirigidas | 8259 | 10002 |
| Destinos internos correctos | 12383 | 14126 |
| Anclas internas correctas | 4685 | 4685 |
| Referencias Git correctas | 14440 | 14440 |
| Roturas / incertidumbres internas | 0 / 0 | 0 / 0 |

El único original exento de retorno en texto es [Funding Free Software](docs/laboratorios/gentoo/aula-gcc/manual/originales/Funding-Free-Software.md); se inspeccionó su blob intacto `bec1a5948580039500e97ad88715c1d47ac3d09b`. Conserva entrada desde su padre y catálogo. El generador exigía actualizar 746 documentos; `--apply` produjo esas 746 modificaciones de navegación, incluido TREE.md. Se verificó que, aparte de TREE y las dos correcciones de enlaces descritas abajo, el contenido anterior y posterior es idéntico al eliminar los bloques generados y normalizar únicamente el espacio terminal. No hubo bajas, altas ni renombres. Esta memoria de seguimiento añade sus propias referencias; los recuentos se contrastarán en la comprobación del corte publicado.

**HTTP:** la [ejecución sobre la base](https://github.com/DeRootty/maGNUx/actions/runs/51988241567) conservó 9886 ocurrencias HTTP correctas, dos roturas (404) y 3215 inciertas. No se declaran resueltas las incertidumbres de servidor, DNS, certificados o acceso sin una comprobación suficiente. Las dos referencias rotas de la base se sustituyeron por destinos localizados y contrastados, no por una supresión de información:

- [KernelPanicShut](docs/arquitectura/kernel-panic-shut.md): el acceso HTML `https://www.gnu.org/software/grub/manual/grub/html_node/Authentication-and-authorisation.html` devolvió 404. La [referencia oficial GNU GRUB, manual PDF](https://www.gnu.org/software/grub/manual/grub/grub.pdf) contiene el apartado de autenticación y autorización (19.1 en la edición 2.12 consultada). Se conserva la exigencia de fijar la versión para el ensayo; no se acredita un mecanismo de arranque.
- [capget(2)](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/capget.md): se conserva literalmente la URL histórica de man-pages (404) en el original y en una nota editorial; se utiliza el [espejo de libcap en Gitiles](https://kernel.googlesource.com/pub/scm/libs/libcap/libcap.git/), identificado como réplica del repositorio upstream que documenta el README de libcap 2.53. No se modifica la traducción semántica ni el original roff. El control de hashes del cotejo histórico sigue refiriéndose a su revisión identificada, no a una nueva certificación lingüística.

La rectificación previa de NA-0076 ya resolvió el ancla listns y las referencias a dos archivos ausentes en la revisión kernel base, como confirma la auditoría interna de esta base y la reducción de 404 de cuatro a dos. La auditoría estructural GCC local recorre 383/383 bloques, 0 incidencias y 0 candidatos en ambos sentidos de marcadores; no repite el cotejo bilingüe. El control externo futuro sigue abierto en T-005: no se acredita la disponibilidad universal de todos los destinos ni se ocultan fallos. [Nota AX-06](docs/notas/notas-del-asistente.md#na-0082--ax-06-navegación-integral-y-regresión-documental) y [política de navegación](docs/NAVIGATION.md).


## Pulido técnico — 6 de diciembre de 2026

Base examinada: [35395a42](https://github.com/DeRootty/maGNUx/commit/35395a42d7e9fb7fd8ab7d1f4b61876a46ad6ac7). La [auditoría del grafo](https://github.com/DeRootty/maGNUx/actions/runs/47669448875) detectó el árbol desactualizado y falta de retorno directo a la raíz en el artículo de testigos, aunque los 332 Markdown eran alcanzables y no había huérfanos. La [auditoría de enlaces](https://github.com/DeRootty/maGNUx/actions/runs/47669448876) no detectó roturas confirmadas; registró 279 ocurrencias HTTP inciertas, de las cuales 261 eran nombres de archivos interpretados como URLs por escapes literales de las comillas de código en TREE.md. Se rectifica el generador, no se excluye el árbol del auditor; se exige un bloque literal de código, catálogo completo y ausencia de HTTP espurio en la generación. Las otras 18 ocurrencias correspondían a respuestas HTTP 403 o 429 de servidores externos; deben conservarse y contrastarse, no declararse resueltas.

La comprobación técnica se separa de la disponibilidad externa y de la revisión intelectual. Los resultados del [grafo](https://github.com/DeRootty/maGNUx/actions/workflows/document-graph.yml), [enlaces](https://github.com/DeRootty/maGNUx/actions/workflows/navigation-audit.yml) y [corpus GCC](https://github.com/DeRootty/maGNUx/actions/workflows/gcc-corpus-audit.yml) se consultan por revisión. Los trabajos de navegación interna no dependen de la disponibilidad HTTP; los errores confirmados y las incertidumbres externas permanecen visibles en su control independiente. No se acredita la implementación de Zalty OS, el funcionamiento de los prototipos ni la fidelidad conceptual/lingüística por superar las pruebas documentales. No se alteran los postulados o los testimonios de autor.


**Resultado de la revisión:** [ejecución 47679055848](https://github.com/DeRootty/maGNUx/actions/runs/47679055848), éxito. 332/332 Markdown alcanzables, cero huérfanos, 3045 relaciones dirigidas, 331 retornos contando la raíz (excepción invariante protegida); segunda generación sin cambios. Inventario de 461 rutas (379 archivos y 82 directorios), bloque literal comprobado y catálogo completo. Auditor interno: 26677 ocurrencias analizadas, 3967 destinos internos, 589 anclas, 14170 referencias Git, 5 esquemas mailto sintácticamente válidos; cero roturas o incertidumbres internas. 7946 ocurrencias HTTP omitidas en esa prueba, pendientes del control externo separado. Las cifras corresponden a la rama de revisión y pueden variar con las referencias adicionales de este informe.

## Auditoría reproducible — 2 de diciembre de 2026

Se incorpora el [verificador de navegación](scripts/audit-navigation.py) y su [workflow de GitHub Actions](.github/workflows/navigation-audit.yml). El inventario previo al cambio contiene 229 documentos Markdown. Esta prueba amplía la revisión de rutas con análisis de Markdown y HTML, enlaces por referencia, anclas y solicitudes HTTP a destinos externos. La evidencia de ejecución y su alcance se consultan en [Actions](https://github.com/DeRootty/maGNUx/actions/workflows/navigation-audit.yml), en los logs y el artefacto JSON de cada ejecución. La incorporación de la herramienta por sí sola no acredita resultados ni cobertura funcional del navegador. Se conservan las incertidumbres (bloqueos HTTP, anclas dinámicas, formatos no comprobables) y no se modifican automáticamente los destinos. La ejecución de la auditoría anterior y las correcciones se conservan debajo.

## Actualización — 2 de diciembre de 2026

Auditoría de navegación contra el árbol completo de master en el corte `45e29316ea4f8684b287b67a8ebdcd892c2a9410`. Se revisaron los índices principales, documentos recientes de Zalty, índices de arquitectura, identidad, manifiesto, laboratorios, GCC y una muestra de documentación técnica. Se localizaron 14 enlaces relativos a `docs/research00.md`, ausente tras la refundición documental, repartidos en siete archivos de `docs/init_pid1/` y `docs/kernel/`. Se redirigieron a `docs/arquitectura/06-capas-posix.md`, destino de absorción identificado en `docs/legacy/README.md`. Se añadieron enlaces recíprocos de referencia entre la arquitectura POSIX, los índices técnicos y la reingeniería de Zalty. Se comprobó una muestra de anclas internas. El alcance es parcial: no se auditaron todos los 229 Markdown ni todas las URLs externas, referencias históricas, anclas o el sitio web externo. No se modifican postulados ni código.

## Actualización — 29 de noviembre de 2026

Se inspeccionaron 48 archivos Markdown (portadas principales, manual GCC y notas, manifiesto, arquitectura e identidad), con 656 enlaces relativos a archivos o directorios comprobados contra el árbol completo de master en el corte f3db467. No se detectaron destinos inexistentes en la muestra; no se verificaron todas las anclas, URLs externas ni el conjunto de 206 archivos Markdown. Se actualizaron puntos de continuación históricos de las secciones 3.4–3.8 y 3.14, así como las portadas y el árbol. Véase [auditoría de publicación y ramas](docs/gestion-ramas.md). La comprobación no valida fidelidad de traducción ni implementación.

## Revisión histórica PR #47

Se revisó el PR de refundición documental `docs/nav-final-candidate` contra `master`.

## Incidencias encontradas y corregidas

| Incidencia | Estado |
|---|---|
| `docs/README.md` enlazaba `init_ID` como si estuviera dentro de `docs/`; el archivo real está en la raíz como `initID.MD`. | Corregido a `../initID.MD`. |
| `docs/arquitectura/README.md` enlazaba `initID.MD` con ruta incorrecta. | Corregido a `../../initID.MD`. |
| `docs/manifesto/README.md` enlazaba `notasAut.md`, archivo no presente en la rama. | Retirado de la navegación. |
| `docs/legacy/README.md` mencionaba `notasAut.md`, archivo no presente en la rama. | Retirado del mapa. |
| `docs/README.md` enlazaba `tinetsys.md`, archivo no presente en la rama. | Retirado de la navegación principal. |

## Cambio de criterio posterior

Tras la revisión inicial, se cambió el criterio de integración:

```text
antes: documentos nuevos + corpus antiguo como desarrollo profundo enlazado
ahora: documentos nuevos como lectura única + corpus antiguo absorbido conceptualmente
```

Por tanto, los índices principales ya no deben empujar al lector hacia documentos duplicados como ruta alternativa. Los documentos históricos pueden permanecer durante la transición, pero la lectura recomendada debe pasar por los documentos nuevos.

## Absorción profunda ya realizada

### Bloque manifiesto

| Documento nuevo | Conceptos absorbidos |
|---|---|
| `docs/manifesto/01-manifiesto.md` | GNU/GPL, Linux como giro tangencial a Unix, control/operación, identidad estructural, droide/dron, IA sistémica y KSIA Plasma como horizonte subordinado. |
| `docs/manifesto/02-hipotesis-central.md` | Soberanía sistémica, entidades sistematizadas, contrato OS, metadistribución de paso, continuidad Unix y legitimidad del arranque. |

### Bloque propuesta técnica

| Documento nuevo | Conceptos absorbidos |
|---|---|
| `docs/propuesta-tecnica/00-resumen-ejecutivo.md` | Alcance evaluable del prototipo, componentes mínimos, entregables, fuera de alcance, criterios de aceptación y hoja de ruta. |
| `docs/propuesta-tecnica/01-xgnuped-spec.md` | HostID/xGNUpeD como contrato técnico: estructuras C, fuentes de datos, salida TOML, interfaz mínima, códigos de retorno e integración con Dernel. |
| `docs/propuesta-tecnica/02-dernel-spec.md` | Dernel como contrato técnico de licencia operativa: política, modos, estructuras, decisiones, reportes TOML y criterios de aceptación/rechazo. |

### Bloque identidad

| Documento nuevo | Conceptos absorbidos |
|---|---|
| `docs/identidad/07-xgnuped.md` | xGNUpeD, identidad distributiva, asociativa, conmutativa y comunicativa. |
| `docs/identidad/08-trilobytes.md` | Trilobytes, Logon, Login, legitimación orgánica y coherencia de sesión. |
| `docs/identidad/09-dernel.md` | Dernel, ZaltID, licencia operativa, contrato operativo y relación con systemd. |
| `docs/identidad/10-host-guest.md` | Host, Guest, VMKZ, VMDZ, bypass y plano delegado. |
| `docs/identidad/11-root-dominios.md` | hroot, croot, droot, admin, init_ID, contrato administrativo y dominios de autoridad. |

### Bloque arquitectura

| Documento nuevo | Conceptos absorbidos |
|---|---|
| `docs/arquitectura/03-estratos.md` | ROOT, COMM, ADMIN, control/operación y dominios estructurales. |
| `docs/arquitectura/04-inicio-sistema.md` | Arranque temprano, protosistema raíz, initramfs, seL4, Hurd e init_ID. |
| `docs/arquitectura/05-bus-arranque.md` | Kommu, identidad comunicativa, `/boot/metal`, `/run/maGNUx`, nodos técnicos/semióticos y hardware futuro. |
| `docs/arquitectura/06-capas-posix.md` | Linux como kernel modelo, carga del kernel, POSIX, init tradicionales, systemd, OpenRC, runit, dinit, sysVinit y hacks al kernel. |

## Pendientes históricos del PR #47 (no constituyen el estado vigente)

1. absorber en profundidad el bloque `filosofia/`;
2. decidir si los documentos históricos absorbidos se conservan sin enlazar, se mueven a archivo o se eliminan;
3. validar automáticamente todos los enlaces Markdown;
4. revisar que la descripción del PR refleje el nuevo criterio de absorción, no solo integración.