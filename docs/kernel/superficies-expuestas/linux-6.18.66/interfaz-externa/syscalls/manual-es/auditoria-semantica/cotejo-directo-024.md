# CD-20261218-024 — Despacho de llamadas, instanciación de claves, módulos y deduplicación

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-024.json) · [Base](https://github.com/DeRootty/maGNUx/commit/7d4e03e0280246ecf8b4cd0963820e958021bd5b)

18-12-2026. Se incorporan 4 páginas nuevas. El acumulado alcanza 358 de 501 (71,46 %). Quedan 143 pendientes.

Se cotejaron los apartados completos de Linux man-pages 6.20 directamente en roff con las traducciones, incluidos prototipos, valores, errores, referencias y tablas. Se conservaron los bloques literales y las licencias. Se verificaron los SHA-256 y blobs de las fuentes y versiones previas del lote y se cruzaron los nombres con los veintitrés manifiestos anteriores. No se ejecutó mandoc. Quedan pendientes la revisión humana y las pruebas de ejecución.

| ID | Página y fuente | Discrepancia | Corrección | Apartados / bloques |
|---|---|---|---|---:|
| CD-20261218-024-01 | [PR_SET_SYSCALL_USER_DISPATCH](../PR_SET_SYSCALL_USER_DISPATCH.md) · [roff](../original/PR_SET_SYSCALL_USER_DISPATCH.2const) | El borrador confundía una señal imposible de capturar con una señal inestable y un valor de retorno adecuado con una cadena. | Se distinguen la entrega de SIGSYS por interceptación y el caso fatal. Se recuperan la región exenta, el contexto de registros y el alcance por hilo. | 9 / 3 |
| CD-20261218-024-02 | [KEYCTL_INSTANTIATE](../KEYCTL_INSTANTIATE.md) · [roff](../original/KEYCTL_INSTANTIATE.2const) | Se confundía la instanciación con una instantánea y la carga útil con un pago. La traducción no distinguía claramente la clave del llavero. | Se precisan las dos interpretaciones de n, la revocación de la autorización, la caducidad y la equivalencia de NEGATE con REJECT y ENOKEY. | 9 / 3 |
| CD-20261218-024-03 | [query_module](../query_module.md) · [roff](../original/query_module.2) | Se confundían las cadenas terminadas en nulo con cadenas de duración nula y quedaba incompleta la explicación de name igual a NULL. | Se recuperan la dirección de las dependencias, el formato del búfer y la interpretación de ret según la consulta y el error. | 8 / 4 |
| CD-20261218-024-04 | [FIDEDUPERANGE](../FIDEDUPERANGE.md) · [roff](../original/FIDEDUPERANGE.2const) | La condición de discrepancia estaba invertida y se omitía el aislamiento de las escrituras posteriores en regiones compartidas. | Se restablecen el criterio de un solo byte distinto, la copia en escritura, los desplazamientos, el límite de tamaño y el estado por destino. | 11 / 4 |

## Reservas sobre la fuente

En KEYCTL_REJECT se agrupan los dos párrafos que reiteran el requisito de autorización y se mantiene la revocación posterior. En FIDEDUPERANGE se conserva el apartado de retorno limitado al caso de error y se describe el resultado por destino en la descripción. La página histórica query_module documenta una interfaz retirada en Linux 2.6. La indicación de arquitectura de PR_SET_SYSCALL_USER_DISPATCH se conserva según el original.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
