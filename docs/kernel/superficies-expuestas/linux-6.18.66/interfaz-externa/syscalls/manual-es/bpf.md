# bpf(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/bpf.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2015, Alexei Starovoitov <ast@kernel.org>; Copyright 2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/bpf.2`; SHA-256 `cb489fcc275c06b348f80777428eabae85e13b96cae72d310af7fd05919661de`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 3.

## Nombre

`bpf` - realizar un comando en un mapa o programa extendido `BPF`

## Sinopsis

```
#include <linux/bpf.h>
```

```
int bpf(int cmd, union bpf_attr *attr, unsigned int size);
```

## Descripción

La llamada al sistema `bpf()` realiza una gama de operaciones relacionadas con filtros de paquete extendidos de Berkeley. Extended `BPF` (o eBPF) es similar al original ("clásico") `BPF` (cBPF) utilizado para filtrar paquetes de red. Tanto para programas de cBPF como para programas eBPF, el núcleo analiza estadísticamente los programas antes de cargarlos, con el fin de asegurar que no pueden dañar el sistema de ejecución.

eBPF extiende cBPF de múltiples maneras, incluyendo la capacidad de llamar a un conjunto fijo de funciones de ayuda en canal (a través de la extensión `BPF_CALL` opcode proporcionada por eBPF) y acceder a estructuras de datos compartidas como mapas eBPF.

### Extended `BPF` Design/Architecture

Los mapas eBPF son una estructura genérica de datos para el almacenamiento de diferentes tipos de datos. Los tipos de datos generalmente se tratan como bloques binarios, por lo que un usuario simplemente especifica el tamaño de la clave y el tamaño del valor en el tiempo de creación de mapas. En otras palabras, una clave/valor para un mapa dado puede tener una estructura arbitraria.

Un proceso de usuario puede crear múltiples mapas (con clave/valor-pairs siendo bytes opaque de datos) y acceder a ellos a través de descriptores de archivos. Diferentes programas eBPF pueden acceder a los mismos mapas en paralelo. Depende del proceso de usuario y el programa eBPF para decidir qué almacenan dentro de mapas.

Hay un tipo de mapa especial, llamado array de programa. Este tipo de mapa almacena descriptores de archivos refiriéndose a otros programas de eBPF. Cuando se realiza una búsqueda en el mapa, el flujo de programa se redirige en el lugar al comienzo de otro programa de eBPF y no vuelve al programa de llamadas. El nivel de anidación tiene un límite fijo de 32, por lo que los bucles infinitos no pueden ser elaborados. En el momento de ejecución, los descriptores de archivo del programa almacenados en el mapa pueden ser modificados, por lo que la funcionalidad del programa puede ser alterada en función de requisitos específicos. Todos los programas a los que se refiere en un mapa de los programas deben haber sido previamente cargados en el núcleo a través de `bpf()`. Si un mapa falla, el programa actual continúa su ejecución. `BPF_MAP_TYPE_PROG_ARRAY` abajo para más detalles.

Generalmente, los programas eBPF se cargan por el proceso de usuario y se descargan automáticamente cuando el proceso sale. En algunos casos, por ejemplo, `tc-bpf(8)`, el programa seguirá manteniendo la vida dentro del núcleo incluso después del proceso que cargó el programa. En ese caso, el subsistema tc tiene una referencia al programa eBPF después de que el descriptor de archivos haya sido cerrado por el programa de espacio-usuario. Así, si un programa específico continúa viviendo dentro del núcleo depende de cómo se adjunta más a un subsistema de núcleo dado después de que se cargara a través de `bpf()`.

Cada programa eBPF es un conjunto de instrucciones que es seguro para ejecutar hasta su finalización. Un verificador de canal determina estadísticamente que el programa eBPF termina y es seguro de ejecutar. Durante la verificación, el kernel aumenta los recuentos de referencia para cada uno de los mapas que utiliza el programa eBPF, de modo que los mapas adjuntos no se pueden eliminar hasta que el programa se descarga.

Los programas eBPF pueden ser anexados a diferentes eventos. Estos eventos pueden ser la llegada de paquetes de red, eventos de localización, eventos de clasificación por disciplinas de búsqueda de red (para programas eBPF adjuntos a un clasificatorio `tc(8)`), y otros tipos que pueden ser añadidos en el futuro. Un nuevo evento activa la ejecución del programa eBPF, que puede almacenar información sobre el evento en mapas eBPF.

El mismo programa eBPF se puede adjuntar a múltiples eventos y diferentes programas eBPF pueden acceder al mismo mapa:

```
tracing     tracing    tracing    packet      packet     packet
event A     event B    event C    on eth0     on eth1    on eth2

 |             |         |          |           |          ^

 |             |         |          |           v          |

 --> tracing <--     tracing      socket    tc ingress   tc egress

      prog_1          prog_2      prog_3    classifier    action

      |  |              |           |         prog_4      prog_5

   |---  -----|  |------|          map_3        |           |

 map_1       map_2                              --| map_4 |--
```

