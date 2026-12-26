# Landlock — diferencial semántico ABI 7 → 11

> [Índice de revisión](README.md) · [Diferencial de syscalls](../syscalls.md) · [Manifiesto de evidencia](lote-001.json)

**Ámbito:** Linux vanilla v6.18.66 (`2c7bb1d0212c23234a9f85123eb7a36eecc76776`) frente a v7.3.10 (`ea5adf2e9e933a41805de530979d773340ee0cc0`). Revisión estática focalizada de las tres syscalls Landlock y de los cambios de contrato identificados; no es una auditoría exhaustiva de todos los hooks, ni una prueba de ejecución.

## 1. Incorporaciones y compatibilidad declarativa

| ABI | Cambio efectivo en destino |
|---|---|
| 7 (base) | Control de registro de auditoría mediante flags de `landlock_restrict_self`. |
| 8 | `LANDLOCK_RESTRICT_SELF_TSYNC`: aplicación sincronizada al grupo de hilos. |
| 9 | `LANDLOCK_ACCESS_FS_RESOLVE_UNIX`: control de conexión a sockets UNIX con nombre de ruta. |
| 10 | Derechos UDP `LANDLOCK_ACCESS_NET_BIND_UDP` y `LANDLOCK_ACCESS_NET_CONNECT_SEND_UDP`; `LANDLOCK_ADD_RULE_QUIET` y tres máscaras de supresión selectiva de registro. |
| 11 (destino) | `LANDLOCK_RESTRICT_SELF_NO_NEW_PRIVS`: establecer no_new_privs al aplicar la restricción satisfactoriamente. |

Las tres operaciones preexistentes `landlock_create_ruleset`, `landlock_add_rule`, `landlock_restrict_self` conservan su numeración x86. Las incorporaciones se expresan mediante argumentos, estructuras y derechos adicionales, no mediante nuevas syscalls de Landlock.

| Elemento | Base | Destino |
|---|---|---|
| `struct landlock_ruleset_attr` | 24 bytes, tres campos de 64 bits | 48 bytes, seis campos; se añaden `quiet_access_fs`, `quiet_access_net`, `quiet_scoped` en desplazamientos 24, 32, 40 |
| `struct landlock_path_beneath_attr` | 12 bytes, empaquetada | 12 bytes |
| `struct landlock_net_port_attr` | 16 bytes | 16 bytes |
| Derecho FS nuevo | — | RESOLVE_UNIX: bit 16 |
| Derechos NET nuevos | — | BIND_UDP: bit 2; CONNECT_SEND_UDP: bit 3 |
| Flags nuevos | — | ADD_RULE_QUIET: bit 0; RESTRICT_SELF_TSYNC: bit 3; RESTRICT_SELF_NO_NEW_PRIVS: bit 4 |

Los bits previamente definidos conservan su valor. El tamaño de la estructura se comunica explícitamente a la syscall: una estructura antigua sigue siendo interpretable por el destino; los campos omitidos se inicializan a cero. La extensión no implica que un programa que declare derechos nuevos funcione sobre la base. Se debe consultar la ABI del kernel en ejecución y adaptar las máscaras; una estructura mayor con cola no reconocida y no nula puede causar E2BIG. Un derecho nuevo no declarado como manejado no queda automáticamente restringido por el mero hecho de actualizar el kernel.

Evidencia: cabecera UAPI ([6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/landlock.h) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/landlock.h)); comprobaciones de tamaño, copia y consultas de versión en ([6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/landlock/syscalls.c) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/landlock/syscalls.c)); documentación de usuario ([6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/landlock.rst) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/landlock.rst)).

## 2. Operaciones y cambios de contrato

### landlock_create_ruleset (2)

- `LANDLOCK_CREATE_RULESET_VERSION` devuelve la ABI; `LANDLOCK_CREATE_RULESET_ERRATA` consulta las correcciones presentes. En modo consulta, puntero nulo y tamaño cero; no se combinan ambos flags. La creación normal usa flags cero.
- Creación: descriptor anónimo de lectura/escritura y close-on-exec. Se conserva el control de derechos desconocidos (EINVAL) y conjunto de derechos vacío (ENOMSG). El tamaño mínimo aceptado es 8 bytes; un tamaño superior a PAGE_SIZE se rechaza (E2BIG). Punteros inválidos pueden provocar EFAULT.
- En destino, cada máscara quiet debe ser subconjunto de su correspondiente máscara de derechos manejados o ámbitos; en otro caso EINVAL. Esas máscaras determinan registro de denegaciones, no permisos concedidos.
- Disponibilidad dependiente de compilación y activación: ENOSYS cuando no hay syscall implementada; EOPNOTSUPP cuando Landlock no está habilitado. No confundir ABI documentada con la configuración efectiva del equipo.

