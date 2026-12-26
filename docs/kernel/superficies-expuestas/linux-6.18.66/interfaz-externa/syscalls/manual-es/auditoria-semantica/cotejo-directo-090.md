# CD-20261221-090 — Control de memoria compartida de System V

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-090.json) · [Base](https://github.com/DeRootty/maGNUx/commit/939338e295b18810b2119da82a4cb2706d1cc2f1)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 472 de 501 (94,21 %). Quedan 29 pendientes.

## CD-20261221-090-01 — [shmctl(2)](../shmctl.md) · [Original roff](../original/shmctl.2)

El borrador deformaba la temporalidad de shm_dtime y shm_ctime, confundía al invocante privilegiado con el destinatario, los bits no utilizados con bits desactivados, la carga por fallo de página con páginas «culpadas», la conversión de tipo con un reparto, la excepción de permisos SHM_STAT_ANY y los efectos del bloqueo en memoria, además de perder la distinción entre UID real y efectivo y las versiones de POSIX.

Se restituyeron los ocho campos de shmid_ds, los campos configurables de ipc_perm y la tabla de permisos octales; se cotejaron las nueve operaciones, el marcado para destrucción y la desvinculación final, SHM_DEST y SHM_LOCKED, las cuatro estructuras, los límites y contadores de memoria y swapping, las capacidades CAP_IPC_OWNER, CAP_SYS_ADMIN y CAP_IPC_LOCK, el límite blando RLIMIT_MEMLOCK, los retornos y las siete entradas de error. Se conservaron los seis bloques literales, incluida la información de resaltado restituida en el texto.

Se conserva que RETURN VALUE enumera el identificador de segmento para SHM_STAT, no para SHM_STAT_ANY, aunque la descripción presenta esta última operación como análoga y ambas aparecen en la iteración de los índices. También se conserva la diferencia entre el comentario de shm_nattch (número de vinculaciones actuales) y la descripción (número de procesos con el segmento adjunto), así como los umbrales históricos Linux 2.6.10 en DESCRIPTION y 2.6.9 en ERRORS; los comentarios del roff dan contexto histórico adicional. No se resuelven unilateralmente estas particularidades de la fuente, ni se verifica aquí la afirmación de los bits de ejecución/SHM_EXEC frente al kernel.

Se cotejaron los once apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `VERSIONS`, `STANDARDS`, `HISTORY`, `NOTES`, `SEE ALSO`) y seis bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `2d4008a8735792c309e5bdbf35e771ef52a4594c` | `3c1e7f0e4f953a807cc320368e3be74a76755309d05772b89515db2f82f36a64` |
| Traducción anterior | `aa084c74c1dd6a3c37f02286db5858a03903a352` | `a700dd871215cd0fe1a56e39751e189af3b1ccfae6dc3c9d2acab12bd9b03b21` |
| Traducción revisada | `3b11279e0fb09824cf050d3c9c16a70e9963c5ad` | `890197fc03def3ee94e1ea3f76c2d1840bcab1047568b10dd2165a727e2de74f` |

Se contrastaron los 89 manifiestos anteriores: sus 471 entradas corresponden a páginas únicas y ninguna corresponde a shmctl(2). Se conservaron el original roff, la autoría, la licencia y los comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