### Argumentos

La operación a realizar por la llamada `bpf()` sistema está determinada por el argumento `cmd`. Cada operación toma un argumento acompañante, proporcionado vía `attr`, que es un puntero a una unión de tipo `bpf_attr` (ver abajo). Los campos y rellenos no utilizados deben ser eliminados antes de la llamada.El argumento `size` es el tamaño del sindicato señalado por `attr`.

El valor proporcionado en `cmd` es uno de los siguientes:

`BPF_MAP_CREATE`

: Cree un mapa y devuelva un descriptor de archivos que se refiere al mapa. La indicador descriptor de archivo close-on-exec (véase `fcntl(2)`) está habilitada automáticamente para el nuevo descriptor de archivos.

`BPF_MAP_LOOKUP_ELEM`

: Busque un elemento por clave en un mapa especificado y devuelva su valor.

`BPF_MAP_UPDATE_ELEM`

: Cree o actualice un elemento (parejo de tecla/valor) en un mapa especificado.

`BPF_MAP_DELETE_ELEM`

: Busque y elimine un elemento por clave en un mapa especificado.

`BPF_MAP_GET_NEXT_KEY`

: Busque un elemento por clave en un mapa especificado y devuelva la clave del siguiente elemento.

`BPF_PROG_LOAD`

: Verifica y carga un programa eBPF, devolviendo un nuevo descriptor de archivos asociado con el programa. La indicador descriptor de archivo close-on-exec (véase `fcntl(2)`) está habilitada automáticamente para el nuevo descriptor de archivos.

: El sindicato `bpf_attr` consiste en varias estructuras anónimas que se utilizan por diferentes comandos `bpf()`:

```
union bpf_attr {

    struct {    /* Used by BPF_MAP_CREATE */

        __u32         map_type;

        __u32         key_size;    /* size of key in bytes */

        __u32         value_size;  /* size of value in bytes */

        __u32         max_entries; /* maximum number of entries

                                      in a map */

    };

    struct {    /* Used by BPF_MAP_*_ELEM and BPF_MAP_GET_NEXT_KEY

                   commands */

        __u32         map_fd;

        __aligned_u64 key;

        union {

            __aligned_u64 value;

            __aligned_u64 next_key;

        };

        __u64         flags;

    };

    struct {    /* Used by BPF_PROG_LOAD */

        __u32         prog_type;

        __u32         insn_cnt;

        __aligned_u64 insns;      /* 'const struct bpf_insn *' */

        __aligned_u64 license;    /* 'const char *' */

        __u32         log_level;  /* verbosity level of verifier */

        __u32         log_size;   /* size of user buffer */

        __aligned_u64 log_buf;    /* user supplied 'char *'

                                     buffer */

        __u32         kern_version;

                                  /* checked when prog_type=kprobe

                                     (since Linux 4.1) */

    };
} __attribute__((aligned(8)));
```

### mapas eBPF

Los mapas son una estructura genérica de datos para el almacenamiento de diferentes tipos de datos. Permiten compartir datos entre los programas del kernel de eBPF, y también entre aplicaciones del kernel y del espacio de usuario.

Cada tipo de mapa tiene los siguientes atributos:

•

: Tipo

•

: máximo número de elementos

•

: tamaño clave en bytes

•

: tamaño del valor en bytes

Las siguientes funciones de envoltura demuestran cómo se pueden utilizar varios comandos `bpf()` para acceder a los mapas. Las funciones utilizan el argumento `cmd` para invocar diferentes operaciones.

`BPF_MAP_CREATE`

: El comando `BPF_MAP_CREATE` crea un nuevo mapa, devolviendo un nuevo descriptor de archivos que se refiere al mapa.

:

```
int
bpf_create_map(enum bpf_map_type map_type,

               unsigned int key_size,

               unsigned int value_size,

               unsigned int max_entries)
{

    union bpf_attr attr = {

        .map_type    = map_type,

        .key_size    = key_size,

        .value_size  = value_size,

        .max_entries = max_entries

    };

    return bpf(BPF_MAP_CREATE, &attr, sizeof(attr));
}
    
```

: El nuevo mapa tiene el tipo especificado por `map_type`, y atributos especificados en `key_size`, `value_size`, y `max_entries`. En caso de éxito, esta operación devuelve un descriptor de archivos. En caso de error, -1 es devuelto y `errno` se establece a `EINVAL`, `EPERM`, o `ENOMEM`.