### landlock_add_rule (2)

- Base: exige flags cero. Destino: admite cero o LANDLOCK_ADD_RULE_QUIET.
- La regla quiet marca el objeto para la posible supresión selectiva de registro; no convierte una denegación en permiso. El destino admite `allowed_access = 0` para esa regla cuando hay derechos quiet del tipo correspondiente; sin quiet, una máscara vacía sigue dando ENOMSG.
- Los permisos solicitados deben pertenecer a los derechos manejados del conjunto de reglas; se preservan las comprobaciones del tipo de descriptor y de su acceso. En particular, EBADF para descriptor inválido, EBADFD para descriptor que no representa un ruleset, EPERM cuando no posee acceso de escritura; EINVAL para derechos/flags inválidos. Para regla de puerto, el número no puede exceder 65535.
- Para accesos a objetos, la supresión requiere el derecho quiet y la marca del objeto aplicable (o ancestro para ruta); el ámbito usa su máscara sin esa marca. Debe atenderse a qué capa determina la denegación. No inferir permisividad por ausencia de registro.

### landlock_restrict_self (2)

- Base: la invocación requería CAP_SYS_ADMIN en el user namespace actual o no_new_privs previamente establecido. En destino la nueva opción NO_NEW_PRIVS permite establecerlo en la aplicación del propio ruleset sin una llamada prctl previa y sin esa capacidad; solo se activa por esta vía si la operación culmina con éxito.
- Diferencia observable de orden de validación: la base comprobaba privilegio antes de flags desconocidos; destino comprueba flags desconocidos antes del privilegio. Una petición simultáneamente inválida y sin autoridad puede cambiar de EPERM a EINVAL.
- TSYNC: sincroniza el dominio y configuración aplicados por el invocante con los demás hilos del grupo. No se debe suponer que preserva un dominio individual más restrictivo de un hermano. Se preparan las credenciales de los hilos antes de confirmarlas; si falla la preparación, se aborta. El invocante confirma después. Se propaga no_new_privs cuando ya lo posee el invocante o cuando se solicita mediante el nuevo flag. Sin TSYNC, la aplicación sigue siendo sobre el hilo invocante y se hereda.
- Existe el caso especial `ruleset_fd == -1` para LOG_SUBDOMAINS_OFF, que en destino puede combinarse con TSYNC, pero no con NO_NEW_PRIVS. No elimina las demás comprobaciones de autoridad.
- El máximo de capas sigue siendo 16 (E2BIG al excederlo). TSYNC añade vías de fallo por preparación y sincronización (por ejemplo, ENOMEM). No se certifica aquí la enumeración exhaustiva de errores propagados o de reinicios de syscall.

Evidencia: ([6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/landlock/syscalls.c) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/landlock/syscalls.c)); [sincronización de hilos en destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/landlock/tsync.c); límites ([6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/landlock/limits.h) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/landlock/limits.h)); conjuntos de reglas ([6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/landlock/ruleset.c) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/landlock/ruleset.c)).

## 3. Cambios en la mediación de otras operaciones

### Sockets UNIX de ruta (ABI 9)

RESOLVE_UNIX controla la resolución del socket UNIX con nombre del sistema de archivos durante la conexión. Se considera el dominio del servidor respecto de la capa pertinente (mismo dominio o descendiente), o el permiso de resolución de ruta. La denegación por esta vía puede producir EACCES; se contemplan excepciones específicas en el hook, como la búsqueda del coredump. No es el ámbito abstract UNIX preexistente: este último corresponde a `LANDLOCK_SCOPE_ABSTRACT_UNIX_SOCKET` y puede producir EPERM. No se concluye que cualquier operación sobre UNIX sockets quede mediada por RESOLVE_UNIX.

### UDP (ABI 10)

