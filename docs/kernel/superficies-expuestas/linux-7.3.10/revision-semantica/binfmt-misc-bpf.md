# binfmt_misc BPF: tipo B y contrato de selección dinámica

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto del lote 010](lote-010.json)

**6.18.66 → 7.3.10**, commits `2c7bb1d0212c23234a9f85123eb7a36eecc76776` y `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados. Las estructuras internas se citan como evidencia de efectos observables, no como una API pública de C. No se ha compilado ni ejecutado el kernel.

## 1. Incorporación

CONFIG_BINFMT_MISC_BPF es una opción nueva (requiere BINFMT_MISC=y, BPF_SYSCALL, BPF_JIT y DEBUG_INFO_BTF). Se incorpora fs/binfmt_misc_bpf.c. La interfaz expuesta combina el registro escrito en binfmt_misc con BPF struct_ops, no introduce número de syscall. El tipo B referencia por nombre un struct_ops binfmt_misc_ops registrado, con match y load obligatorios y sleepable. El nombre del handler ocupa un campo de 16 bytes (incluido terminador) y la identidad de búsqueda combina nombre y user namespace del registro. Duplicado en ese namespace da EEXIST. Si no está compilado el soporte B, el parser rechaza el tipo (EINVAL); si no existe el handler para el namespace del montaje, el registro devuelve ENOENT. En B los campos offset, magic y mask deben estar vacíos; el campo interpreter contiene el nombre del handler. Solo la directiva D es válida como flag de registro de B: los flags de invocación se eligen por ejecución.

Una entrada mantiene referencia al struct_ops, incluso cuando deja de estar disponible para nuevas activaciones por desvinculación. Hay que separar el ámbito de búsqueda del handler (mismo user namespace) de la herencia de entradas ya instaladas por la instancia efectiva de binfmt_misc de un ancestro. El contrato no es que cualquier escritor de un montaje pueda cargar BPF: se mantienen comprobaciones de carga y enlace, políticas, permisos y restricciones de configuración. No se certifica aquí toda la autorización de BPF.

## 2. Dos fases de selección

match determina si se aplica una entrada, incluso leyendo más allá del prefijo de magic mediante los mecanismos BPF permitidos. El recorrido sigue la prioridad de las entradas publicadas y se detiene en la primera coincidencia. load selecciona un intérprete por ruta absoluta o nombre de un vínculo previo. No se ejecutan los siguientes handlers de la misma lista si load retorna error: se propaga el error válido; positivo o fuera de rango se traduce a ENOEXEC, que permite continuar con otros formatos de binario, no con otra entrada de esa lista. Retorno 0 sin selección también da ENOEXEC. La búsqueda general search_binary_handler permanece, incluida security_bprm_check y la condición point_of_no_return. 

| Kfunc nueva (BTF) | Contrato localizado |
|---|---|
| bpf_binprm_set_interp | Ruta absoluta terminada en NUL dentro del tamaño proporcionado; longitud < PATH_MAX; reemplaza selección previa y su FD retenido |
| bpf_binprm_select_interp | Nombre de vínculo existente; inexistente o demasiado largo: ENOENT; reemplaza selección anterior |
| bpf_binprm_set_interp_arg | Una cadena de argumento no vacía, terminada en NUL; sustituye una anterior; se inserta entre intérprete y nombre del binario en modo clásico |
| bpf_binprm_set_flags | Reemplaza el conjunto de flags (0 limpia); EINVAL si bit desconocido o combinación inválida |

Las cuatro se registran como KF_SLEEPABLE y el filtro del verificador las restringe a load del struct_ops binfmt_misc_ops (no a match). La interfaz de BPF es por BTF/kfunc: se registra su contrato en este árbol, no una API C de aplicación estable derivada de include/linux. Otros errores de copia, memoria, longitud o apertura se mantienen separados; no se asegura lista exhaustiva de errno.

| Valor de BTF enum bpf_binprm_flags | Efecto |
|---|---|
| 1 (PRESERVE_ARGV0) | P |
| 2 (CREDENTIALS) | C, implica entrega de FD |
| 4 (EXECFD) | O |
| 8 (TRANSPARENT) | T, implica entrega de FD; excluye P |
| 16 (LOADER) | L, excluye todos los demás flags |

El argumento adicional no se admite con T ni L: load_misc_binary da EINVAL si se ha preparado uno en estos modos. En ejecución por ruta se abre con las credenciales de la tarea que ejecuta, no del autor del programa BPF.

## 3. Vínculos preabiertos, sellado y salida

Para una entrada B todavía no publicada (registrada con D), escritura de `+nombre ruta_absoluta` en su archivo vincula un intérprete. Nombre de 1 a 32 caracteres ASCII gráficos; la ruta es el resto después del primer espacio, puede incluir espacios; no admite NUL embebido en el comando según la comprobación de longitud. Cada vínculo abre el archivo con la credencial de apertura de ese FD de control; se carga cuota a la identidad del escritor como en [binfmt_misc](binfmt-misc.md). Máximo de 100 vínculos por entrada, además del límite por user namespace y UID. Nombres duplicados EEXIST; exceso ENOSPC; primer 1 publica y sella la configuración, posteriores vinculaciones EBUSY incluso si luego se deshabilita; eliminación concurrente puede dar ENOENT. Write en entrada de tipo distinto a B con + devuelve EINVAL.

Lectura de entrada B muestra estado, línea bpf con nombre del handler, cero o más líneas bpf-interpreter con nombre y ruta guardada, y flags. No hay campos magic/extension. La ruta impresa acredita qué nombre se usó al abrir, no cuál sería hoy el inode resuelto. Tras la primera publicación no se cambia el conjunto, y la selección por nombre mantiene la referencia al objeto de archivo. No usar texto de estado como evidencia de que determinada ejecución haya ocurrido.

## 4. Validación

El harness binfmt_misc_bpf de destino contiene casos para selección fija, interpretación relativa al binario, transparencia, sustitución de loader y vínculos; su Makefile condiciona los artefactos a herramientas y BTF/libbpf. Probar match y load, verificador (incluido rechazo en match), ausencia de handler, errores y fallback ENOEXEC, competencia con reglas estáticas, reemplazo de selección y flags, cuotas y vida del enlace, namespaces, política LSM y privilegios. No se han ejecutado ni se prescribe implementar esta modalidad para maGNUx.

## Fuentes primarias fijadas

- `fs/binfmt_misc_bpf.c`: 6.18.66: ruta ausente (404) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/binfmt_misc_bpf.c)
- `include/linux/binfmt_misc.h`: 6.18.66: ruta ausente (404) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/binfmt_misc.h)
- `fs/binfmt_misc.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/binfmt_misc.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/binfmt_misc.c)
- `fs/Kconfig.binfmt`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/Kconfig.binfmt) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/Kconfig.binfmt)
- `fs/exec.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/exec.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/exec.c)
- `Documentation/admin-guide/binfmt-misc.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/admin-guide/binfmt-misc.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/admin-guide/binfmt-misc.rst)
- `tools/testing/selftests/exec/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/exec/Makefile) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/exec/Makefile)
- `tools/testing/selftests/exec/binfmt_misc_bpf.c`: 6.18.66: ruta ausente (404) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/exec/binfmt_misc_bpf.c)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