: Los atributos `key_size` y `value_size` serán utilizados por el verificador durante la carga del programa para comprobar que el programa está llamando **`bpf_map`__elem**() funciones de ayuda con una correctamente inicializada `key` y para comprobar que el programa no accede al elemento de mapa `value` más allá de la especificada `value_size`. Por ejemplo, cuando se crea un mapa con un `key_size` de 8 y el programa

```
bpf_map_lookup_elem(map_fd, fp - 4)
    
```

: el programa será rechazado, ya que la función de ayuda en canal:

```
bpf_map_lookup_elem(map_fd, void *key)
    
```

: espera leer 8 bytes desde la ubicación señalada por `key`, pero la `fp - 4` (donde `fp` es la parte superior de la pila) dirección de inicio causará acceso a pilas fuera de límites.

: De manera similar, cuando se crea un mapa con `value_size` de 1 y el programa eBPF contiene :

```
value = bpf_map_lookup_elem(...);
*(u32 *) value = 1;
    
```

: el programa será rechazado, ya que accede al puntero `value` más allá del límite especificado 1 byte `value_size`.

: Actualmente, se admiten los siguientes valores para `map_type`:

```
enum bpf_map_type {

    BPF_MAP_TYPE_UNSPEC,  /* Reserve 0 as invalid map type */

    BPF_MAP_TYPE_HASH,

    BPF_MAP_TYPE_ARRAY,

    BPF_MAP_TYPE_PROG_ARRAY,

    BPF_MAP_TYPE_PERF_EVENT_ARRAY,

    BPF_MAP_TYPE_PERCPU_HASH,

    BPF_MAP_TYPE_PERCPU_ARRAY,

    BPF_MAP_TYPE_STACK_TRACE,

    BPF_MAP_TYPE_CGROUP_ARRAY,

    BPF_MAP_TYPE_LRU_HASH,

    BPF_MAP_TYPE_LRU_PERCPU_HASH,

    BPF_MAP_TYPE_LPM_TRIE,

    BPF_MAP_TYPE_ARRAY_OF_MAPS,

    BPF_MAP_TYPE_HASH_OF_MAPS,

    BPF_MAP_TYPE_DEVMAP,

    BPF_MAP_TYPE_SOCKMAP,

    BPF_MAP_TYPE_CPUMAP,

    BPF_MAP_TYPE_XSKMAP,

    BPF_MAP_TYPE_SOCKHASH,

    BPF_MAP_TYPE_CGROUP_STORAGE,

    BPF_MAP_TYPE_REUSEPORT_SOCKARRAY,

    BPF_MAP_TYPE_PERCPU_CGROUP_STORAGE,

    BPF_MAP_TYPE_QUEUE,

    BPF_MAP_TYPE_STACK,

    /* See /usr/include/linux/bpf.h for the full list.  */
};
    
```

: `map_type` selecciona una de las implementaciones de mapas disponibles en el núcleo. Para todos los tipos de mapas, los programas eBPF acceden a mapas con las mismas funciones `bpf_map_lookup_elem()` y `bpf_map_update_elem()` helper. A continuación se presentan más detalles de los diferentes tipos de mapa.

`BPF_MAP_LOOKUP_ELEM`

: El comando `BPF_MAP_LOOKUP_ELEM` busca un elemento con un `key` dado en el mapa a que se refiere el descriptor de ficheros `fd`.

:

```
int
bpf_lookup_elem(int fd, const void *key, void *value)
{

    union bpf_attr attr = {

        .map_fd = fd,

        .key    = ptr_to_u64(key),

        .value  = ptr_to_u64(value),

    };

    return bpf(BPF_MAP_LOOKUP_ELEM, &attr, sizeof(attr));
}
    
```

: Si se encuentra un elemento, la operación devuelve cero y almacena el valor del elemento en `value`, que debe apuntar a un búfer de `value_size` bytes.

: Si no se encuentra ningún elemento, la operación vuelve a -1 y establece `errno` a `ENOENT`.

`BPF_MAP_UPDATE_ELEM`

: El comando `BPF_MAP_UPDATE_ELEM` crea o actualiza un elemento con un `key/value` dado en el mapa a que se refiere el descriptor de ficheros `fd`.

:

```
int
bpf_update_elem(int fd, const void *key, const void *value,

                uint64_t flags)
{

    union bpf_attr attr = {

        .map_fd = fd,

        .key    = ptr_to_u64(key),

        .value  = ptr_to_u64(value),

        .flags  = flags,

    };

    return bpf(BPF_MAP_UPDATE_ELEM, &attr, sizeof(attr));
}
    
```

: El argumento `flags` debe especificarse como uno de los siguientes:

`BPF_ANY`

: Cree un nuevo elemento o actualice un elemento existente.

`BPF_NOEXIST`

: Cree un nuevo elemento sólo si no existiera.

`BPF_EXIST`

: Actualizar un elemento existente.

