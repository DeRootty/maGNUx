# init_module(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/init_module.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Free Software Foundation, Inc.; Copyright 2012, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/init_module.2`; SHA-256 `06aac256685c9f3891bc636f2ac35bfedab9cbe3ed1f621379546284616a6652`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 2.

## Nombre

`init_module, finit_module` - cargar un módulo de núcleo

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

`Note`: glibc no proporciona envolturas para estas llamadas al sistema, lo que requiere el uso de `syscall(2)`.

## Descripción

`init_module()` carga una imagen `ELF` en el espacio del núcleo, realiza cualquier reubicación de símbolos necesaria, inicializa los parámetros del módulo a los valores proporcionados por el callador, y luego ejecuta la función `init` del módulo. Esta llamada al sistema requiere privilegio.

El argumento `module_image` apunta a un buffer que contiene la imagen binaria que se carga; `size` especifica el tamaño de ese búfer. La imagen del módulo debe ser una imagen válida `ELF`, construida para el núcleo de ejecución.

El argumento `param_values` es una cadena que contiene especificaciones delimitadas por espacio de los valores para los parámetros del módulo (definidos dentro del módulo utilizando `module_param()` y `module_param_array()`). El núcleo analiza esta cadena e inicializa los parámetros especificados. Cada una de las especificaciones del parámetro tiene el formulario:

`name`[`=`*valor*[`,`*valor*...]]

El parámetro `name` es uno de los definidos dentro del módulo utilizando `module_param`() (ver el archivo fuente del kernel de Linux `include/linux/moduleparam.h`). El parámetro `value` es opcional en el caso de los parámetros `bool` y `invbool`. Los valores para los parámetros de matriz se especifican como una lista separada por coma.

### `finit_module`()

El `finit_module()` la llamada al sistema es como `init_module()`, pero lee el módulo que se carga desde el descriptor de archivo `fd`. Es útil cuando la autenticidad de un módulo de núcleo se puede determinar desde su ubicación en el sistema de archivos; en los casos en que es posible, se puede evitar la sobrecarga de utilizar módulos criptográficos para determinar la autenticidad de un módulo. `param_values` argumentación es como `init_module()`.

El argumento `flags` modifica la operación de `finit_module()`. Es un valor de máscara de bit creado por ORing juntos cero o más de las siguientes indicadores:

`MODULE_INIT_IGNORE_MODVERSIONS`

: Ignora los hashes de la versión del símbolo.

`MODULE_INIT_IGNORE_VERMAGIC`

: Ignora la versión del núcleo magia.

`MODULE_INIT_COMPRESSED_FILE` (desde Linux 5.17)

: Use descompresión de módulos en canal.

Hay algunos controles de seguridad incorporados en un módulo para asegurar que coincida con el núcleo en el que se carga. Estos cheques se registran cuando el módulo se construye y verifica cuando se carga el módulo. En primer lugar, el módulo registra una cadena "vermagic" que contiene el número de versión del núcleo y características prominentes (como el tipo `CPU`). En segundo lugar, si el módulo fue construido con la opción de configuración `CONFIG_MODVERSIONS` activado, se registra una versión hash para cada símbolo del módulo. Este hash se basa en los tipos de argumentos y el valor de retorno de la función que se llama por el símbolo. En este caso, se ignora el número de versión del kernel dentro de la cadena "vermagic", ya que se supone que la versión de símbolo tiene el número suficientemente confiable.

Utilizando el indicador `MODULE_INIT_IGNORE_VERMAGIC` indica que se debe ignorar la cadena "vermagic", y el indicador `MODULE_INIT_IGNORE_MODVERSIONS` indica que se debe ignorar la versión del símbolo. Si el núcleo se construye para permitir la carga forzada (es decir, configurada con `CONFIG_MODULE_FORCE_LOAD`), entonces la carga continúa, de lo contrario falla con el error `ENOEXEC` como se espera para los módulos malformados.

Si el núcleo se construyó con `CONFIG_MODULE_DECOMPRESS`, se puede utilizar la función de descompresión en el canal. El código del espacio-usuario puede comprobar si el núcleo admite la descompresión leyendo el atributo `/sys/module/compression`. Si el núcleo soporta la descompresión, el archivo comprimido puede pasar directamente a `finit_module()` utilizando el indicador `MODULE_INIT_COMPRESSED_FILE`. El descompresor del módulo de en el canal soporta los siguientes algoritmos de compresión:

•

: `gzip` (desde Linux 5.17)

•

: `xz` (desde Linux 5.17)

•

: `zstd` (desde Linux 6.2)

El núcleo solo implementa un método de descompresión único. Esto se selecciona durante la generación del módulo en consecuencia al método de compresión elegido en la configuración del kernel.