- BIND_UDP limita el puerto local, incluyendo la asignación automática de puerto (puerto 0 en la regla aplicable); CONNECT_SEND_UDP limita el puerto de destino al conectar o enviar con destino explícito.
- Una primera transmisión sin puerto local asignado también puede inducir la comprobación de autobind. Una transmisión sobre un socket conectado sin dirección explícita no vuelve a comprobar el derecho remoto en ese hook; ello no elimina la comprobación de autobind cuando proceda.
- Desconectar UDP con connect y AF_UNSPEC no se trata como una conexión remota restringida. Se distinguen las peculiaridades de familia y protocolo del hook.
- No se equipara la política UDP a una política general de filtrado de paquetes ni a un control de toda recepción. Los derechos se verifican en operaciones concretas y dependen de la configuración de red.

Evidencia: ([6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/landlock/fs.c) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/landlock/fs.c)); ([6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/landlock/net.c) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/landlock/net.c)); documentación de cada ABI ([6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/landlock.rst) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/landlock.rst)).

## 4. Corrección semántica de un derecho ya existente: REFER

El destino registra el **erratum 5** (corrección sobre ABI 4). La base carece de él. Si un dominio combina una capa que maneja derechos FS con otra que no maneja ninguno, la base podía denegar REFER (reparentado, como ciertos rename/link) aun cuando la capa FS concediera el derecho. En destino, cada capa debe permitir la operación según las restricciones que maneja ella misma: la capa sin derechos FS no introduce por sí sola la denegación implícita de REFER.

La regla de denegación implícita de REFER subsiste en capas que manejan al menos un derecho FS; concederlo exige manejarlo y autorizarlo expresamente cuando corresponda. Otras limitaciones del reparentado subsisten. Es un cambio de resultado posible con reglas antiguas, sin llamada nueva.

Se incorpora el erratum 5 a la consulta de correcciones (bit 4); los errata 1–4 ya estaban en la base. No se interpreta una ampliación de su descripción como cuatro nuevas correcciones entre estas versiones.

Evidencia: ([6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/landlock/errata/abi-4.h) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/landlock/errata/abi-4.h)); ejecución del control FS ([6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/landlock/fs.c) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/landlock/fs.c)).

## 5. Observabilidad y configuración

Las denegaciones pueden registrarse selectivamente con quiet sin alterar la autorización. La infraestructura de tracepoints del destino distingue la observación por trazas de los registros de auditoría; las opciones de supresión de auditoría no equivalen a suprimir todos los tracepoints. La disponibilidad de cada evento depende de configuración y activación. En particular, la creación de un dominio puede trazarse antes de completar TSYNC; se debe distinguir creación, liberación y aplicación concluida. No es correcto tomar por sí sola una traza de creación como prueba de restricción exitosa.

Evidencia: [tracepoints Landlock](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/trace/events-landlock.rst), [implementación](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/landlock/trace.c), Kconfig ([6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/landlock/Kconfig) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/landlock/Kconfig)), registro ([audit.c de 6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/landlock/audit.c), sin `log.c` en esa revisión / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/landlock/log.c)).

## 6. Vinculación documental y verificación

- Adenda a las entradas del [manual español 6.20](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/README.md): landlock_create_ruleset(2), landlock_add_rule(2), landlock_restrict_self(2), y las operaciones de sockets y rutas afectadas. No se reemplaza el texto histórico ni se afirma equivalencia frase a frase con una edición posterior.
- Superficie involucrada: autorización, credenciales, restricciones de ejecución, acceso a archivos y sockets, registro observable. No se decide aquí su atribución a ROOT, COMM, ADMIN o Trilobytes.
- Pruebas upstream inspeccionadas como evidencia estática: [base](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/landlock/base_test.c), [TSYNC](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/landlock/tsync_test.c), [FS](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/landlock/fs_test.c), [red](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/landlock/net_test.c), [trazas FS](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/landlock/trace_fs_test.c).
- Pendiente: ejecutar pruebas en ambos kernels con configuraciones equivalentes, verificar consultas de ABI/errata, tamaños, errores combinados, sincronización de hilos, matriz UDP/UNIX y REFER por capas, y comprobar en ejecución la observabilidad y compatibilidad de binarios preexistentes. No se ha compilado ni ejecutado el kernel. No se declara cerrado Landlock completo.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