: En caso de éxito, la operación devuelve cero. En error, -1 es devuelto y `errno` se establece a `EINVAL`, `EPERM`, `ENOMEM`, o `E2BIG`. `E2BIG` indica que el número de elementos en el mapa alcanzó el límite `max_entries` especificado en el tiempo de creación del mapa. `EEXIST` será devuelto si `flags` especifica `BPF_NOEXIST` y el elemento con `key` ya existe en el mapa. `ENOENT` será devuelto si `flags` especifica `BPF_EXIST` y el elemento con `key` no existe en el mapa.

`BPF_MAP_DELETE_ELEM`

: El comando `BPF_MAP_DELETE_ELEM` elimina el elemento cuya clave es `key` del mapa a que se refiere el descriptor de ficheros `fd`.

:

```
int
bpf_delete_elem(int fd, const void *key)
{

    union bpf_attr attr = {

        .map_fd = fd,

        .key    = ptr_to_u64(key),

    };

    return bpf(BPF_MAP_DELETE_ELEM, &attr, sizeof(attr));
}
    
```

: En caso de éxito, se devuelve cero. Si el elemento no se encuentra, -1 es devuelto y `errno` se establece a `ENOENT`.

`BPF_MAP_GET_NEXT_KEY`

: El comando `BPF_MAP_GET_NEXT_KEY` busca un elemento por `key` en el mapa a que se refiere el descriptor de fichero `fd` y establece el puntero `next_key` a la clave del siguiente elemento.

:

```
int
bpf_get_next_key(int fd, const void *key, void *next_key)
{

    union bpf_attr attr = {

        .map_fd   = fd,

        .key      = ptr_to_u64(key),

        .next_key = ptr_to_u64(next_key),

    };

    return bpf(BPF_MAP_GET_NEXT_KEY, &attr, sizeof(attr));
}
    
```

: Si `key` se encuentra, la operación devuelve cero y establece el `next_key` puntero a la clave del siguiente elemento. Si `key` no se encuentra, la operación devuelve cero y establece la `next_key` puntero a la clave del primer elemento. Si `key` es el último elemento, -1 es devuelto y `errno` está listo `ENOENT`. Otros posibles `errno` valores `ENOMEM`, `EFAULT`, `EPERM`, y `EINVAL`. Este método se puede utilizar para iterar sobre todos los elementos del mapa.

`close(map_fd)`

: Eliminar el mapa a que se refiere el descriptor de archivos `map_fd`. Cuando el programa de usuario-espacio que creó una salida de mapa, todos los mapas se eliminarán automáticamente (pero ver `NOTES`).

### Tipos de mapa de eBPF

Se admiten los siguientes tipos de mapas:

`BPF_MAP_TYPE_HASH`

: Los mapas de mesa de hash tienen las siguientes características:

•

: Los mapas son creados y destruidos por programas de espacio-usuario. Tanto los programas de usuario-espacio como los de eBPF pueden realizar búsquedas, actualizaciones y operaciones de eliminación.

•

: El núcleo se encarga de asignar y liberar pares clave/valor.

•

: El ayudante `map_update_elem()` no insertará nuevo elemento cuando se alcance el límite `max_entries`. (Esto asegura que los programas eBPF no pueden agotar la memoria.)

•

: `map_update_elem()` reemplaza los elementos existentes atópicamente.

: Los mapas de mesa de hash están optimizados para la velocidad de búsqueda.

`BPF_MAP_TYPE_ARRAY`

: Los mapas de Array tienen las siguientes características:

•

: Optimizado para una búsqueda más rápida posible. En el futuro el verificador/`JIT` compilador puede reconocer `lookup()` operaciones que emplean una clave constante y optimizarla en puntero constante. Es posible optimizar una clave no constante en aritmética puntero directo, ya que los punteros y `value_size` son constantes para la vida del programa eBPF. En otras palabras, `array_map_lookup_elem()` puede ser 'inlineado' por el verificador/`JIT` mientras preserva el acceso simultáneo a este mapa desde el espacio de usuario.

•

: Todos los elementos de array pre-alocados y cero inicializados en tiempo init

•

: La clave es un índice de matriz, y debe ser exactamente cuatro bytes.

•

: `map_delete_elem()` falla con el error `EINVAL`, ya que los elementos no se pueden eliminar.

•

: `map_update_elem()` reemplaza elementos en una forma `nonatomic`; para actualizaciones atómicas, se debe utilizar un mapa de tabla de hash. Sin embargo hay un caso especial que también puede ser utilizado con arrays: el atómico incorporado `__sync_fetch_and_add()` puede ser utilizado en 32 y 64 bits atomic counters. Por ejemplo, se puede aplicar en el valor entero si representa un contador único, o en caso de múltiples Esto es muy a menudo útil para la agregación y contabilidad de eventos.

: Entre los usos para los mapas de arrays se encuentran los siguientes:

•

