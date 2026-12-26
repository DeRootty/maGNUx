# binfmt_misc: registro, activación y selección de intérpretes

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto del lote 010](lote-010.json)

**6.18.66 → 7.3.10**, commits `2c7bb1d0212c23234a9f85123eb7a36eecc76776` y `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados. Las estructuras internas se citan como evidencia de efectos observables, no como una API pública de C. No se ha compilado ni ejecutado el kernel.

## 1. Interfaz de control existente y ampliada

El sistema de archivos binfmt_misc constituye una superficie administrativa de usuario, aunque no sea una syscall nueva. CONFIG_BINFMT_MISC (integrado o módulo) y su montaje habilitan los archivos register, status y los de cada entrada. El contrato de registro conserva el orden de campos delimitados `:name:type:offset:magic:mask:interpreter:flags` y los tipos M (magic con máscara) y E (extensión). El destino agrega B (programa BPF), tratado en [la ficha específica](binfmt-misc-bpf.md).

| Flag de registro | 6.18.66 | 7.3.10 |
|---|---|---|
| P | Preservar el argv[0] original mediante inserción adicional | Se mantiene; incompatible con T y L |
| O | Entregar descriptor del binario (AT_EXECFD) | Se mantiene; se conserva denegación de escritura del binario hasta la entrega |
| C | Derivar credenciales del binario; implica O | Se mantiene; nueva exigencia de ruta absoluta si no F |
| F | Abrir y retener intérprete al registrar | Se mantiene, ahora contabilizado por cuota; puede combinarse con L |
| T | No reconocido | Intérprete transparente, implica O; rechaza P; véase [identidad](exec-identidad.md) |
| L | No reconocido | Sustitución PT_INTERP, excluye T/P/O/C; permite F |
| D | No reconocido | Registro inicialmente desactivado; primera activación publica la entrada |

Se conserva el tamaño de registro admitido de 11 a 1920 bytes. Los caracteres de flag no se admiten como delimitador inicial: antes P/O/C/F, ahora también T/L/D. Una cadena con esos caracteres como delimitador puede pasar de válida a EINVAL por esta comprobación. La incompatibilidad C sin F con ruta relativa también es nueva; L sin F exige ruta absoluta. No se extiende esa exigencia a todos los P/O/E/M/T. Los flags incompatibles y campos inválidos provocan EINVAL en el parser; los errores de acceso al intérprete se propagan.

## 2. Activación y eliminación

Antes se añadía la entrada habilitada a la lista con prioridad sobre las anteriores. D permite crearla en el directorio sin publicarla en la lista de búsqueda; escritura de 1 en su archivo la publica en cabeza por primera vez. Las entradas más recientemente publicadas tienen prioridad, no necesariamente las registradas más recientemente si están en preparación. D se consume en el registro: leerla expone enabled/disabled, no el flag D. Una entrada ya publicada conserva su posición cuando se deshabilita y rehabilita.

Los comandos 0/1/-1 siguen disponibles. Nueva operación unlink sobre un archivo de entrada: elimina el handler de la lista y su entrada VFS, con las comprobaciones normales de VFS; los archivos de control status/register no se pueden eliminar (EPERM en bm_unlink). La eliminación global por -1 recorre el directorio y elimina también entradas todavía no publicadas. Una escritura tardía de 1 a un FD de una entrada eliminada no vuelve a publicarla. La vida de una referencia abierta o un exec en curso no equivale a visibilidad para nuevos matches. El código cambia lectura de entradas a seq_file; se preservan campos clásicos y se amplía salida con los nuevos flags y datos de B. No se presupone que cualquier programa que analice las líneas acepte los nuevos formatos.

## 3. Autoridad al registrar, ejecutar y consumir una cuota

Tanto base como destino abren un intérprete F con las credenciales guardadas al abrir register (file->f_cred), dentro de la vista de rutas del escritor. El destino reutiliza ese mecanismo para los enlaces de B. Al ejecutar se clona el archivo retenido; no se vuelve a resolver su ruta. Sin F ni vínculo preabierto se usa open_exec en el contexto de la tarea que ejecuta. Esto no sustituye los demás controles de acceso, credenciales de exec y LSM.

Nuevo sysctl /proc/sys/user/max_binfmt_misc_interpreters, disponible según CONFIG_BINFMT_MISC y CONFIG_SYSCTL: contabiliza los intérpretes preabiertos F y los asociados a B. entry_attach_interpreter carga a current_user_ns() y current_euid() del vinculador mediante inc_ucount, que aplica límites de la cadena de ancestros. Ante fallo de carga de cuota devuelve ENOSPC; al liberar el vínculo se devuelve la carga. No confundir sujeto de cuota (escritor) con la credencial utilizada al abrir la ruta (la del FD). Una entrada B admite además hasta 100 vínculos independientemente de la cuota. Un registro ordinario sin intérprete preabierto no adquiere esta carga.

El namespace de usuario sin instancia propia conserva el recurso a la instancia de su ancestro más cercano; no es una mezcla de todas las reglas de ancestros. bm_fill_super exige coincidencia entre user namespace del contexto de FS y el actual al crear el superblock. Las restricciones SB_I_NOEXEC/SB_I_NODEV y stack depth máximo ya existían en ambas revisiones: no son novedades del destino. Su finalidad es impedir que una instancia se use como origen de ejecución o se apile de forma incompatible. La existencia de tests nuevos sobre esto no implica implementación nueva.

## 4. Discrepancias de documentación

En ambas versiones la guía indica 128 bytes para el reconocimiento magic y 127 caracteres para el intérprete. La cabecera UAPI BINPRM_BUF_SIZE vale 256; ambos parsers verifican size <= 256 y offset <= 256 - size después de decodificar. Se conserva límite total de registro de 1920 y se exige intérprete no vacío; no se identifica en create_entry un límite independiente de 127 para la ruta. Sigue habiendo límites del VFS y de apertura. Se documenta la discrepancia preexistente: no atribuir un aumento de 128 a 256 a 7.3.10 ni deducir aceptación general de cualquier ruta larga.

## 5. Verificación pendiente

Probar P/O/C/F y todas las nuevas combinaciones válidas e inválidas, precedencia por publicación, D y lectura de estado, unlink contra -1, persistencia de FD, límites magic, longitudes y rutas, cuota y liberación con desmontaje/entrada abierta/exec concurrente. Se localizaron selftests binfmt_misc_disabled, binfmt_misc_interplimit y binfmt_misc_selfpin en destino; no se han ejecutado. Contrastar las credenciales y el namespace con FD delegado, sin atribuir de antemano autoridad a un anillo maGNUx.

## Fuentes primarias fijadas

- `fs/binfmt_misc.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/binfmt_misc.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/binfmt_misc.c)
- `include/linux/binfmts.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/binfmts.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/binfmts.h)
- `include/uapi/linux/binfmts.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/binfmts.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/binfmts.h)
- `include/linux/binfmt_misc.h`: 6.18.66: ruta ausente (404) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/binfmt_misc.h)
- `fs/Kconfig.binfmt`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/Kconfig.binfmt) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/Kconfig.binfmt)
- `kernel/ucount.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/ucount.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/ucount.c)
- `include/linux/user_namespace.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/user_namespace.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/user_namespace.h)
- `kernel/user_namespace.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/user_namespace.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/user_namespace.c)
- `fs/exec.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/exec.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/exec.c)
- `Documentation/admin-guide/binfmt-misc.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/admin-guide/binfmt-misc.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/admin-guide/binfmt-misc.rst)
- `tools/testing/selftests/exec/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/exec/Makefile) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/exec/Makefile)
- `tools/testing/selftests/exec/binfmt_misc_disabled.c`: 6.18.66: ruta ausente (404) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/exec/binfmt_misc_disabled.c)
- `tools/testing/selftests/exec/binfmt_misc_interplimit.c`: 6.18.66: ruta ausente (404) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/exec/binfmt_misc_interplimit.c)
- `tools/testing/selftests/exec/binfmt_misc_selfpin.c`: 6.18.66: ruta ausente (404) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/exec/binfmt_misc_selfpin.c)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
