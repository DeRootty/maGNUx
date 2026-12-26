# XFS: monitor de salud, verificación de medios y geometría RT

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto de evidencia 006](lote-006.json)

Corte: 23-12-2026. Linux vanilla v6.18.66 → v7.3.10. Revisión estática focalizada de las dos revisiones exactas; errores no exhaustivos y tamaños UAPI deducidos del layout, pendientes de compilación y prueba nativa/compat. Ninguna operación ejecutada sobre un filesystem real.

## 1. Nuevos ioctl de XFS

Las estructuras UAPI de XFS se consultan en fs/xfs/libxfs/xfs_fs.h (fuera de include/uapi, pero utilizadas en la interfaz ioctl). Es otro ejemplo de superficie que no queda cubierta contando solamente dichas rutas. El despacho se halla en xfs_ioctl.c; las nuevas unidades xfs_healthmon.o y xfs_verify_media.o se incorporan al Makefile de XFS.

| Operación | Base | Destino |
|---|---|---|
| XFS_IOC_HEALTH_MONITOR | Ausente | _IOW('X', 68, struct xfs_health_monitor) |
| XFS_IOC_HEALTH_FD_ON_MONITORED_FS | Ausente | _IOW('X', 69, struct xfs_health_file_on_monitored_fs) |
| XFS_IOC_VERIFY_MEDIA | Ausente | _IOWR('X', 70, struct xfs_verify_media) |
| XFS_IOC_RTGROUP_GEOMETRY | Existente | Se amplía su resultado sin crecer la estructura |

## 2. Monitor de salud: adquisición de descriptor y ámbito

HEALTH_MONITOR sobre archivo del FS exige CAP_SYS_ADMIN, inodo raíz del FS (no basta cualquier directorio) y current_user_ns igual a init_user_ns. Las denegaciones dan EPERM. Argumento de 32 bytes: flags de 64 bits, format de 8 bits y padding de 23 bytes a cero. Solo format V0=0 y flag VERBOSE (bit 0) en la revisión fijada; otros bits/formato/padding dan EINVAL. Solo un monitor asociado por mount/superblock XFS (EEXIST). Éxito devuelve el número de fd anónimo xfs_healthmon, O_CLOEXEC y O_RDONLY, no un cero de éxito universal. Instalación del fd es el último paso tras asociar monitor; errores de memoria o descriptor se devuelven.

El nuevo fd soporta read, poll, fdinfo, release y los dos ioctl de monitor:

- HEALTH_MONITOR sobre el propio fd reconfigura VERBOSE, valida la estructura y retorna cero; a diferencia de la creación no repite CAP_SYS_ADMIN ni comprobación de inodo raíz en ese handler. Distinguir adquisición de descriptor y su utilización: los controles LSM y el contexto de la transferencia del fd siguen siendo relevantes.
- HEALTH_FD_ON_MONITORED_FS sobre el monitor toma fd ajeno a la operación (descriptor en tabla de la tarea) y flags=0 en estructura de 8 bytes. Devuelve cero si su inodo pertenece al mismo superblock que el monitor, EBADF si fd inválido, ESTALE si no coincide o se ha separado el monitor, EINVAL por flags. No compara ruta ni identidad del nombre de dispositivo. El handler no se presenta como consentimiento para leer el archivo.
- fdinfo muestra estado alive/dead, dev, formato, eventos y pérdidas. Cierre libera la asociación; el desmontaje entrega evento de terminación y separa el monitor; una vez drenados los datos, read devuelve cero (EOF). Poll devuelve EPOLLIN si quedan datos o ha quedado separado; no depender únicamente de EPOLLHUP.

## 3. Eventos: formato binario y fiabilidad

V0 usa registros binarios xfs_health_monitor_event de 64 bytes: domain/type de 32 bits cada uno, time_ns de 64 bits (tiempo real desde época Unix), unión de 32 bytes, padding de 16 bytes. No es una cadena JSON. Read puede entregar fragmentos de registro porque copia bytes de un buffer intermedio: reconstruir registros por tamaño/formato; O_NONBLOCK puede dar EAGAIN, lectura bloqueante es interrumpible. Poll no promete exactamente un registro por disponibilidad.

Dominios 0–8: montaje, FS, grupo de asignación, inodo, grupo realtime, medio data, medio realtime, medio log, rango de archivo. Tipos 0–12: RUNNING, LOST, UNMOUNT, SICK, CORRUPT, HEALTHY, SHUTDOWN, MEDIA_ERROR, fallos de lectura/escritura buffered y directa, y DATALOST. La unión transporta los datos específicos: máscara de salud, números de grupo/inodo/generación, rango, errores o motivos de shutdown. Los errores de rango se devuelven positivos (abs). VERBOSE solicita más que los cambios de estado.