: Como variables "global" eBPF: una matriz de elemento 1 cuya clave es (index) 0 y donde el valor es una colección de variables "global" que los programas eBPF pueden utilizar para mantener el estado entre eventos.

•

: Agregar eventos de localización en un conjunto fijo de cubos.

•

: Contabilidad de eventos de networking, por ejemplo, número de paquetes y tamaños de paquetes.

`BPF_MAP_TYPE_PROG_ARRAY` (desde Linux 4.2)

: Un mapa de array de programa es un tipo especial de mapa de array cuyos valores de mapa contienen sólo descriptores de archivos que se refieren a otros programas de eBPF. Así, tanto el `key_size` como `value_size` deben ser exactamente cuatro bytes. Este mapa se utiliza junto con el ayudante `bpf_tail_call()`.

: Esto significa que un programa eBPF con un mapa de matriz de programa adjunto a él puede llamar desde el lado del kernel en:

```
void bpf_tail_call(void *context, void *prog_map,

                   unsigned int index);
    
```

: y por lo tanto, reemplazar su propio flujo de programa con el del programa en el array de programa dado, si está presente. Esto puede ser considerado como una especie de tabla de saltos a un programa diferente de eBPF. El programa invocado entonces reutilizará la misma pila. Cuando se ha realizado un salto en el nuevo programa, ya no volverá al viejo programa.

: Si no se encuentra ningún programa eBPF en el índice dado del array de programa (porque la ranura del mapa no contiene un descriptor de archivo de programa válido, el índice de búsqueda/llave especificado está fuera de límites, o el límite de 32 llamadas anidadas ha sido excedido), la ejecución continúa con el programa actual eBPF. Esto se puede utilizar como un paso de caída para casos predeterminados.

: Un mapa de array de programa es útil, por ejemplo, en la localización o en la red, para manejar llamadas o protocolos individuales del sistema en sus propios subprogramas y utilizar sus identificadores como índice de mapa individual. Este enfoque puede resultar en beneficios de rendimiento, y también hace posible superar el límite máximo de instrucción de un solo programa de EBPF. En entornos dinámicos, un daemon del espacio-usuario podría sustituir atómicos subprogramas individuales en las políticas de ejecución para cambiar el tiempo completo con nuevas conductas.

### eBPF programs

El comando `BPF_PROG_LOAD` se utiliza para cargar un programa eBPF en el núcleo. El valor de retorno de este comando es un nuevo descriptor de archivos asociado con este programa eBPF.

```
char bpf_log_buf[LOG_BUF_SIZE];
int
bpf_prog_load(enum bpf_prog_type type,

              const struct bpf_insn *insns, int insn_cnt,

              const char *license)
{

    union bpf_attr attr = {

        .prog_type = type,

        .insns     = ptr_to_u64(insns),

        .insn_cnt  = insn_cnt,

        .license   = ptr_to_u64(license),

        .log_buf   = ptr_to_u64(bpf_log_buf),

        .log_size  = LOG_BUF_SIZE,

        .log_level = 1,

    };

    return bpf(BPF_PROG_LOAD, &attr, sizeof(attr));
}
```

`prog_type` es uno de los tipos de programas disponibles:

:

```
enum bpf_prog_type {

    BPF_PROG_TYPE_UNSPEC,        /* Reserve 0 as invalid

                                    program type */

    BPF_PROG_TYPE_SOCKET_FILTER,

    BPF_PROG_TYPE_KPROBE,

    BPF_PROG_TYPE_SCHED_CLS,

    BPF_PROG_TYPE_SCHED_ACT,

    BPF_PROG_TYPE_TRACEPOINT,

    BPF_PROG_TYPE_XDP,

    BPF_PROG_TYPE_PERF_EVENT,

    BPF_PROG_TYPE_CGROUP_SKB,

    BPF_PROG_TYPE_CGROUP_SOCK,

    BPF_PROG_TYPE_LWT_IN,

    BPF_PROG_TYPE_LWT_OUT,

    BPF_PROG_TYPE_LWT_XMIT,

    BPF_PROG_TYPE_SOCK_OPS,

    BPF_PROG_TYPE_SK_SKB,

    BPF_PROG_TYPE_CGROUP_DEVICE,

    BPF_PROG_TYPE_SK_MSG,

    BPF_PROG_TYPE_RAW_TRACEPOINT,

    BPF_PROG_TYPE_CGROUP_SOCK_ADDR,

    BPF_PROG_TYPE_LWT_SEG6LOCAL,

    BPF_PROG_TYPE_LIRC_MODE2,

    BPF_PROG_TYPE_SK_REUSEPORT,

    BPF_PROG_TYPE_FLOW_DISSECTOR,

    /* See /usr/include/linux/bpf.h for the full list.  */
};
    
```

