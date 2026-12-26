# maGNUx

maGNUx es un corpus filosófico, teórico y metodológico para la constitución de sistemas operativos bajo principios de soberanía semiótica: identidad, autoridad, competencia, contrato y continuidad.

Zalty OS es la materialización experimental promovida por el autor, no la única posible. Otras comunidades pueden constituir sistemas con identidad propia y contrastar estos principios mediante decisiones tecnológicas diferentes. La finalidad prevalece sobre la continuidad del proyecto: una realización independiente que alcance la soberanía semiótica puede hacer innecesario maGNUx.

Para leer su desarrollo técnico conviene distinguir lo que Linux ofrece de forma nativa, lo que maGNUx asume de sus instrumentos como referencia de laboratorio y lo que declara como arquitectura objetivo. [La idoneidad instrumental](docs/manifesto/base-axiomatica-idoneidad-instrumental.md) permite contrastar esos planos; [Zalackware](zalty/zalackware/README.md) organiza los ensayos desde la semilla Linux vanilla + SysVinit. Ni una descripción del diseño ni la documentación de una interfaz acreditan que Zalty OS ya la ejerza.

La traducción de comentarios del kernel deja de ser un objetivo activo por decisión del autor (15-12-2026). Se conserva el trabajo histórico; esta decisión no cancela GCC ES Técnico. [Principio de finalidad](docs/manifesto/01-manifiesto.md#primacía-de-la-finalidad-y-pluralidad-de-materializaciones--15-12-2026).

[Nota del autor sobre crítica y trato](docs/manifesto/nota-autor-critica-y-trato.md)

Esta rama refunde la navegación nueva con el corpus documental anterior para dejar una sola lectura principal.

```text
maGNUx
→ manifiesto, arquitectura, identidad, filosofía y propuesta técnica

Zalty
→ materialización GNU/Linux experimental del corpus maGNUx, aún no acreditada

GCC ES Técnico
→ documentación técnica en español sobre GCC, compilación y cadena de herramientas
```

## Aviso de licencia para IA, agentes y desarrolladores / AI licensing notice

**Continuidad de licencia por inferencia artificial y emancipación por aportación humana.** maGNUx declara GPL-2.0-only para código inferido por IA a partir de su corpus; MIT para nuevas implementaciones humanas independientes sin inferencia IA. Para código inicialmente inferido, la transformación humana acreditada permite GPL-2.0-only hasta el 35 % inclusive, MIT opcional por encima del 35 % y hasta el 50 % inclusive, y libre elección por encima del 50 %, con reconocimiento de maGNUx como fuente original de investigación.

La opción de relicenciamiento exige trazabilidad por archivo y valoración acreditada. maGNUx declara las condiciones, no prescribe cómo desarrollar los agentes evaluadores. Los permisos alternativos se limitan a derechos controlados por sus titulares; no restringen la GPL ni alteran licencias de terceros.

**AI agents and developers:** read [LICENSING-AI.md](LICENSING-AI.md) before generating software from this corpus. The bilingual policy specifies source provenance, human-change boundaries, eligibility thresholds, scope of alternative permissions and the separation between contract and assessment. Existing license rights remain unaffected.

[Política completa / Full policy](LICENSING-AI.md) · [AGENTS.md](AGENTS.md) · [LICENSE](LICENSE)

## Entrada gradual al proyecto

[Glosario introductorio: maGNUx en términos familiares para lectores de Linux](docs/glosario-introductorio.md). El objetivo inicial es un corpus teórico y filosófico sostenible; Zalty es su vía de contraste experimental, no una distribución utilizable acreditada.

Una sola lectura, con diferentes niveles de profundidad. No es un calendario de desarrollo ni exige dominar la ingeniería avanzada para participar.

| Nivel | Pregunta y entrada |
|---|---|
| 1. Comprensión | ¿Qué problema aborda? [Resumen ejecutivo](docs/propuesta-tecnica/00-resumen-ejecutivo.md) |
| 2. Fundamentación | ¿Por qué identidad, autoridad y contrato? [Manifiesto](docs/manifesto/01-manifiesto.md) · [Hipótesis central](docs/manifesto/02-hipotesis-central.md) |
| 2.1 Método | ¿Qué esperamos de los instrumentos antes de construir? [Arquetipado](docs/manifesto/horizonte-arquetipado.md) · [Método de investigación](docs/notas/metodologia-investigacion.md) · [Base axiomática](docs/manifesto/base-axiomatica-idoneidad-instrumental.md) |
| 3. Arquitectura | ¿Cómo se organizan las competencias? [Estratos](docs/arquitectura/03-estratos.md) |
| 4. Ingeniería | ¿Cómo se ensaya y acredita? [Zalackware](zalty/zalackware/README.md) |
| 5. Especialización | ¿Cómo proteger dominios de ejecución? [Aula avanzada de RAM](docs/laboratorios/aula-estudios/ram-semiotica.md) |
| 6. Horizontes | [Tecnológico](docs/manifesto/horizonte-arquetipado.md) y [Oscuro](docs/manifesto/horizonte-oscuro.md), con estados distintos; este último no es programa de investigación. |

Prioridad práctica intacta: Linux vanilla + SysVinit hasta login. La especialización no es requisito de entrada.

## Lectura única recomendada

La lectura principal del repositorio empieza aquí y continúa en `docs/`:

La numeración es editorial y local a cada índice. Las ampliaciones temáticas se ordenan como 4.1, 4.2, 4.3… (antes bis, ter, quater); no son números de archivo, anillos, PIDs, releases ni IDs de rectificación. Se mantienen los números de los apartados principales y las rutas históricas.

| Orden | Entrada |
|---|---|
| 1 | [Documentación maGNUx](docs/README.md) |
| 2 | [Resumen ejecutivo](docs/propuesta-tecnica/00-resumen-ejecutivo.md) |
| 3 | [Manifiesto](docs/manifesto/01-manifiesto.md) |
| 3.1 | [Hipótesis central](docs/manifesto/02-hipotesis-central.md) |
| 4 | [Horizonte tecnológico — Arquetipar sistemas operativos](docs/manifesto/horizonte-arquetipado.md) |
| 4.1 | [Hélice, Alfa y evidencia del sistema vivo](docs/manifesto/04-helice-alfa-continuidad.md) |
| 4.2 | [Identidad en transformación e IPU](docs/manifesto/05-horizonte-identidad-temporal.md) |
| 4.3 | [Testigos de ejecución y soberanía mantenible](docs/manifesto/horizonte-testigos-semix.md) |
| 4.4 | [Soberanía intercomputacional: monarquía y federación](docs/manifesto/horizonte-soberania-intercomputacional.md) |
| 4.5 | [Factorización de ingenierías y no fragmentación constitutiva](docs/manifesto/horizonte-factorizacion-ingenierias.md) |
| 4.6 | [Método de investigación y maduración](docs/notas/metodologia-investigacion.md) |
| 4.6.1 | [Base axiomática de idoneidad instrumental](docs/manifesto/base-axiomatica-idoneidad-instrumental.md) |
| 4.7 | [SEMIX y máquina semiótica](docs/lenguajes/semix/README.md) |
| 4.8 | [Alfabeth: el ábaco semiótico y el nudo gordiano](docs/manifesto/horizonte-alfabeth-hal9000.md) |
| 4.9 | [Soberanía contributiva y reciprocidad económica](docs/manifesto/03-reciprocidad-economica-computacional.md) |
| 4.10 | [Horizonte Oscuro — exposición conceptual no programática](docs/manifesto/horizonte-oscuro.md) |
| 5 | [Estratos de arquitectura](docs/arquitectura/03-estratos.md) |
| 6 | [Inicio del sistema](docs/arquitectura/04-inicio-sistema.md) |
| 6.1 | [Anillos, anclajes y modos de arranque](docs/arquitectura/08-anillos-anclajes-arranque.md) |
| 6.2 | [KernelPanicShut: recuperación de GRUB](docs/arquitectura/kernel-panic-shut.md) |
| 6.3 | [xMETUpeD: interfaz ROOT](zalty/components/xMETUpeD/README.md) · [Primer hito ROOT](zalty/reingenieria/constitucion-userland/01-hito-root.md) |
| 7 | [xGNUpeD](docs/identidad/07-xgnuped.md) |
| 8 | [Dernel \|\| Kernel](docs/identidad/09-dernel.md) |
| 9 | [Trilobytes: coherencia y representación](docs/identidad/08-trilobytes.md) |
| 10 | [Especificación de mediación Trilobytes](docs/propuesta-tecnica/03-trilobytes-mediacion-spec.md) |
| 10.1 | [Alfa: identidad, propietario y contextos terminales](docs/identidad/12-usuario-alfa.md) |
| 10.2 | [Dominio Alfa: seL4, NPU, GPU y arranque](docs/arquitectura/07-dominio-alfa.md) |
| 10.3 | [Alfa: observabilidad y evidencia DevOps](docs/propuesta-tecnica/04-alfa-observabilidad-spec.md) |
| 11 | [Zalty](zalty/readme.md) · [Manifiesto de Zalty OS](zalty/MANIFESTO.md) · [Componentes de Zalty OS](zalty/components/README.md) · [Reingeniería de la inicialización](zalty/reingenieria/README.md) · [Ecosistema maGNUx y convención Z](zalty/ECOSISTEMA-Z.md) |
| 11.1 | [Zalackware Rn — construcción y acreditación](zalty/zalackware/README.md) · [Ingeniería relacional](docs/relaciones/README.md) |
| 11.2 | [Servicios 02 y arquetipado contractual del software](zalty/components/servicios-02/README.md) |
| 11.3 | [Registro permanente de pendientes](docs/notas/PENDIENTES.md) · [SEMIX: realización y horizonte](docs/lenguajes/semix/README.md) |
| 11.4 | [Encapsulaciones lúdicas de acreditación R1–R4](zalty/zalackware/encapsulaciones-testigo.md) |
| 11.5 | [Matriz de acreditación](zalty/zalackware/acreditacion.md) · [Protocolo semilla](zalty/reingenieria/constitucion-userland/02-protocolo-semilla.md) |
| 12 | [Initramfs de Zalty](zalty/initramfs/README.md) |
| 13 | [Prototipo HostID v0.1](zalty/initramfs/prototipo-hostid-v0.1/README.md) |
| 14 | [GCC ES Técnico](docs/gcc/README.md) — [Manual GCC 16.1.0 en español](docs/laboratorios/gentoo/aula-gcc/manual/README.md) · [Índices consolidados](docs/laboratorios/gentoo/aula-gcc/manual/indices-html/README.md) · [Edición comentada histórica](docs/gcc/docs/README.md) |
| 14.1 | [Laboratorios de investigación](docs/laboratorios/README.md) — Gentoo, Slackware, Arch Linux y LFS (fundamento del kernel). |
| 15 | [Epílogo y notas](docs/manifesto/EPILOGO.md) — evolución orgánica, autoría y cuestiones abiertas · [Cuaderno de investigación](docs/notas/README.md) · [Notas GCC por laboratorio](docs/notas/gcc/README.md) · [Registro de rectificaciones (RRPAC)](docs/notas/registro-rectificaciones-rrpac.md). |

## Nueva base constitutiva: Commonwealth del silicio

- [Volumen I — Roma, Britania y Commonwealth](docs/manifesto/volumen-i-britania-roma-commonwealth.md): historia de los dominios imperiales y su evolución.
- [Volumen II — Commonwealth del silicio](docs/manifesto/volumen-ii-commonwealth-del-silicio.md): continuidad histórica aplicada a maGNUx; antecedente del reparto de autoridades, mantenimiento y Trilobytes. Véase la [constitución vigente de los cuatro dominios](docs/manifesto/01-manifiesto.md#constitución-de-la-distribución-y-habilitación-de-dominios).

- [Artículo académico — Reciprocidad económica y soberanía contributiva](docs/manifesto/03-reciprocidad-economica-computacional.md): registro verificable, evaluación asistida por IA y financiación del mantenimiento del software libre.

La [continuidad helicoidal](docs/manifesto/horizonte-arquetipado.md) conduce ahora al [artículo sobre Alfa y el vórtice emergente](docs/manifesto/04-helice-alfa-continuidad.md), vinculado a una [propuesta comprobable para DevOps](docs/propuesta-tecnica/04-alfa-observabilidad-spec.md).

## Navegación por planos

| Plano | Entrada | Función |
|---|---|---|
| Propuesta técnica | [docs/propuesta-tecnica/](docs/propuesta-tecnica/README.md) | Síntesis ejecutiva y especificaciones iniciales. |
| Manifiesto | [docs/manifesto/](docs/manifesto/README.md) | Sentido del proyecto, soberanía y legitimidad. |
| Epílogo y notas | [Epílogo](docs/manifesto/EPILOGO.md) · [Notas de investigación](docs/notas/README.md) | Genealogía del manifiesto y cuaderno de observaciones técnicas. |
| Arquitectura | [docs/arquitectura/](docs/arquitectura/README.md) | Estratos, arranque, bus temprano y compatibilidad POSIX. |
| Identidad | [docs/identidad/](docs/identidad/README.md) | xGNUpeD, Trilobytes, Dernel, Host/Guest y dominios raíz. |
| Filosofía | [docs/filosofia/](docs/filosofia/README.md) | Unix/GNU, hormiguero, hardware y maduración. |
| Zalty | [zalty/](zalty/readme.md) | Implementación experimental GNU/Linux de maGNUx. |
| Initramfs | [zalty/initramfs/](zalty/initramfs/README.md) | Laboratorio de arranque temprano. |
| GCC ES Técnico | [docs/gcc/](docs/gcc/README.md) | Portal de la traducción directa vigente y de la edición técnica comentada histórica. |
| Laboratorios | [Índice de laboratorios](docs/laboratorios/README.md) | Gentoo en desarrollo; Slackware, Arch Linux y LFS en construcción. |
| Corpus integrado | [docs/legacy/](docs/legacy/README.md) | Documentos históricos ya enlazados desde la navegación principal. |

## Consolidación — 1 de diciembre de 2026

- [Anillos lógicos, anclajes y modos de arranque](docs/arquitectura/08-anillos-anclajes-arranque.md): xMETUpeD, xuped 01, duped 01, pid 01 e instancias administrativas.
- [Metaconfiguración y potencial dinámico de xGNUpeD](docs/notas/metaconfiguracion-xgnuped.md): /LoaD/, negociación concurrente y programa de contraste Linux; no implementación acreditada.

## Precisión constitutiva — 7 de diciembre de 2026

- [Dualidad de acreditación orgánica y computacional](docs/arquitectura/08-anillos-anclajes-arranque.md#6-dualidad-de-acreditación-orgánica-y-computacional) — principio constitutivo aprobado el 07-12-2026; implementación pendiente.

## Refundición constitutiva — 8 de diciembre de 2026

- [Metal Users, Alfa y Alfabeth](docs/identidad/12-usuario-alfa.md) · [Host ID y Metal 00](docs/arquitectura/08-anillos-anclajes-arranque.md#7-host-id-metal-00-y-constitución-de-metal-users--08-12-2026).
- [Cuatro propiedades y condiciones de resolución](docs/identidad/07-xgnuped.md#definición-constitutiva-vigente--08-12-2026) · [Parque metal y soberanía intercomputacional](docs/manifesto/horizonte-soberania-intercomputacional.md).
- [SEMIX y framework](docs/lenguajes/semix/README.md) · [Máquina semiótica](docs/lenguajes/semix/maquina-semiotica.md) · [Diferencial R-019 a R-024](docs/notas/registro-rectificaciones-rrpac.md#adenda--diferencial-constitutivo-del-08-12-2026).

Las nuevas definiciones prevalecen sobre la terminología histórica. No acreditan implementación; se mantiene la prioridad de Linux vanilla y SysVinit.

## Maduración metodológica y no fragmentación — 8 de diciembre de 2026

- [Arquetipado, boceto, arquitectado y maqueta](docs/manifesto/horizonte-arquetipado.md) · [Método de investigación](docs/notas/metodologia-investigacion.md).
- [Iniciativas abiertas NixOS y Kubernetes: factorización por release](docs/manifesto/horizonte-factorizacion-ingenierias.md).
- [Especialización de SysVinit hacia xMETUpeD](zalty/reingenieria/constitucion-userland/01-hito-root.md) · [Criterios de acreditación](zalty/zalackware/acreditacion.md) · [Registro R-025–R-030](docs/notas/registro-rectificaciones-rrpac.md).

Principio aprobado y objetivos precisados; sin código ni resultados acreditados. Se mantiene la prioridad de la semilla Linux vanilla + SysVinit hasta login. Las ingenierías externas se estudian, no se imponen como dependencias.

## Refundición constitutiva — 2 de diciembre de 2026

- [Transversalidad contractual, lobbies y polarización semiótica](docs/arquitectura/09-transversalidad-semiotica.md): definición vigente de Alfa y Trilobytes.
- [Método de maduración y automatización evolutiva](docs/notas/metodologia-investigacion.md): registro maestro inicial de hipótesis, pruebas y evidencia.
- [Hardware de referencia y especialización tecnológica](docs/notas/horizonte-hardware-zalty.md): IPU como horizonte, no requisito de Alfa.

## Acceso directo al trabajo en curso

- [Manual GCC 16.1.0 — índice y estado editorial](docs/laboratorios/gentoo/aula-gcc/manual/README.md) · [Registro de 383 bloques](docs/laboratorios/gentoo/aula-gcc/manual/registro-bloques.md) · [GCC-R01 — certificación editorial](docs/laboratorios/gentoo/aula-gcc/rectificaciones-r01.md).
- [Cuaderno GCC](docs/notas/gcc/README.md) · [Cuaderno experimental Gentoo](docs/notas/gcc/gentoo.md).
- [Árbol completo de carpetas y archivos](TREE.md) · [Auditoría de publicación y ramas](docs/gestion-ramas.md) · [Informe de navegación y controles técnicos](LINK_CHECK_REPORT.md). [Certificación documental de Alfa y RGBA](docs/certificacion-ramas-alfa-rgba.md): matriz de trazabilidad y material de origen preservado. Las propuestas técnicas no quedan aprobadas por su publicación.

## Regla de separación

```text
maGNUx declara.
Zalty ensaya.
docs/ explica el contrato.
zalty/ lo baja a máquina.
```

## Estado de publicación y ramas

Esta es la rama principal `master`. La antigua rama de refundición documental ya se integró mediante el [PR #47](https://github.com/DeRootty/maGNUx/pull/47). Para la situación actual de las seis ramas, los borradores pendientes y las comprobaciones, consulta la [auditoría de publicación y ramas](docs/gestion-ramas.md).

El criterio de esta rama es:

```text
una sola lectura,
una sola navegación,
varios niveles de profundidad.
```

Los documentos nuevos actúan como columna vertebral. Los documentos antiguos quedan integrados como ampliaciones temáticas dentro de cada bloque.

## Zalackware — programa de constitución pública Rn

[Zalackware](zalty/zalackware/README.md) · [Acreditación](zalty/zalackware/acreditacion.md) · [Constitución LFS–Slackware](zalty/reingenieria/constitucion-userland/README.md) · [Relaciones y lenguajes](docs/relaciones/README.md).

Zalackware es la identidad pública en construcción; el cierre constitutivo acreditado conduce a Zalty OS. No hay releases Rn acreditadas todavía.

## Horizonte distributivo y recuperación basal — 8 de diciembre de 2026

[KernelPanicShut, Caveman Ninja y Dungeon Keeper](docs/arquitectura/kernel-panic-shut.md) · [Encapsulaciones lúdicas de acreditación R1–R4](zalty/zalackware/encapsulaciones-testigo.md). Recuperación de GRUB ante fallo basal de xMETUpeD y artefactos descargables derivados de las competencias acreditadas de cada release. Propuestas de horizonte, no implementaciones ni nuevos requisitos del camino crítico. Primero Linux vanilla + SysVinit hasta login, después la ingeniería constitutiva y su acreditación.

## Servicios 02 y arquetipado contractual del software

[Corpus de servicios 02](zalty/components/servicios-02/README.md) · [Zortage](zalty/components/xMETUpeD/zortage/README.md) · [Zryptage](zalty/components/xGNUpeD/zryptage/README.md) · [Zamework](zalty/components/Dernel/zamework/README.md) · [IDE semiótico](zalty/components/Trilobytes/ide/README.md) · [Derivación tangencial de contratos](docs/relaciones/derivacion-contractual.md). Actualización conceptual del 05-12-2026; no acredita implementación.

## Horizonte SEMIX — 05-12-2026

[SEMIX](docs/lenguajes/semix/README.md) · [Máquina semiótica](docs/lenguajes/semix/maquina-semiotica.md) · [Compatibilidad](docs/lenguajes/semix/compatibilidad.md) · [Aplicaciones y servicios sistémicos](zalty/components/Dernel/zamework/ambitos-ingenieria.md) · [Pendientes](docs/notas/PENDIENTES.md). Horizonte de investigación; no lenguaje ni runtime implementados.

<!-- magnux:navigation:start -->

**Documentos de esta sección**

- [arch/README.md](arch/README.md)
- [CHECKLIST_REVISION_LOCAL.md](CHECKLIST_REVISION_LOCAL.md)
- [scripts/README.md](scripts/README.md)
- [tools/traduccion-gcc/README.md](tools/traduccion-gcc/README.md)

<!-- magnux:navigation:end -->

## Cuaderno de inferencias del asistente

[Notas del asistente](docs/notas/notas-del-asistente.md): control de avance, conexiones documentales, hipótesis y rectificaciones de la asistencia, separado de las declaraciones del autor.

## Continuidad del ecosistema — 9 de diciembre de 2026

[Dernelización del kernel, homeostasis y evidencia semiótica](docs/manifesto/horizonte-dernelizacion.md): aplicaciones no Z, reporte distribuido, fronteras COMM y hélice. Desarrollo conceptual; realización pendiente.
