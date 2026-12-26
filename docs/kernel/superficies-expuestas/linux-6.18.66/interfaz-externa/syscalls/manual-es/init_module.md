# init_module(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/init_module.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-059.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1996, Free Software Foundation, Inc.; Copyright 2012, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/init_module.2`; SHA-256 `06aac256685c9f3891bc636f2ac35bfedab9cbe3ed1f621379546284616a6652`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 2.

## Nombre

`init_module, finit_module` - cargar un módulo del núcleo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/module.h>    /* Definition of MODULE_* constants */
#include <sys/syscall.h>     /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(unsigned long size;
            SYS_init_module,
            void module_image[size], unsigned long size,
            const char *param_values);
int syscall(SYS_finit_module, int fd,
            const char *param_values, int flags);
```

**Nota.** glibc no proporciona funciones de biblioteca que encapsulen estas llamadas al sistema, por lo que es necesario utilizar `syscall(2)`.

## Descripción

`init_module()` carga una imagen ELF en el espacio del núcleo, realiza las reubicaciones de símbolos necesarias, inicializa los parámetros del módulo con los valores que proporciona el proceso invocante y, por último, ejecuta la función `init` del módulo. Esta llamada requiere privilegios.

El argumento `module_image` apunta a un búfer que contiene la imagen binaria que se va a cargar. El argumento `size` indica el tamaño del búfer. La imagen debe ser una imagen ELF válida, compilada para el núcleo en ejecución.

El argumento `param_values` es una cadena que especifica los valores de los parámetros definidos en el módulo mediante `module_param()` y `module_param_array()`. Las especificaciones se separan con espacios. El núcleo analiza la cadena e inicializa los parámetros indicados. Cada especificación tiene la forma siguiente.

`name[=value[,value...]]`

El nombre `name` corresponde a un parámetro definido en el módulo mediante `module_param()`. Véase el archivo `include/linux/moduleparam.h` del código fuente de Linux. En los parámetros de tipo `bool` e `invbool`, el valor `value` es opcional. Para los parámetros de tipo vector, los valores se indican en una lista separada por comas.

### `finit_module()`

`finit_module()` funciona como `init_module()`, pero lee el módulo desde el descriptor de archivo `fd`. Resulta útil cuando la ubicación del módulo en el sistema de archivos permite determinar su autenticidad. En esos casos se puede evitar el coste adicional de recurrir a módulos firmados criptográficamente para determinarla. El argumento `param_values` tiene el mismo significado que en `init_module()`.

El argumento `flags` modifica el comportamiento de `finit_module()`. Es una máscara de bits que se obtiene al combinar mediante una operación OR bit a bit cero o más de los indicadores siguientes.

`MODULE_INIT_IGNORE_MODVERSIONS`

: Omite la comprobación de los valores hash de versión de los símbolos.

`MODULE_INIT_IGNORE_VERMAGIC`

: Omite la comprobación de la cadena de identificación de la versión del núcleo (`vermagic`).

`MODULE_INIT_COMPRESSED_FILE` (desde Linux 5.17)

: Solicita que el propio núcleo descomprima el módulo.

Al compilar el módulo se registran datos que permiten comprobar su compatibilidad con el núcleo en el momento de la carga. En primer lugar, el módulo registra una cadena `vermagic` que contiene el número de versión del núcleo y características relevantes, como el tipo de CPU. En segundo lugar, si se compiló el módulo con `CONFIG_MODVERSIONS` activada, se registra un hash de versión por cada símbolo que utiliza el módulo. Este hash se basa en los tipos de los argumentos y del valor de retorno de la función identificada por el símbolo. En ese caso se omite el número de versión del núcleo incluido en `vermagic`, ya que los hashes de versión de los símbolos se consideran suficientemente fiables.

`MODULE_INIT_IGNORE_VERMAGIC` indica que se debe ignorar la cadena `vermagic` y `MODULE_INIT_IGNORE_MODVERSIONS` indica que se deben ignorar los hashes de versión de los símbolos. Si el núcleo se compiló con `CONFIG_MODULE_FORCE_LOAD` para permitir la carga forzada, la carga continúa. En caso contrario, falla con `ENOEXEC`, como ocurre con los módulos mal formados.

Si el núcleo se compiló con `CONFIG_MODULE_DECOMPRESS`, puede descomprimir módulos. Los programas del espacio de usuario pueden consultar el atributo `/sys/module/compression` para averiguar si el núcleo ofrece esta función. Si la admite, se puede pasar el archivo comprimido directamente a `finit_module()` con el indicador `MODULE_INIT_COMPRESSED_FILE`. El descompresor de módulos del núcleo admite los siguientes algoritmos.

- `gzip` (desde Linux 5.17)
- `xz` (desde Linux 5.17)
- `zstd` (desde Linux 6.2)

Cada compilación del núcleo incorpora un único método de descompresión. Se selecciona al generar los módulos de acuerdo con el método de compresión elegido en la configuración del núcleo.

## Valor de retorno

En caso de éxito, ambas llamadas devuelven `0`. En caso de error, devuelven `-1` y establecen `errno` para indicar la causa.

## Errores

`EBADMSG` (desde Linux 3.7)

: El formato de la firma del módulo es incorrecto.

`EBUSY`

: Se agotó el tiempo de espera al intentar resolver una referencia del módulo a un símbolo.

`EFAULT`

: Una dirección pasada como argumento quedaba fuera del espacio de direcciones accesible para el proceso.

`ENOKEY` (desde Linux 3.7)

: La firma del módulo no es válida o el núcleo carece de una clave para ese módulo. Según el manual, este error solo se devuelve si el núcleo se configuró con `CONFIG_MODULE_SIG_FORCE`. Sin esa opción, la carga de un módulo con firma no válida o sin firma deja una marca en el núcleo (*taint*).

`ENOMEM`

: No hay memoria suficiente.

`EPERM`

: El proceso invocante carecía de la capacidad `CAP_SYS_MODULE` o la carga de módulos está deshabilitada. Véase `/proc/sys/kernel/modules_disabled` en `proc(5)`.

En `init_module()` también pueden producirse los siguientes errores.

`EEXIST`

: Ya hay un módulo cargado con ese nombre.

`EINVAL`

: `param_values` no es válido o alguna parte de la imagen ELF de `module_image` contiene incoherencias.

`ENOEXEC`

: La imagen binaria de `module_image` no está en formato ELF, es una imagen ELF no válida o corresponde a otra arquitectura.

En `finit_module()` también pueden producirse los siguientes errores.

`EBADF`

: El archivo al que hace referencia `fd` no está abierto para lectura.

`EFBIG`

: El archivo al que hace referencia `fd` es demasiado grande.

`EINVAL`

: El valor de `flags` no es válido.

`EINVAL`

: Fallaron las comprobaciones de coherencia del descompresor al cargar un módulo comprimido con el indicador `MODULE_INIT_COMPRESSED_FILE`.

`ENOEXEC`

: `fd` no hace referencia a un archivo abierto.

`EOPNOTSUPP` (desde Linux 5.17)

: Se especificó `MODULE_INIT_COMPRESSED_FILE` para cargar un módulo comprimido, pero el núcleo se compiló sin `CONFIG_MODULE_DECOMPRESS`.

`ETXTBSY` (desde Linux 4.7)

: El archivo al que hace referencia `fd` está abierto para lectura y escritura.

Además de los errores anteriores, si se ejecuta la función `init` del módulo y esta devuelve un error, la llamada a `init_module()` o `finit_module()` falla y `errno` indica el error devuelto por `init`.

## Estándares

Linux.

## Historia

`finit_module()`

: Linux 3.8.

glibc no ofrece una función para invocar `init_module()` ni declara la interfaz en sus cabeceras. Por motivos históricos, las versiones anteriores a glibc 2.23 sí exportaban una interfaz binaria (ABI) para esta llamada al sistema. En esas versiones bastaba con declarar manualmente la interfaz en el código. También se puede recurrir a `syscall(2)`.

### Linux 2.4 y versiones anteriores

En Linux 2.4 y versiones anteriores, la interfaz de `init_module()` era muy distinta.

`#include <linux/module.h>`