Para más detalles de los tipos de programas de eBPF, consulte a continuación.

Los campos restantes de `bpf_attr` se establecen como sigue:

•

: `insns` es una matriz de instrucciones `struct bpf_insn`.

•

: `insn_cnt` es el número de instrucciones en el programa a que se refiere `insns`.

•

: `license` es una cadena de licencia, que debe ser `GPL` compatible para llamar funciones de ayuda marcadas `gpl_only`. (Las reglas de licencia son las mismas que para módulos de kernel, de modo que también se puedan utilizar licencias duales, como "Dual `BSD`/`GPL`".)

•

: `log_buf` es un puntero a un buffer alfamado en el que el verificador en el canal puede almacenar el registro de verificación. Este registro es una cadena multilínea que puede ser verificada por el autor del programa para entender cómo llegó el verificador a la conclusión de que el programa eBPF es inseguro. El formato de la salida puede cambiar en cualquier momento a medida que el verificador evoluciona.

•

: `log_size` tamaño del búfer apuntado por `log_buf`. Si el tamaño del búfer no es lo suficientemente grande para almacenar todos los mensajes verificadores, -1 es devuelto y `errno` se establece a `ENOSPC`.

•

: `log_level` verbosity level of the verifier. Un valor de cero significa que el verificador no proporcionará un registro; en este caso, `log_buf` debe ser un puntero null, y `log_size` debe ser cero.

Aplicando `close(2)` al descriptor de archivos devuelto por `BPF_PROG_LOAD` descargará el programa eBPF (pero ver `NOTES`).

Los mapas son accesibles desde programas eBPF y se utilizan para intercambiar datos entre programas eBPF y entre programas eBPF y programas de usuario-espacio. Por ejemplo, los programas eBPF pueden procesar varios eventos (como kprobe, paquetes) y almacenar sus datos en un mapa, y los programas de usuario-espacio pueden buscar datos del mapa. Por el contrario, los programas de usuario-espacio pueden usar un mapa como mecanismo de configuración, populando el mapa con valores revisados

### Tipos de programa de eBPF

El tipo de programa eBPF (`prog_type`) determina el subconjunto de funciones de ayuda del kernel que el programa puede llamar. El tipo de programa también determina la entrada del programa (contexto) – el formato de `struct bpf_context` (que es el bloque de datos que se pasa al programa eBPF como primer argumento).

Por ejemplo, un programa de localización no tiene exactamente el mismo subconjunto de funciones de ayudador como un programa de filtro socket (aunque pueden tener algunos ayudantes en común). De igual manera, la entrada (contexto) para un programa de localización es un conjunto de valores de registro, mientras que para un filtro socket es un paquete de red.

El conjunto de funciones disponibles para los programas de eBPF de un tipo determinado puede aumentar en el futuro.

Se admiten los siguientes tipos de programas:

`BPF_PROG_TYPE_SOCKET_FILTER` (desde Linux 3.19)

: Actualmente, el conjunto de funciones para `BPF_PROG_TYPE_SOCKET_FILTER` es:

:

```
bpf_map_lookup_elem(map_fd, void *key)

                    /* look up key in a map_fd */
bpf_map_update_elem(map_fd, void *key, void *value)

                    /* update key/value */
bpf_map_delete_elem(map_fd, void *key)

                    /* delete key in a map_fd */
    
```

: El argumento `bpf_context` es un puntero a `struct __sk_buff`.

`BPF_PROG_TYPE_KPROBE` (desde Linux 4.1)

: [Que se documente]

`BPF_PROG_TYPE_SCHED_CLS` (desde Linux 4.1)

: [Que se documente]

`BPF_PROG_TYPE_SCHED_ACT` (desde Linux 4.1)

: [Que se documente]

### Eventos

Una vez que se carga un programa, se puede adjuntar a un evento. Varios subsistemas de núcleo tienen diferentes maneras de hacerlo.

Desde Linux 3.19, la siguiente llamada adjuntará el programa `prog_fd` a socket `sockfd`, que fue creada por una llamada anterior a `socket(2)`:

```
setsockopt(sockfd, SOL_SOCKET, SO_ATTACH_BPF,

           &prog_fd, sizeof(prog_fd));
```

Desde Linux 4.1, la siguiente llamada puede ser utilizada para adjuntar el programa eBPF a que se refiere el descriptor de archivos `prog_fd` a un descriptor de archivos de eventos de perf, `event_fd`, que fue creado por una llamada anterior a `perf_event_open(2)`:

```
ioctl(event_fd, PERF_EVENT_IOC_SET_BPF, prog_fd);
```

## Valor de retorno

Para una llamada exitosa, el valor de retorno depende de la operación:

`BPF_MAP_CREATE`

: El nuevo descriptor de archivos asociado con el mapa de eBPF.

`BPF_PROG_LOAD`

