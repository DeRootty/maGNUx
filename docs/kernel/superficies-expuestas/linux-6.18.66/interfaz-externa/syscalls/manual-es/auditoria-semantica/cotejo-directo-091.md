# CD-20261221-091 — Asignación de segmentos de memoria compartida de System V

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-091.json) · [Base](https://github.com/DeRootty/maGNUx/commit/937d2809fc3fad10505b2ac2dddefd5ce40cbe12)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 473 de 501 (94,41 %). Quedan 28 pendientes.

## CD-20261221-091-01 — [shmget(2)](../shmget.md) · [Original roff](../original/shmget.2)

El borrador no precisaba el redondeo hacia arriba del tamaño, oscurecía las condiciones alternativas de creación, deformaba hugetlb como «bigtlb» y el logaritmo en base 2, confundía las unidades de SHMALL y la ausencia de limitación, los nueve bits de modo y la condición de membresía del grupo hugetlb_shm_group.

Se restituyeron las condiciones de creación y acceso, los seis indicadores, las definiciones de tamaño de página grande y la semántica de SHM_NORESERVE, las seis reglas de inicialización de shmid_ds, la distinción entre clave IPC_PRIVATE y los indicadores, las nueve entradas de error, los cuatro límites SHMALL, SHMMAX, SHMMIN y SHMMNI, el dato de ausencia de un límite SHMSEG y sus antecedentes históricos. Se cotejaron las referencias, la sinopsis y las fórmulas, conservando los seis bloques literales.

Se conserva la afirmación de NOTES según la cual IPC_PRIVATE hace ignorar los bits de shmflg salvo los nueve menos significativos, sin extrapolar su interacción efectiva con SHM_HUGETLB u otros indicadores. La enumeración fuente de la inicialización de shmid_ds no incluye shm_cpid; no se agrega una regla de comportamiento ausente del original. Se mantiene la fórmula ULONG_MAX - 2^24 en su notación matemática del roff; no debe interpretarse como una expresión C con operador XOR. La formulación inicial «create a new set» se traslada como crear un segmento nuevo, según el contexto inmediato. No se verifican aquí estos extremos frente al código del núcleo.

Se cotejaron los doce apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `EXAMPLES`, `SEE ALSO`), dos subsecciones y seis bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `4b11e446554f5319fa2864b8f0c2c0271791c892` | `77cd4a11392ae1b0f6fa3f8f11abd2dc37c42059e7cd53b867075a65b1a7cd96` |
| Traducción anterior | `afd986a631a64be6082f02278629a7543ab990bc` | `3e480a6662f27694ae6c5ee2c6a8102c0a1bc36551f879da92b78651b2a85498` |
| Traducción revisada | `94bb15dc189bc810c4717a5042177b167aac6769` | `0a1dd1011622c4fd58270ea3fce039073e2afe6680c0441b4e919f7400bfe14f` |

Se contrastaron los 90 manifiestos anteriores: sus 472 entradas corresponden a páginas únicas y ninguna corresponde a shmget(2). Se conservaron el original roff, la autoría, la licencia y los comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
