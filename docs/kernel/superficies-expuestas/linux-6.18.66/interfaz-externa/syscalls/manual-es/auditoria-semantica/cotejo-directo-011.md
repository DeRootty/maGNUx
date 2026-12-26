# CD-20261218-011 — Cuotas, atributos de proceso, espacios de nombres, terminales y claves

> [Registro central](cotejo-directo.md) · [Biblioteca española](../README.md) · [Manifiesto SHA-256 y blobs](cotejo-directo-011.json)

**18-12-2026.** 20 páginas canónicas nuevas; 196 de 501 acumuladas (39,12 %). Base: [commit previo](https://github.com/DeRootty/maGNUx/commit/814b615e6f3500b632387b95ba299a5def2c4554). Originales roff fijados de Linux man-pages 6.20. No se repiten páginas de los diez lotes anteriores.

## Procedimiento y alcance

Comparación directa de todos los apartados visibles del original roff y de su traducción, incluida la sinopsis, condiciones, operadores, argumentos, errores, notas e historia. Se conservan las rectificaciones anteriores, los originales y licencias; se corrigen las unidades de sentido deformadas u omitidas. El manifiesto registra las huellas SHA-256 y los blobs Git del texto original, de la traducción previa y de la corregida. Se comprueba el número de secciones (177 en total) y la conservación exacta de los 57 bloques literales de la traducción anterior tras inspección directa del roff. No se ha ejecutado un formateador roff. Las páginas de constantes son páginas canónicas del inventario y se cuentan una sola vez, no como llamadas independientes.

## Correcciones y evidencia

| ID | Traducción / fuente | Discrepancia | Corrección y justificación | Secciones / bloques literales |
|---|---|---|---|---:|
| CD-20261218-011-01 | [Q_XGETQUOTA](../Q_XGETQUOTA.md) / [roff](../original/Q_XGETQUOTA.2const) | Sin desviación grave; consulta y sujeto poco naturales. | Se precisa id, límites y uso actual, con distinción de permisos. | 9 / 4 |
| CD-20261218-011-02 | [Q_GETSTATS](../Q_GETSTATS.md) / [roff](../original/Q_GETSTATS.2const) | Relación con sustitución por procfs mal expresada. | Se conserva retiro en 2.4.22 y destino dqstats; se aclara interfaz sustitutiva. | 9 / 4 |
| CD-20261218-011-03 | [Q_GETINFO](../Q_GETINFO.md) / [roff](../original/Q_GETINFO.2const) | Tiempos de gracia y relleno poco naturales. | Se confirma consulta del archivo de cuotas, puntero y validez de todos los campos. | 9 / 4 |
| CD-20261218-011-04 | [PR_SET_TIMING](../PR_SET_TIMING.md) / [roff](../original/PR_SET_TIMING.2const) | Timestamp deformado; contabilidad temporal no clara. | Se recupera significado de ambos modos y se conserva la advertencia de que solo el estadístico está implementado. | 10 / 2 |
| CD-20261218-011-05 | [PR_SET_MM_AUXV](../PR_SET_MM_AUXV.md) / [roff](../original/PR_SET_MM_AUXV.2const) | Sin desviación grave; límite de espacio de direcciones poco natural. | Se confirma modificación del vector, dirección y tamaño, y condición EINVAL estrictamente mayor que TASK_SIZE. | 9 / 2 |
| CD-20261218-011-06 | [PR_GET_AUXV](../PR_GET_AUXV.md) / [roff](../original/PR_GET_AUXV.2const) | Consulta, búfer y truncamiento expresados poco naturalmente. | Se confirma truncamiento de copia pero retorno del tamaño completo. | 9 / 2 |
| CD-20261218-011-07 | [PR_CAP_AMBIENT_LOWER](../PR_CAP_AMBIENT_LOWER.md) / [roff](../original/PR_CAP_AMBIENT_LOWER.2const) | Lower y capacidad ambiente ambiguos. | Se recupera ámbito por hilo y eliminación de una sola capacidad indicada. | 10 / 2 |
| CD-20261218-011-08 | [PR_CAP_AMBIENT_IS_SET](../PR_CAP_AMBIENT_IS_SET.md) / [roff](../original/PR_CAP_AMBIENT_IS_SET.2const) | Pertenencia al conjunto mal expresada. | Se precisa consulta de una capacidad por hilo y retorno booleano. | 10 / 2 |
| CD-20261218-011-09 | [NS_GET_OWNER_UID](../NS_GET_OWNER_UID.md) / [roff](../original/NS_GET_OWNER_UID.2const) | Effective como eficaz; ruta fragmentada. | Se restaura UID efectivo del creador, ruta y objeto de salida. | 8 / 2 |
| CD-20261218-011-10 | [KEYCTL_REVOKE](../KEYCTL_REVOKE.md) / [roff](../original/KEYCTL_REVOKE.2const) | Caller y key traducidos de forma inconsistente; pérdida de precisión en revocación. | Se restituye revocación, retirada de búsqueda, error de uso posterior y alternativa de permisos. | 9 / 2 |
| CD-20261218-011-11 | [IP_PASSSEC](../IP_PASSSEC.md) / [roff](../original/IP_PASSSEC.2const) | Labeled IPSEC y peer socket confusos; mensaje auxiliar mal escrito. | Se restituye precondición en ambos hosts, ámbito UDP y numeración de mensaje, conservando incertidumbre del original. Se señala discrepancia de la sinopsis literal. | 9 / 2 |
| CD-20261218-011-12 | [IP_MSFILTER](../IP_MSFILTER.md) / [roff](../original/IP_MSFILTER.2const) | API y macro de tamaño mal expresadas; errata IPRROTO_IP en fuente. | Se recupera filtrado de estado completo, cálculo según n y se señala remisión literal errónea. | 8 / 3 |
| CD-20261218-011-13 | [IP_ADD_MEMBERSHIP](../IP_ADD_MEMBERSHIP.md) / [roff](../original/IP_ADD_MEMBERSHIP.2const) | Compatibilidad poco natural. | Se confirma unión, solo setsockopt, EINVAL por dirección inválida y distinción de estructuras mediante tamaño. | 7 / 2 |
| CD-20261218-011-14 | [TIOCSCTTY](../TIOCSCTTY.md) / [roff](../original/TIOCSCTTY.2const) | Controlling terminal, condición de apropiación y abandono deformados. | Se restablecen requisitos de líder de sesión, arg 0/1, CAP_SYS_ADMIN, EPERM y efectos de TIOCNOTTY. | 7 / 2 |
| CD-20261218-011-15 | [Q_XGETNEXTQUOTA](../Q_XGETNEXTQUOTA.md) / [roff](../original/Q_XGETNEXTQUOTA.2const) | Quota set traducida como conjunto de cuotas. | Se restituye búsqueda inclusiva por identificador con cuota establecida y condición ESRCH. | 9 / 4 |
| CD-20261218-011-16 | [Q_SETINFO](../Q_SETINFO.md) / [roff](../original/Q_SETINFO.2const) | Caller y supersedes mal traducidos. | Se precisa selección de campos mediante dqi_valid, privilegio requerido y sustitución de operaciones antiguas. | 9 / 4 |
| CD-20261218-011-17 | [Q_GETQUOTA](../Q_GETQUOTA.md) / [roff](../original/Q_GETQUOTA.2const) | Sin desviación relevante; consulta y sujeto poco claros. | Se confirma identidad por id, campos válidos y distinción de permisos. | 9 / 4 |
| CD-20261218-011-18 | [Q_GETNEXTQUOTA](../Q_GETNEXTQUOTA.md) / [roff](../original/Q_GETNEXTQUOTA.2const) | Quota set como conjunto de cuotas; estructura adicional mal expresada. | Se recupera búsqueda inclusiva y campo dqb_id de resultado, con ESRCH. | 9 / 6 |
| CD-20261218-011-19 | [PR_SET_SECUREBITS](../PR_SET_SECUREBITS.md) / [roff](../original/PR_SET_SECUREBITS.2const) | Securebits como seguras y condiciones de bloqueo deformadas. | Se restituye significado del indicador y tres causas alternativas de EPERM. | 9 / 2 |
| CD-20261218-011-20 | [PR_SET_MM_START_STACK](../PR_SET_MM_START_STACK.md) / [roff](../original/PR_SET_MM_START_STACK.2const) | Writable convertido en computador y map omitido. | Se recupera mapa de memoria, requisito de lectura y escritura y causas diferenciadas de EINVAL. | 9 / 2 |

## Límites y discrepancias de fuente

- [IP_PASSSEC](../IP_PASSSEC.md) presenta `sizeof(...)` como último argumento de `getsockopt()`. Se conserva su sinopsis literal, con nota sobre la firma general en [getsockopt(2)](../getsockopt.md); se mantiene la alerta de lotes anteriores.
- [IP_MSFILTER](../IP_MSFILTER.md) conserva la errata `IPRROTO_IP` en Errores de la fuente y señala el nombre catalogado [IPPROTO_IP](../IPPROTO_IP.md).
- No se atribuye aprobación al autor ni se modifican postulados constitutivos.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
