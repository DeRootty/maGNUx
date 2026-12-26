# Protocolo de traducción y control de integridad — revisión R01

> [Aula GCC](README.md) · [Manual](manual/README.md) · [Programa GCC-R01](rectificaciones-r01.md) · [Protocolo histórico](protocolo-historico.md)

**Estado operativo (05-12-2026):** GCC 16.1.0; cola 0001–0383 agotada. El registro contiene 383 entradas consecutivas, 383 bloques atendidos con texto traducido o metadatos preservados, incluidas traducciones adicionales no oficiales GPLv3 y GFDL, y apéndice provisional. No quedan adjuntos por recibir. La certificación editorial, no la recepción de fragmentos, constituye el siguiente objetivo. Se mantiene la edición anterior comentada como material de estudio independiente.

## Procedimiento vigente

1. Fijar edición, fuente, blob, intervalo, nodo y destino; [exportación inmutable](https://github.com/DeRootty/maGNUx/tree/4e751e8eff013d1260be22681d93c4a4f91bede3) y [registro de bloques](manual/registro-bloques.md). Para unidades previas a 0001 y la sección 3.15, cotejar directamente la etiqueta GCC y los avisos del capítulo.
2. Cotejar Texinfo y HTML oficial, por unidad; prosa completa, términos, literales, opciones, código, tablas, firmas, condiciones, índices y referencias. Distinguir expansión Texinfo, texto publicado, comentario y nota editorial. No corregir silenciosamente el original.
3. Anotar cada incidencia con fuente e intervalo, destino, evidencia, rectificación y revisión. Una muestra satisfactoria no certifica todo el capítulo; conservar diferencias no resueltas.
4. Reconstruir los índices de opciones, atributos y conceptos/símbolos; deduplicar claves sin perder ocurrencias; contrastar todos los marcadores y los índices generados. [Apéndice](manual/indices.md) con [concordancia de todas las filas HTML oficiales](manual/indices-html/README.md) consolidada (7269 ocurrencias) y [suplemento](manual/indices-suplemento.md) histórico; quedan revisión lingüística de claves y cotejo de precisión semántica. Conservar ambos planos, sin sumar recuentos.
5. Preservar licencias, textos invariantes, avisos, atribuciones, historial y textos de cubierta; cotejar traducción adicional GPLv3 publicada y auditar condiciones A–O de GFDL 4. No equiparar GPL de software y GFDL documental.
6. Auditar navegación por Git para referencias propias, HTTP para externas; los resultados inciertos quedan abiertos. Mantener evidencias y no silenciar fallos.
7. Mantener traducción y notas de investigación separadas. Clasificar D/H/P/E; no fabricar pruebas ni extrapolar resultados entre laboratorios.
8. Solo tras completar el cotejo, revisión humana y auditoría documental, certificar una edición concreta mediante commit y registro de aceptación.

**Alcance experimental (AX-05):** la cobertura por bloque o fila de índice, la fidelidad y la certificación de la edición, y la garantía aplicable a una versión del compilador son dictámenes independientes. Cuando se emplee una unidad del manual como referencia de ensayo, identificar el apartado y revisión aplicables y comprobar si las condiciones descritas coinciden con el perfil efectivo; conservar discrepancias y límites según el [método](../../../notas/metodologia-investigacion.md#condicion-documental-ax-05). No se alteran los controles de GCC-R01 ni se declara un cierre editorial.

## Inventario operativo de la cola

El [registro vivo](manual/registro-bloques.md) conserva cada intervalo y blob. Esta tabla deriva de sus 383 filas; los extremos son identificadores de cola, no necesariamente intervalos continuos para un mismo archivo.

| Archivo fuente | Bloques | Primer–último ID |
|---|---:|---|
| `invoke.texi` | 158 | 0001–0170 |
| `cppwarnopts.texi` | 1 | 0035–0035 |
| `cppopts.texi` | 3 | 0075–0077 |
| `cppdiropts.texi` | 1 | 0083–0083 |
| `avr-mmcu.texi` | 2 | 0107–0108 |
| `riscv-ext.texi` | 2 | 0134–0135 |
| `riscv-mcpu.texi` | 1 | 0137–0137 |
| `riscv-mtune.texi` | 1 | 0139–0139 |
| `cppenv.texi` | 1 | 0166–0166 |
| `implement-c.texi` | 4 | 0171–0174 |
| `implement-cxx.texi` | 1 | 0175–0175 |
| `extend.texi` | 132 | 0176–0342 |
| `md.texi` | 35 | 0227–0261 |
| `objc.texi` | 5 | 0343–0347 |
| `compat.texi` | 1 | 0348–0348 |
| `gcov.texi` | 7 | 0349–0355 |
| `gcov-tool.texi` | 1 | 0356–0356 |
| `gcov-dump.texi` | 1 | 0357–0357 |
| `lto-dump.texi` | 1 | 0358–0358 |
| `trouble.texi` | 6 | 0359–0364 |
| `bugreport.texi` | 1 | 0365–0365 |
| `service.texi` | 1 | 0366–0366 |
| `contribute.texi` | 1 | 0367–0367 |
| `funding.texi` | 1 | 0368–0368 |
| `gnu.texi` | 1 | 0369–0369 |
| `gpl_v3.texi` | 4 | 0370–0373 |
| `fdl.texi` | 3 | 0374–0376 |
| `contrib.texi` | 5 | 0377–0381 |
| `gcc.texi` | 2 | 0382–0383 |

Fuera de la cola: frontends.texi (capítulo 1), standards.texi (capítulo 2), introducción y secciones iniciales de invoke.texi, 3.15 y at-file.texi incluido. Véase [recuperación adicional](manual/indices-suplemento.md) y [protocolo histórico](protocolo-historico.md) para procedencia inicial detallada.

## Voz editorial

La traducción usa español técnico de registro impersonal. Para las instrucciones al lector se emplean fórmulas como «utilícese», «se puede» o «es necesario», según el grado de obligación del original, sin alternar entre el tuteo y el tratamiento de usted. Se mantiene la tercera persona cuando el sujeto es GCC, una opción u otro componente. Los literales, el código, las referencias y las advertencias conservan su contenido.

## Terminología de trabajo

| Inglés | Español adoptado |
|---|---|
| front end | frontal |
| back end | backend |
| driver | controlador del compilador |
| compilation proper | compilación propiamente dicha |
| assembler / assembly | ensamblador / ensamblado |
| linker / linking | enlazador / enlace |
| translation unit | unidad de traducción |
| header | cabecera |
| hosted / freestanding | alojado / independiente |
| target | objetivo |
| dump | volcado |
| flag / option | indicador u opción, según contexto |

El [glosario anterior](../../../gcc/docs/90-glosario-tecnico.md) se conserva como apoyo; los términos deben cotejarse con el original y con el uso técnico.

## Automatización y cuadernos

[Motor documental](../../../../tools/traduccion-gcc/README.md): borradores automáticos separados, ejecución de pago solo por configuración explícita. [Cuaderno común](../../../notas/gcc/README.md), [Gentoo](../../../notas/gcc/gentoo.md), [catálogo de fichas](../../../notas/gcc/catalogo-fichas.md) e [índice transversal](../../../notas/gcc/indice-aplicabilidad.md). La refundición debe conservar los IDs, procedencias y distinción documental/experimental. Gentoo activo; Slackware, Arch y LFS reservados. No se ejecutan ensayos nuevos.

El [programa GCC-R01](rectificaciones-r01.md) es el seguimiento de rectificaciones; el historial completo permanece en el [protocolo anterior](protocolo-historico.md).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../README.md)

<!-- magnux:navigation:end -->