: El nuevo descriptor de archivos asociado con el programa eBPF.

Todos los demás comandos

: Cero.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`E2BIG`

: El programa eBPF es demasiado grande o un mapa alcanzó el límite `max_entries` (número máximo de elementos).

`EACCES`

: Para `BPF_PROG_LOAD`, aunque todas las instrucciones del programa son válidas, el programa ha sido rechazado porque se consideró inseguro. Esto puede ser porque pudo haber accedido a una región de memoria no autorizada o a una pila/registrado no inicializada o porque las restricciones de la función no coinciden con los tipos reales o porque hubo un acceso de memoria mal alineado. En este caso, se recomienda llamar a `bpf()` nuevamente con `log_level = 1` y examinar la razón específica `log_buf`

`EAGAIN`

: Para `BPF_PROG_LOAD`, indica que se bloquean los recursos necesarios. Esto sucede cuando el verificador detecta señales pendientes mientras está comprobando la validez del programa bpf. En este caso, llame a `bpf()` nuevamente con los mismos parámetros.

`EBADF`

: `fd` no es un descriptor de archivos abierto.

`EFAULT`

: Uno de los punteros (`key` o `value` o `log_buf` o `insns`) está fuera del espacio de dirección accesible.

`EINVAL`

: El valor especificado en `cmd` no es reconocido por este kernel.

`EINVAL`

: Para `BPF_MAP_CREATE`, ya sea `map_type` o atributos son inválidos.

`EINVAL`

: Para **`BPF_MAP`_*_ELEM** comandos, algunos de los campos de `union bpf_attr` que no son utilizados por este comando no se establecen a cero.

`EINVAL`

: Para `BPF_PROG_LOAD`, indica un intento de cargar un programa inválido. Los programas eBPF pueden considerarse inválidos debido a instrucciones no reconocidas, el uso de campos reservados, salta fuera de rango, bucles infinitos o llamadas de funciones desconocidas.

`ENOENT`

: Para `BPF_MAP_LOOKUP_ELEM` o `BPF_MAP_DELETE_ELEM`, indica que el elemento con el `key` dado no fue encontrado.

`ENOMEM`

: No puede asignar suficiente memoria.

`EPERM`

: La llamada se hizo sin privilegio suficiente (sin la capacidad `CAP_SYS_ADMIN`).

## Estándares

Linux.

## Historia

Linux 3.18.

## Notas

Antes de Linux 4.4, todos los comandos `bpf()` requieren que el callador tenga la capacidad `CAP_SYS_ADMIN`. Desde Linux 4.4 en adelante, un usuario no privilegiado puede crear programas limitados de tipo `BPF_PROG_TYPE_SOCKET_FILTER` y mapas asociados. Sin embargo, no pueden almacenar punteros del núcleo dentro de los mapas y se limitan actualmente a las siguientes funciones de ayuda:

•

: `get_random`

•

: `get_smp_processor_id`

•

: `tail_call`

•

: `ktime_get_ns`

El acceso no privilegiado puede bloquearse escribiendo el valor 1 al archivo `/proc/sys/kernel/unprivileged_bpf_disabled`.

Los objetos eBPF (mapas y programas) pueden ser compartidos entre procesos. Por ejemplo, después de `fork(2)`, el niño hereda descriptores de archivos que se refieren a los mismos objetos de EBPF. Además, descriptores de archivos que se refieren a objetos de eBPF pueden ser transferidos `UNIX` dominio sockets. Descriptores de archivos que se refieren a objetos de eBPF pueden ser duplicados de la manera habitual, utilizando `dup(2)` y llamadas similares. Un objeto eBPF se desalocó sólo después de que todos los descriptores de archivos que se refieren al objeto hayan sido cerrados.

Los programas eBPF pueden ser escritos en una C restringida que se compila (utilizando el compilador `clang`) en eBPF bytecode. Se omiten varias características de esta C restringida, como bucles, variables globales, funciones variadicas, números de puntos flotantes y estructuras de paso como argumentos de función. Algunos ejemplos se pueden encontrar en los archivos `samples/bpf/`_kern.c* en el árbol fuente del núcleo.

El núcleo contiene un compilador de tiempo justo (`JIT`) que traduce el bytecode eBPF en código de máquina nativo para un mejor rendimiento. Antes de Linux 4.15, el compilador `JIT` está deshabilitado por defecto, pero su operación puede ser controlada por escribir una de las siguientes cadenas de enteros al archivo `/proc/sys/net/core/bpf_jit_enable`:

`0`

: Desactivar `JIT` compilacion (por defecto).

`1`

: Compilación normal.

`2`

: Modo de depuración. Los ocódigos generados se depositan en hexadecimal en el registro del núcleo. Estos occódigos pueden entonces ser desmontados utilizando el programa `tools/net/bpf_jit_disasm.c` proporcionado en el árbol fuente del núcleo.

