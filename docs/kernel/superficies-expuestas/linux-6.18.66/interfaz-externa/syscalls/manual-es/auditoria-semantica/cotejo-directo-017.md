# CD-20261218-017 — Seccomp, claves, temporizadores, memoria y E/S

> [Registro central](cotejo-directo.md) · [Biblioteca española](../README.md) · [Manifiesto SHA-256 y blobs](cotejo-directo-017.json)

**18-12-2026.** 20 páginas canónicas nuevas; 316 de 501 acumuladas (63,07 %). Base: [commit previo](https://github.com/DeRootty/maGNUx/commit/d4d03714ec4f9c8512f9f4bd48e5775614c5ca2c). Originales roff fijados de Linux man-pages 6.20. No se repiten páginas de los dieciséis lotes anteriores.

## Procedimiento y alcance

Comparación directa de todos los apartados visibles del original roff y de su traducción, incluida la sinopsis, condiciones, operadores, argumentos, errores, notas, historia y ejemplos. Se conservan las rectificaciones anteriores, los originales y licencias; se corrigen las unidades de sentido deformadas u omitidas. El manifiesto registra las huellas SHA-256 y los blobs Git del texto original, de la traducción previa y de la corregida. Se comprueba el número de secciones (193 en total) y la conservación exacta de los 55 bloques literales de la traducción anterior tras inspección directa del roff; se restituyen los literales inline deformados, incluida la cabecera de get_mempolicy. No se ha ejecutado un formateador roff. Las páginas de constantes y tipos son páginas canónicas del inventario y se cuentan una sola vez, no como llamadas independientes.

## Correcciones y evidencia

| ID | Traducción / fuente | Discrepancia | Corrección y justificación | Secciones / bloques literales |
|---|---|---|---|---:|
| CD-20261218-017-01 | [UFFDIO_RWPROTECT](../UFFDIO_RWPROTECT.md) / [roff](../original/UFFDIO_RWPROTECT.2const) | Protección lectura/escritura confundida, reclaim y rearm ininteligibles; versión posterior. | Restituye protección de páginas pobladas, diferencias por respaldo, descarte explícito y límite de versión. | 10 / 5 |
| CD-20261218-017-02 | [PR_SET_SECCOMP](../PR_SET_SECCOMP.md) / [roff](../original/PR_SET_SECCOMP.2const) | Superset sin traducir y condición EACCES negativa conflictiva respecto al requisito positivo del original seccomp. | Recupera modos y BPF; conserva el texto pero advierte de alternativa positiva en seccomp(2) fijado, sin prescribir política maGNUx. | 9 / 3 |
| CD-20261218-017-03 | [PR_SET_FP_MODE](../PR_SET_FP_MODE.md) / [roff](../original/PR_SET_FP_MODE.2const) | Párrafo truncado y asignación par/impar de registros incorrecta, emulación FRE deformada. | Restituye requisito más restrictivo, anchuras y partes de bits, ABI compatibles, FPU y excepción de instrucción reservada. | 9 / 2 |
| CD-20261218-017-04 | [PR_SET_DUMPABLE](../PR_SET_DUMPABLE.md) / [roff](../original/PR_SET_DUMPABLE.2const) | Core dump convertido en vertedero, condiciones de credenciales y capacidades, ptrace e historia ininteligibles. | Restituye volcado de memoria, cuatro causas de restablecimiento, acceso ptrace y titularidad proc. | 10 / 2 |
| CD-20261218-017-05 | [FUTEX_TRYLOCK_PI](../FUTEX_TRYLOCK_PI.md) / [roff](../original/FUTEX_TRYLOCK_PI.2const) | Información de estado obsoleta, prevención de carreras y adquisición omitida. | Restituye el mecanismo de corrección por el kernel ante estado obsoleto y todos los errores. | 9 / 2 |
| CD-20261218-017-06 | [get_mempolicy](../get_mempolicy.md) / [roff](../original/get_mempolicy.2) | Cabecera corrupta, fórmula de redondeo y condiciones lógicas concatenadas. | Restituye cabecera literal, `sizeof(unsigned long)*8`, asignación por lectura, políticas de intercalado y casos EINVAL; advierte contradicción aparente en original. | 10 / 1 |
| CD-20261218-017-07 | [modify_ldt](../modify_ldt.md) / [roff](../original/modify_ldt.2) | LDT como variedad, expand-down y cambios de contexto deformados; base vs base_addr en fuente. | Recupera semántica de la tabla y tipos de segmento, campos, funciones, limitaciones TLS y modo largo. | 10 / 3 |
| CD-20261218-017-08 | [msync](../msync.md) / [roff](../original/msync.2) | Operadores OR sustituidos por TEN, persistencia y semántica POSIX/Linux deformadas. | Recupera máscara literal, actualización del mapeo, diferencia entre MS_SYNC/MS_ASYNC y no-op desde 2.6.19. | 10 / 2 |
| CD-20261218-017-09 | [tee](../tee.md) / [roff](../original/tee.2) | ORing, no bloqueante y duplicación por referencia mal expresados. | Mantiene ausencia de consumo, retorno 0 sin escritores, EAGAIN y diferencia conceptual/copia real. | 11 / 4 |
| CD-20261218-017-10 | [PR_PAC_RESET_KEYS](../PR_PAC_RESET_KEYS.md) / [roff](../original/PR_PAC_RESET_KEYS.2const) | Claves confundidas con teclas y advertencia de seguridad invertida. | Restituye claves PAC aleatorias, reset total con 0 y riesgo de caída del proceso, complejidad de uso seguro. | 10 / 2 |
| CD-20261218-017-11 | [FUTEX_WAIT](../FUTEX_WAIT.md) / [roff](../original/FUTEX_WAIT.2const) | Comparación atómica, waiter, despertares perdidos y espurios deformados. | Restituye sincronización, pérdida de despertar, redondeo, retorno 0 no garantiza condición, plazo relativo frente a absoluto. | 10 / 2 |
| CD-20261218-017-12 | [FAT_IOCTL_SET_ATTRIBUTES](../FAT_IOCTL_SET_ATTRIBUTES.md) / [roff](../original/FAT_IOCTL_SET_ATTRIBUTES.2const) | Archive bit confundido con atributo genérico y sistema de archivos. | Aclara cuándo se activa/desactiva ATTR_ARCH, valores de máscara y finalidad del ejemplo. | 9 / 4 |
| CD-20261218-017-13 | [get_robust_list](../get_robust_list.md) / [roff](../original/get_robust_list.2) | Doble puntero corrompido, sizeof y robust futex list ininteligibles. | Restituye `**head_ptr`, `sizeof(*head)`, registro por hilo, FUTEX_OWNER_DIED y control ptrace; señala nombre de salida divergente. | 9 / 2 |
| CD-20261218-017-14 | [inotify_init](../inotify_init.md) / [roff](../original/inotify_init.2) | Close-on-exec traducido como acceso cercano a página web; EMFILE/ENOMEM deformados. | Restituye flags atómicos y separación de límites de usuario, proceso y sistema. | 9 / 2 |
| CD-20261218-017-15 | [listmount](../listmount.md) / [roff](../original/listmount.2) | Campos req mal interpretados y monturas en lugar de montajes. | Restituye selección del padre, continuación de enumeración, permisos y tamaños. | 8 / 4 |
| CD-20261218-017-16 | [recvmmsg](../recvmmsg.md) / [roff](../original/recvmmsg.2) | OR de indicadores perdido; plazo y bloqueo indefinido por BUGS deformados. | Restituye terminación, timeout, fallo de comprobación solo tras datagrama y retorno parcial. | 11 / 6 |
| CD-20261218-017-17 | [timer_settime](../timer_settime.md) / [roff](../original/timer_settime.2) | Activación, desactivación, overruns y one-shot deformados. | Restituye valor temporal inicial, periodicidad, CLOCK_REALTIME relativo/absoluto y retorno siempre relativo. | 10 / 3 |
| CD-20261218-017-18 | [vmsplice](../vmsplice.md) / [roff](../original/vmsplice.2) | SPLICE_F_GIFT prohibición ambigua; splicing traducido como espolvoreo. | Restituye cesión de páginas y prohibición de modificar memoria, dirección, alineación y distinción de copia; preserva FIXME de fuente en registro. | 10 / 2 |
| CD-20261218-017-19 | [PR_GET_SPECULATION_CTRL](../PR_GET_SPECULATION_CTRL.md) / [roff](../original/PR_GET_SPECULATION_CTRL.2const) | Misfeature y store bypass traducidos erróneamente, infusión de especulación. | Restituye significado de las dos interfaces, mitigación por hilo y combinaciones de bits. | 9 / 2 |
| CD-20261218-017-20 | [KEYCTL_RESTRICT_KEYRING](../KEYCTL_RESTRICT_KEYRING.md) / [roff](../original/KEYCTL_RESTRICT_KEYRING.2const) | Pérdida de puntos iniciales en nombres de llaveros incorporados, teclas y clave/llavero confundidos. | Restituye formas literales de restricción y nombres de llaveros, condición de firma, :chain y establecimiento irreversible. | 10 / 2 |

## Límites y reservas documentales

- La historia de UFFDIO_RWPROTECT en el original indica Linux 7.2, posterior a la versión de referencia 6.18.66. Se registra esta divergencia de alcance en su página, análogamente a UFFDIO_SET_MODE del lote 015.
- PR_SET_SECCOMP: el [original de seccomp(2)](../original/seccomp.2), en Descripción, expresa explícitamente CAP_SYS_ADMIN en el espacio de nombres del hilo o no_new_privs. Ambos originales formulan EACCES con una disyunción de negaciones; la nota de cotejo distingue dichos enunciados, sin modificar los originales ni proponer una política maGNUx. get_mempolicy también tiene una enumeración EINVAL que no encaja literalmente con la admisión separada de MPOL_F_MEMS_ALLOWED; se señala en la traducción.
- modify_ldt usa base en prosa frente a base_addr en la estructura; get_robust_list menciona head en EFAULT frente a head_ptr en sinopsis y usa genéricamente código de error en retorno. Se mantienen los enunciados con aclaraciones documentales, sin asumir que una firma de roff sea una declaración C compilable. PR_SET_DUMPABLE conserva su referencia final autocitada, tal como está en la fuente.
- En vmsplice se conserva el requisito visible de alineación en SPLICE_F_GIFT; un FIXME del roff cuestiona su vigencia tras un cambio del kernel, y el texto de retorno habla de bytes transferidos a la tubería aunque describe ambas direcciones. No se armonizan sin cotejar implementación. En recvmmsg se mantiene la advertencia del bloqueo indefinido y la pérdida del error posterior.
- No se atribuye aprobación al autor ni se modifican postulados constitutivos.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