La cola está acotada, permite agregación de eventos y registra pérdidas (LOST y contador fdinfo). El timestamp usa reloj real de resolución gruesa, no prueba orden monotónico independiente de ajustes de reloj. No designar esta interfaz como testigo íntegro o como auditoría infalible de cada acción. Su ámbito es salud del filesystem, no autorización de aplicaciones.

## 4. VERIFY_MEDIA: verificación mediante lectura y resultado parcial

xfs_verify_media mide 40 bytes: selector de medio DATA=1, LOG=2, RT=3 y flags (32 bits); inicio/fin de 64 bits en sectores de 512 bytes, me_ioerror, me_max_io_size, me_rest_us y padding (32 bits). Requiere CAP_SYS_ADMIN, padding cero y flags admitidos (solo REPORT, bit 0). No se exige inodo raíz ni init_user_ns explícito adicional en el handler observado. LOG corresponde al dispositivo de log externo; dispositivo inexistente ENODEV, rango/alineación inválidos EINVAL. Límites se ajustan al volumen; rango vacío tras ajuste retorna cero.

El kernel lee el medio por BIO, no escribe para efectuar la verificación. Usa tamaño de I/O y pausas solicitadas como parámetros, con límites y asignación del buffer en folios (no se garantiza tamaño exacto de cada BIO ni intervalo exacto). Puede reportar fallos de medio al monitor de salud, y con reverse mapping disponible a fsnotify/rangos afectados según medio DATA/RT, cuando REPORT está activo y la clase de error procede. No equivale a comprobar checksums de cada archivo, reparar ni restaurar.

**Resultado de progreso:** si ha verificado parte del rango antes de error de I/O, se devuelve me_start_daddr avanzado hasta lo que se verificó y me_ioerror puede permanecer cero; cuando no verifica bytes del rango inicial, se escribe el errno de I/O positivo en me_ioerror y el inicio queda sin avance. La syscall puede devolver cero en ambos casos. Ante error operativo como EINTR o ENOMEM, el handler devuelve error negativo y no copia la estructura de salida en esa ruta. Por tanto un mero retorno 0 no certifica la totalidad del rango: comprobar inicio, fin y me_ioerror y respetar los límites del dispositivo.

## 5. RTGROUP_GEOMETRY

xfs_rtgroup_geometry conserva 128 bytes. El primer entero de los 27 antes reservados (offset 20) pasa a rg_writepointer y quedan 26 reservados. En base todo el área reservada se exigía cero en entrada. En destino rg_writepointer no participa en esa comprobación, sigue exigiendo rg_flags de entrada cero y los 26 reservados cero. get_geometry reinicializa estructura; para FS zonificado, el resultado incluye XFS_RTGROUP_GEOM_WRITEPOINTER (bit 0) y offset de bloque de grupo de la zona abierta según asignación o mayor bloque registrado más uno (cero si ninguno). En FS no zonificado no se anuncia esa bandera. No equivale necesariamente al contador instantáneo del hardware y no debe reutilizarse la estructura con flags devueltos sin normalizar la entrada. El contrato de consulta preexistente incorpora estado adicional sin variar el tamaño codificado.

## 6. Pruebas pendientes

Probar creación y duplicación del monitor, permisos root/user namespace, reconfiguración tras transferencia de fd bajo política explícita, lectura parcial, poll, pérdidas, errores y desmontaje; verificar medios virtuales con fallos controlados y progreso parcial, señales y límites; RTGROUP_GEOMETRY con/sin zoned y consumidores antiguos. No se ha ejecutado verificación sobre ningún medio, ni probado herramientas xfsprogs ni compatibilidad de todas las arquitecturas.

## Fuentes primarias

- `fs/xfs/libxfs/xfs_fs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xfs/libxfs/xfs_fs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xfs/libxfs/xfs_fs.h).
- `fs/xfs/xfs_ioctl.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xfs/xfs_ioctl.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xfs/xfs_ioctl.c).
- `fs/xfs/xfs_healthmon.c`: sin blob obtenido en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xfs/xfs_healthmon.c).
- `fs/xfs/xfs_healthmon.h`: sin blob obtenido en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xfs/xfs_healthmon.h).
- `fs/xfs/xfs_verify_media.c`: sin blob obtenido en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xfs/xfs_verify_media.c).
- `fs/xfs/xfs_verify_media.h`: sin blob obtenido en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xfs/xfs_verify_media.h).
- `fs/xfs/libxfs/xfs_rtgroup.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xfs/libxfs/xfs_rtgroup.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xfs/libxfs/xfs_rtgroup.c).
- `fs/xfs/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xfs/Makefile) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xfs/Makefile).
- `fs/xfs/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xfs/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xfs/Kconfig).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
