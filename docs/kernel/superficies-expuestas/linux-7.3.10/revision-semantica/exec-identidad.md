# execve y execveat: identidad, transparencia y sustitución del cargador

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto del lote 010](lote-010.json)

**6.18.66 → 7.3.10**, commits `2c7bb1d0212c23234a9f85123eb7a36eecc76776` y `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados. Las estructuras internas se citan como evidencia de efectos observables, no como una API pública de C. No se ha compilado ni ejecutado el kernel.

## 1. Frontera syscall y diferencia de errores

Se conservan los prototipos nativos y compat de execve (3 argumentos) y execveat (5); tablas x86 sin cambio en sus filas. do_open_execat conserva AT_SYMLINK_NOFOLLOW, AT_EMPTY_PATH y AT_EXECVE_CHECK como flags admitidos (este último ya existía). El paso a do_file_open y los helpers de vida de filename no retira AT_EMPTY_PATH: getname_uflags lo transmite al obtener el nombre y la búsqueda reconoce el nombre vacío aceptado. Se conservan MAY_EXEC, noexec y denegación de escritura del ejecutable. AT_EXECVE_CHECK comprueba la apertura y preparación de credenciales, no interpreta el formato ni cambia imagen del hilo; no prueba que una ejecución posterior sea exitosa ni que se valide un handler T/L/B. Esta propiedad debe comprobarse aparte.

**Cambio de precedencia de error:** antes do_execveat_common salía primero si filename era ERR_PTR. Ahora comprueba PF_NPROC_EXCEEDED e is_rlimit_overlimit antes de alloc_bprm/do_open_execat, que propagan errores del nombre. Ante ambas condiciones simultáneas, EAGAIN puede preceder a EFAULT u otro error del nombre; si además se suministran flags desconocidos, su comprobación puede anteceder al error de nombre en apertura, a diferencia de la salida temprana previa. La limpieza de PF_NPROC_EXCEEDED si ya no se excede el límite ocurre antes de propagar el error de nombre. Cotejo estático, verificar caso combinado: no se afirma cambio del error en invocaciones con un único defecto.

La advertencia de NULL argv y la inserción de una cadena vacía cuando argc=0 se conservan. Se conserva el umbral depth > 5 que devuelve ELOOP al encadenar handlers; el comentario cambia de cuatro a cinco niveles, no la condición. Blob de binfmt_script.c idéntico: no se deduce identidad de todos los resultados de scripts que atraviesan la infraestructura común.

## 2. Comparación de formas de ejecutar un binario

| Propiedad | Clásica M/E (ambas) | Transparente T (destino) | Sustitución L (destino) |
|---|---|---|---|
| Imagen principal cargada | Intérprete | Intérprete | Binario nativo |
| Argumentos | Inserción de intérprete y nombre del binario; P conserva argv[0] además | No inserta argumentos de dispatch | No inserta argumentos de dispatch |
| Descriptor de binario AT_EXECFD | Con O o C | Sí, T implica O | No en ejecución nativa simple |
| AT_FLAGS | 0 o PRESERVE_ARGV0=1 | TRANSPARENT_INTERP=2 (bit 1) | Sin indicador específico de L |
| /proc/PID/exe | Intérprete final | Archivo binario entregado | Binario |
| Base de credenciales de exec | Intérprete, salvo C | Intérprete, salvo C | Binario |
| Layout de memoria | El de intérprete | El de intérprete y posterior carga del binario | Layout nativo, con PT_INTERP sustituido |

Tabla para un dispatch único y válido, con formato ELF pertinente; el encadenamiento de formatos y otros cambios del propio proceso pueden producir resultados distintos.

## 3. Transparencia T

AT_FLAGS_TRANSPARENT_INTERP es una definición nueva en include/uapi/linux/binfmts.h (bit 1, valor 2). ELF y ELF FDPIC usan bprm_at_flags; devuelve el valor de transparencia antes que PRESERVE_ARGV0. T+P se rechaza; T no exige C y no modifica por sí misma la derivación de credenciales (bprm_creds_from_file conserva elección por execfd_creds). Se mantienen controles de mount, no_new_privs y LSM.

Con T se omite build_interp_argv y con ello la denegación por BINPRM_FLAGS_PATH_INACCESSIBLE en esa ruta. Por tanto, un execveat de FD O_CLOEXEC que se vuelve inaccesible por nombre puede pasar el binario por nuevo AT_EXECFD en vez de requerir reapertura por nombre; no afirmar éxito si faltan las demás condiciones. El descriptor nuevo se publica mediante FD_ADD(0, executable), sin CLOEXEC en la entrega. Para O/C/T, el binario original conserva ahora la denegación de escritura hasta que se entrega el FD (antes se liberaba al reescribir intérprete). En T se asigna mm->exe_file al binario mediante bprm_identity_file y set_mm_exe_file, que conserva su propia denegación de escritura durante la vida de esa referencia. En la ruta comm_from_dentry también toma el archivo de identidad; en las demás usa el nombre de invocación. El intérprete no es retenido en exe_file por T, pero puede haber otras causas de denegación de escritura (p. ej. registro F). No se promete que su archivo sea siempre escribible.

El vector inicial del intérprete incluye las entradas ELF necesarias para su propia imagen; el binario no queda mapeado automáticamente por T. La guía permite que el intérprete reconstruya marcadores de código/datos y auxv guardado para mejorar coherencia de /proc. Se cotejó prctl_set_mm_map: el bloque de función es idéntico entre cortes, depende de CONFIG_CHECKPOINT_RESTORE y conserva validación de tamaño, rangos, copia y capacidad checkpoint_restore si se modifica exe_fd. No se observa una concesión nueva basada en AT_FLAGS_TRANSPARENT_INTERP. Actualizar marcadores o auxv con PR_SET_MM_MAP no vuelve atómica la lectura de /proc/PID/auxv ni modifica por sí mismo el vector en la pila de usuario. Para observar identidad hay que separar exe, comm, cmdline, auxv, mapa de memoria, credenciales y eventos de ejecución; no asumir que uno prueba todos los demás.

## 4. L: sustituir PT_INTERP sin convertir el binario en una carga del intérprete

load_misc_binary abre el sustituto, lo guarda en bprm->loader y devuelve ENOEXEC para continuar la búsqueda de formato, a diferencia de la ruta de dispatch que devuelve 0 y reemplaza bprm->file. fs/binfmt_elf.c y fs/binfmt_elf_fdpic.c consumen el sustituto con bprm_open_interpreter tras validar la presencia y el nombre del segmento PT_INTERP; mantienen comprobaciones sobre encabezados del intérprete. En ELF, un sustituto que no sea ELF compatible con la arquitectura falla en las comprobaciones pertinentes con ELIBBAD. Si el binario no pide loader, bprm_drop_loader descarta el sustituto y la ejecución puede ser nativa sin él. Si un script reescribe el binario, exec_binprm elimina el sustituto pendiente del archivo anterior. Un formato que llegue a begin_new_exec sin consumir o descartar loader retorna ENOEXEC antes de comprometerse. Si abrir el sustituto devuelve ENOEXEC lo convierte a EACCES, evitando el fallback por ese error de apertura. No hay marcador específico de L en auxv; PTRACE_EVENT_EXEC se produce tras el éxito del handler y la imagen se prepara de forma nativa, no necesita el arreglo posterior de identidad T.

**L no es un mecanismo general de imposición de ejecución a través del sustituto.** Ni siquiera una entrada que coincide garantiza que se haya utilizado el loader: un ELF estático puede no necesitarlo y un script puede cambiar de archivo. L excluye C/O/P/T y requiere ruta absoluta salvo F. Las pruebas deben distinguir programa, sustituto, resultado de formato y autoridad efectiva.

## 5. Efectos comunes y pruebas

exec_mmap asigna el estado de ejecución (lote 009) y difiere mmput del mm sustituido hasta setup_new_exec fuera de los locks de exec, con limpieza alternativa al fallar. El orden de liberación cambia; posibles diferencias en concurrencia, consumo de memoria y observación no se cuantifican sin ensayos. El nuevo alloc_task_exec_state añade una ruta ENOMEM en esa fase; no afirmar retorno normal cuando se haya cruzado el punto de no retorno (bprm_execve conserva señal fatal si procede).

Tests upstream localizados: binfmt_misc_transparent (rechazo TP, dispatch), binfmt_misc_loader (flags, extensión/magic, identidad en parada PTRACE_EVENT_EXEC, estático y script). Añadir contraste AT_EXECVE_CHECK, permiso/noexec, AT_EMPTY_PATH, AT_SYMLINK_NOFOLLOW, errores combinados, múltiples niveles, fd y ETXTBSY/estado de escritura, comparación de exe/comm/cmdline/auxv/maps y credenciales, ejecución con varios LSM. No se han ejecutado tests ni se garantiza compatibilidad de runtime.

## Fuentes primarias fijadas

- `fs/exec.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/exec.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/exec.c)
- `fs/namei.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/namei.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namei.c)
- `include/linux/namei.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/namei.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/namei.h)
- `include/uapi/linux/fcntl.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/fcntl.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fcntl.h)
- `fs/binfmt_misc.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/binfmt_misc.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/binfmt_misc.c)
- `fs/binfmt_elf.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/binfmt_elf.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/binfmt_elf.c)
- `fs/binfmt_elf_fdpic.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/binfmt_elf_fdpic.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/binfmt_elf_fdpic.c)
- `fs/binfmt_script.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/binfmt_script.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/binfmt_script.c)
- `include/linux/binfmts.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/binfmts.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/binfmts.h)
- `include/uapi/linux/binfmts.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/binfmts.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/binfmts.h)
- `include/uapi/linux/auxvec.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/auxvec.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/auxvec.h)
- `kernel/fork.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/fork.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/fork.c)
- `kernel/sys.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/sys.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/sys.c)
- `security/commoncap.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/commoncap.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/commoncap.c)
- `fs/proc/base.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/proc/base.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/proc/base.c)
- `include/linux/sched/exec_state.h`: 6.18.66: ruta ausente (404) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/sched/exec_state.h)
- `Documentation/admin-guide/binfmt-misc.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/admin-guide/binfmt-misc.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/admin-guide/binfmt-misc.rst)
- `tools/testing/selftests/exec/binfmt_misc_transparent.c`: 6.18.66: ruta ausente (404) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/exec/binfmt_misc_transparent.c)
- `tools/testing/selftests/exec/binfmt_misc_loader.c`: 6.18.66: ruta ausente (404) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/exec/binfmt_misc_loader.c)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