`int init_module(const char *name, struct module *image);`

Las aplicaciones del espacio de usuario pueden determinar qué versión de `init_module()` está disponible mediante `query_module()`. Esta última llamada falla con `ENOSYS` en Linux 2.6 y versiones posteriores.

La versión antigua carga en el espacio del núcleo la imagen ya reubicada a la que apunta `image` y ejecuta la función `init` del módulo. El proceso invocante debía proporcionar la imagen reubicada. Desde Linux 2.6, la propia llamada `init_module()` realiza la reubicación.

La imagen del módulo comienza con una estructura `module`, seguida del código y los datos que correspondan. A partir de Linux 2.2, la estructura de esta interfaz antigua se definía así.

```
struct module {

    unsigned long         size_of_struct;

    struct module        *next;

    const char           *name;

    unsigned long         size;

    long                  usecount;

    unsigned long         flags;

    unsigned int          nsyms;

    unsigned int          ndeps;

    struct module_symbol *syms;

    struct module_ref    *deps;

    struct module_ref    *refs;

    typeof(int (void))   *init;

    typeof(void (void))  *cleanup;

    const struct exception_table_entry *ex_table_start;

    const struct exception_table_entry *ex_table_end;
#ifdef __alpha__

    unsigned long gp;
#endif
};
```

Salvo `next` y `refs`, todos los campos de tipo puntero deben apuntar al interior del módulo e inicializarse para el espacio del núcleo. Esto implica reubicarlos junto con el resto del módulo.

## Notas

Se puede consultar información sobre los módulos cargados en `/proc/modules` y en los árboles de archivos de los subdirectorios que corresponden a cada módulo en `/sys/module`.

El archivo `include/linux/module.h` del código fuente de Linux ofrece información adicional.

## Véase también

`create_module(2)`, `delete_module(2)`, `query_module(2)`, `lsmod(8)`, `modprobe(8)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
