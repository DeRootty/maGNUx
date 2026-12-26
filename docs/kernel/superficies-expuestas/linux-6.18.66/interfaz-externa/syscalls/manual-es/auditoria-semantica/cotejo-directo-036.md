# CD-20261218-036 — Landlock, Diffie-Hellman, comparación de recursos y cambio del montaje raíz

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-036.json) · [Base](https://github.com/DeRootty/maGNUx/commit/7a9a18689269bd1b4af85df08ea98a7ebfbe6ffa)

18-12-2026. Se incorporan 4 páginas canónicas nuevas. El acumulado alcanza 406 de 501 (81,04 %). Quedan 95 pendientes.

Se cotejó la fuente roff íntegra de Linux man-pages 6.20 con cada traducción publicada, incluidos apartados, subapartados, prototipos, estructuras, códigos de error, constantes, ejemplos y referencias. Se verificaron los SHA-256 y blobs Git de originales y borradores contra el HEAD y los metadatos. Los 35 manifiestos previos contienen 402 identidades distintas, ninguna coincidente con este lote. Los bloques literales Markdown permanecen intactos. Se conserva el roff original con todos sus comentarios históricos y atribuciones; no se ejecutó mandoc ni se realizaron pruebas de ejecución. La revisión humana continúa pendiente.

| ID | Página y fuente | Discrepancia | Corrección | Apartados / bloques |
|---|---|---|---|---:|
| CD-20261218-036-01 | [kcmp](../kcmp.md) · [roff](../original/kcmp.2) | Se omitía la frase general de permisos insuficientes en EPERM y se deformaban las comprobaciones PTRACE_MODE_READ_REALCREDS contra ambos procesos, la noción de orden y la lista de semáforos. | Se recuperan las comprobaciones de autorización, las ocho clases de recurso y los argumentos ignorados, los cuatro resultados de comparación 0–3, el límite de falsos positivos, la historia de configuración y las condiciones de EPERM. | 11 / 5 |
| CD-20261218-036-02 | [landlock_create_ruleset](../landlock_create_ruleset.md) · [roff](../original/landlock_create_ruleset.2) | El borrador deformaba la relación entre las máscaras de derechos y las de silencio, «tala de registro», la corrección de erratas y el nombre Landlock en EOPNOTSUPP. | Se recuperan la denegación predeterminada y su excepción REFER, las seis máscaras y los tres subconjuntos, las condiciones de registro por objeto y descendientes, el alcance ABI 10 y los indicadores VERSION/ERRATA con su expresión y restricciones. | 10 / 3 |
| CD-20261218-036-03 | [pivot_root](../pivot_root.md) · [roff](../original/pivot_root.2) | Se perdía el alcance de CAP_SYS_ADMIN al espacio de nombres propietario del de montaje y se truncaba la explicación de la resolución de '.' y el desmontaje de la raíz antigua. «arripos iniciales» ocultaba ramfs. | Se precisa la capacidad, los montajes y tipos de propagación, el rootfs inicial, la secuencia de montaje apilado y el desmontaje final; se distinguen notas históricas y comportamiento documentado, manteniendo el ejemplo íntegro. | 11 / 5 |
| CD-20261218-036-04 | [KEYCTL_DH_COMPUTE](../KEYCTL_DH_COMPUTE.md) · [roff](../original/KEYCTL_DH_COMPUTE.2const) | Se confundían las claves con teclas, los contenidos con cargas de pago, el primo con «la primera», el permiso de lectura con «permiso de llamada» y el tiempo de espera agotado con «cedida». | Se restituye el significado de las claves y permisos, el resultado DH, los tamaños y retorno, el KDF opcional, los cinco casos EFAULT, la evolución de __spare y los límites 1024/64; se conserva la fórmula de la fuente y su notación. | 9 / 5 |

## Observaciones

- landlock_create_ruleset: se conserva la afirmación de la fuente sobre la ABI 10, sin certificar disponibilidad en Linux 6.18.66. Las denegaciones, el registro y las máscaras no se intercambian.
- KEYCTL_DH_COMPUTE: el roff escribe `struct keyctl_kdf_parms` en EMSGSIZE (frente a `struct keyctl_kdf_params` en la sinopsis); se conserva esa grafía de upstream sin presentar una modificación del ABI. La expresión DH se conserva como notación matemática, no como operador C.
- kcmp: el roff utiliza `fd1` y `fd2` en EBADF frente a `idx1` y `idx2` de la firma; se conserva esa formulación de upstream. El ejemplo y su salida se cotejaron sin ejecutarlos.
- pivot_root: se cotejaron las seis restricciones, los errores, las notas históricas citadas, los pasos del ejemplo y la lista de referencias; no se realizaron cambios de montaje.

El cotejo mide cobertura documental por página, no ausencia absoluta de errores ni certificación de la ABI del kernel.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