Desde Linux 4.15, el núcleo puede configurarse con la opción `CONFIG_BPF_JIT_ALWAYS_ON`. En este caso, el compilador `JIT` siempre está habilitado, y el `bpf_jit_enable` se inicializa a 1 y es inmutable. (Esta opción de configuración del kernel se proporcionó como una mitigación para uno de los ataques de Spectre contra el intérprete `BPF`.)

El compilador `JIT` para eBPF está disponible actualmente para las siguientes arquitecturas:

•

: x86-64 (desde Linux 3.18; cBPF desde Linux 3.0);

•

: `ARM32` (desde Linux 3.18; cBPF desde Linux 3.4);

•

: `SPARC` 32 (desde Linux 3.18; cBPF desde Linux 3.5);

•

: `ARM`64 (since Linux 3.18);

•

: s390 (desde Linux 4.1; cBPF desde Linux 3.7);

•

: PowerPC 64 (desde Linux 4.8; cBPF desde Linux 3.1);

•

: `SPARC` 64 (desde Linux 4.12);

•

: x86-32 (desde Linux 4.18);

•

: `MIPS` 64 (desde Linux 4.18; cBPF desde Linux 3.16);

•

: riscv (desde Linux 5.1).

## Ejemplos

```
#include <stdcountof.h>
/* bpf+sockets example:

 * 1.  create array map of 256 elements

 * 2.  load program that counts number of packets received

 *    r0 = skb->data[ETH_HLEN + offsetof(struct iphdr, protocol)]

 *    map[r0]++

 * 3.  attach prog_fd to raw socket via setsockopt()

 * 4.  print number of received TCP/UDP packets every second

 */
int
main(int argc, char *argv[])
{

    int sock, map_fd, prog_fd, key;

    long long value = 0, tcp_cnt, udp_cnt;

    map_fd = bpf_create_map(BPF_MAP_TYPE_ARRAY, sizeof(key),

                            sizeof(value), 256);

    if (map_fd < 0) {

        printf("failed to create map '%s'\n", strerror(errno));

        /* likely not run as root */

        return 1;

    }

    struct bpf_insn prog[] = {

        BPF_MOV64_REG(BPF_REG_6, BPF_REG_1),        /* r6 = r1 */

        BPF_LD_ABS(BPF_B, ETH_HLEN + offsetof(struct iphdr, protocol)),

                                /* r0 = ip->proto */

        BPF_STX_MEM(BPF_W, BPF_REG_10, BPF_REG_0, -4),

                                /* *(u32 *) (fp - 4) = r0 */

        BPF_MOV64_REG(BPF_REG_2, BPF_REG_10),       /* r2 = fp */

        BPF_ALU64_IMM(BPF_ADD, BPF_REG_2, -4),      /* r2 = r2 - 4 */

        BPF_LD_MAP_FD(BPF_REG_1, map_fd),           /* r1 = map_fd */

        BPF_CALL_FUNC(BPF_FUNC_map_lookup_elem),

                                /* r0 = map_lookup(r1, r2) */

        BPF_JMP_IMM(BPF_JEQ, BPF_REG_0, 0, 2),

                                /* if (r0 == 0) goto pc+2 */

        BPF_MOV64_IMM(BPF_REG_1, 1),                /* r1 = 1 */

        BPF_XADD(BPF_DW, BPF_REG_0, BPF_REG_1, 0, 0),

                                /* lock *(u64 *) r0 += r1 */

        BPF_MOV64_IMM(BPF_REG_0, 0),                /* r0 = 0 */

        BPF_EXIT_INSN(),                            /* return r0 */

    };

    prog_fd = bpf_prog_load(BPF_PROG_TYPE_SOCKET_FILTER, prog,

                            countof(prog), "GPL");

    sock = open_raw_sock("lo");

    assert(setsockopt(sock, SOL_SOCKET, SO_ATTACH_BPF, &prog_fd,

                      sizeof(prog_fd)) == 0);

    for (;;) {

        key = IPPROTO_TCP;

        assert(bpf_lookup_elem(map_fd, &key, &tcp_cnt) == 0);

        key = IPPROTO_UDP;

        assert(bpf_lookup_elem(map_fd, &key, &udp_cnt) == 0);

        printf("TCP %lld UDP %lld packets\n", tcp_cnt, udp_cnt);

        sleep(1);

    }

    return 0;
}
```

Algunos códigos de trabajo completos se pueden encontrar en el directorio `samples/bpf` en el árbol fuente del núcleo.

## Véase también

`seccomp(2)`, `bpf-helpers(7)`, `socket(7)`, `tc(8)`, `tc-bpf(8)`

Tanto clásica como extendida `BPF` se explican en el archivo fuente del núcleo `Documentation/networking/filter.rst`.