## Valor de retorno

En caso de éxito, estos sistemas llaman a devolver 0. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EBADMSG` (desde Linux 3.7)

: La firma del módulo es malformada.

`EBUSY`

: Tiempo de espera mientras intenta resolver una referencia de símbolo por este módulo.

`EFAULT`

: Un argumento de dirección se refiere a una ubicación que está fuera del espacio de dirección accesible del proceso.

`ENOKEY` (desde Linux 3.7)

: La firma del módulo es inválida o el núcleo no tiene una clave para este módulo. Este error se devuelve sólo si el núcleo fue configurado con `CONFIG_MODULE_SIG_FORCE`; si el kernel no se configura con esta opción, entonces un módulo inválido o no firmado simplemente taintiza el núcleo.

`ENOMEM`

: Fuera de memoria.

`EPERM`

: El callador no fue privilegiado (no tenía la capacidad `CAP_SYS_MODULE`), o la carga del módulo está deshabilitada (ver `/proc/sys/kernel/modules_disabled` en `proc(5)`).

Los siguientes errores pueden ocurrir adicionalmente para `init_module()`:

`EEXIST`

: Un módulo con este nombre ya está cargado.

`EINVAL`

: `param_values` es inválido, o parte de la imagen `ELF` en `module_image` contiene inconsistencias.

`ENOEXEC`

: La imagen binaria suministrada en `module_image` no es una imagen `ELF`, o es una imagen `ELF` que es inválida o para una arquitectura diferente.

Los siguientes errores pueden ocurrir adicionalmente para `finit_module()`:

`EBADF`

: El archivo a que se refiere `fd` no se abre para la lectura.

`EFBIG`

: El archivo a que se refiere `fd` es demasiado grande.

`EINVAL`

: `flags` es inválido.

`EINVAL`

: Los controles de cordura descompresor fallaron, mientras que la carga de un módulo comprimido con el indicador `MODULE_INIT_COMPRESSED_FILE` set.

`ENOEXEC`

: `fd` no se refiere a un archivo abierto.

`EOPNOTSUPP` (desde Linux 5.17)

: La indicador `MODULE_INIT_COMPRESSED_FILE` se establece para cargar un módulo comprimido, y el núcleo fue construido sin `CONFIG_MODULE_DECOMPRESS`.

`ETXTBSY` (desde Linux 4.7)

: El archivo a que se refiere `fd` se abre para leer-escritura.

Además de los errores anteriores, si la función `init` del módulo se ejecuta y devuelve un error, entonces `init_module()` o `finit_module()` fallas y `errno` se establece al valor de retorno por la función `init`.

## Estándares

Linux.

## Historia

`finit_module()`

: Linux 3.8.

El `init_module()` no se apoya en la llamada al sistema glibc. No se proporciona ninguna declaración en los encabezados glibc, pero, a través de un quirk de historia, versiones glibc antes de glibc 2.23 exportó un `ABI` por esta llamada al sistema. Por lo tanto, para utilizar esta llamada al sistema, es (antes glibc 2.23) suficiente para declarar manualmente la interfaz en su código; alternativamente, puede invocar la llamada al sistema utilizando `syscall(2)`.

### Linux 2.4 y antes

En Linux 2.4 y antes, la llamada al sistema `init_module()` era bastante diferente:

`#include <linux/module.h>`

`int init_module(const char `**nombre***, struct module ****image***);**

(Las aplicaciones de usuario-espacio pueden detectar qué versión de `init_module()` está disponible llamando a `query_module()`; esta última llamada falla con el error `ENOSYS` en Linux 2.6 y más tarde.)

La versión anterior de la llamada al sistema carga la imagen del módulo reubicado apuntada por `image` en el espacio del núcleo y ejecuta la función `init` del módulo. El callador es responsable de proporcionar la imagen reubicada (ya que Linux 2.6, la llamada al sistema `init_module()` hace la reubicación).

La imagen del módulo comienza con una estructura de módulos y sigue el código y los datos según corresponda. Desde Linux 2.2, la estructura del módulo se define como sigue:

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

Se espera que todos los campos punteros, con excepción de `next` y `refs`, se señalen dentro del cuerpo del módulo y se inicialicen según corresponda para el espacio del núcleo, es decir, reubicado con el resto del módulo.

## Notas

La información sobre los módulos cargados actualmente se puede encontrar en `/proc/modules` y en los árboles de archivos bajo los subdirectorios per-module bajo `/sys/module`.

Vea el archivo fuente del kernel de Linux `include/linux/module.h` para información de fondo útil.

## Véase también

`create_module(2)`, `delete_module(2)`, `query_module(2)`, `lsmod(8)`, `modprobe(8)`
