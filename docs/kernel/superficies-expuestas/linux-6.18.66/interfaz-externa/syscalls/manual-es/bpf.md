# bpf(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/bpf.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-047.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2015, Alexei Starovoitov <ast@kernel.org>; Copyright 2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/bpf.2`; SHA-256 `cb489fcc275c06b348f80777428eabae85e13b96cae72d310af7fd05919661de`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 3.

## Nombre

`bpf` - ejecutar un comando sobre un mapa o programa BPF extendido

## Sinopsis

```
#include <linux/bpf.h>
```

```
int bpf(int cmd, union bpf_attr *attr, unsigned int size);
```

## Descripción

La llamada al sistema `bpf()` realiza diversas operaciones con la versión ampliada de los filtros de paquetes de Berkeley (*Berkeley Packet Filters*). BPF extendido (eBPF) se asemeja al BPF original o clásico (cBPF), que se usa para filtrar paquetes de red. Antes de cargar un programa de cualquiera de las dos clases, el núcleo realiza un análisis estático para asegurarse de que el programa no pueda dañar el sistema en ejecución.

Entre las ampliaciones de eBPF figuran la posibilidad de invocar un conjunto fijo de funciones auxiliares del núcleo mediante la extensión del código de operación `BPF_CALL` y el acceso a estructuras de datos compartidas, como los mapas eBPF.

### Diseño y arquitectura de BPF extendido

Los mapas eBPF son estructuras genéricas para almacenar datos de distintos tipos. Por lo general, los datos se tratan como bloques binarios. Al crear un mapa basta con indicar los tamaños de las claves y de los valores. Tanto la clave como el valor pueden tener una estructura arbitraria.

Un proceso de usuario puede crear varios mapas de pares clave-valor cuyos bytes son opacos y acceder a ellos mediante descriptores de archivo. Varios programas eBPF pueden acceder en paralelo a los mismos mapas. El proceso de usuario y el programa eBPF deciden qué almacenan en ellos.

Un tipo especial de mapa, el vector de programas, almacena descriptores de archivo que hacen referencia a otros programas eBPF. Si la búsqueda tiene éxito, la ejecución pasa directamente al comienzo de otro programa eBPF y no vuelve al programa que lo llamó. El límite fijo de 32 niveles de anidamiento impide formar bucles infinitos. Los descriptores del vector pueden cambiarse durante la ejecución para adaptar el comportamiento a necesidades concretas. Todos los programas referenciados deben haberse cargado antes en el núcleo mediante `bpf()`. Si la búsqueda falla, el programa actual sigue ejecutándose. Véase más adelante `BPF_MAP_TYPE_PROG_ARRAY`.

Normalmente, un proceso de usuario carga los programas eBPF y estos se descargan automáticamente cuando termina el proceso. En algunos casos, como en `tc-bpf(8)`, el programa permanece en el núcleo después de que termine el proceso que lo cargó. El subsistema `tc` conserva una referencia incluso después de que el programa de espacio de usuario cierre el descriptor. La permanencia del programa en el núcleo depende, por tanto, de cómo se vincule a un subsistema del núcleo después de cargarlo mediante `bpf()`.

Cada programa eBPF es una secuencia de instrucciones que se puede ejecutar de forma segura hasta su conclusión. Un verificador del núcleo determina mediante análisis estático que el programa termina y que es seguro ejecutarlo. Durante la verificación, el núcleo incrementa el contador de referencias de cada mapa utilizado por el programa. Así se impide eliminar esos mapas mientras el programa siga cargado.

Los programas eBPF pueden asociarse a distintos eventos, como la llegada de paquetes de red, los eventos de rastreo o los de clasificación de las disciplinas de colas de red (para programas asociados a un clasificador de `tc(8)`). En el futuro podrían añadirse otros tipos de eventos. Cada nuevo evento dispara la ejecución del programa, que puede guardar información sobre el evento en mapas eBPF. Además de almacenar datos, puede invocar un conjunto fijo de funciones auxiliares del núcleo.

Un mismo programa eBPF puede asociarse a varios eventos y distintos programas pueden acceder al mismo mapa.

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

El argumento `cmd` determina la operación que realiza `bpf()`. Cada operación recibe un argumento adicional mediante `attr`, un puntero a una unión de tipo `bpf_attr`. Antes de la llamada, **los campos no utilizados y los bytes de relleno deben ponerse a cero**. El argumento `size` indica el tamaño de la unión a la que apunta `attr`.

| Valor de `cmd` | Operación |
|---|---|
| `BPF_MAP_CREATE` | Crea un mapa y devuelve un descriptor de archivo que lo identifica. El nuevo descriptor tiene activado automáticamente el cierre al ejecutar otro programa (*close-on-exec*, véase `fcntl(2)`). |
| `BPF_MAP_LOOKUP_ELEM` | Busca por clave un elemento del mapa indicado y devuelve su valor. |
| `BPF_MAP_UPDATE_ELEM` | Crea o actualiza un elemento (un par clave-valor) del mapa indicado. |
| `BPF_MAP_DELETE_ELEM` | Busca por clave un elemento del mapa indicado y lo elimina. |
| `BPF_MAP_GET_NEXT_KEY` | Busca por clave un elemento del mapa indicado y devuelve la clave del elemento siguiente. |
| `BPF_PROG_LOAD` | Verifica y carga un programa eBPF y devuelve un nuevo descriptor de archivo asociado al programa. El cierre al ejecutar otro programa se activa automáticamente para ese descriptor (véase `fcntl(2)`). |

La unión `bpf_attr` contiene varias estructuras anónimas para los distintos comandos de `bpf()`.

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

### Mapas eBPF

Los mapas almacenan datos de diversos tipos y permiten compartirlos tanto entre programas eBPF del núcleo como entre el núcleo y las aplicaciones de espacio de usuario. Los atributos de cada mapa son el tipo, el número máximo de elementos, el tamaño de la clave en bytes y el tamaño del valor en bytes.

Las siguientes funciones envoltorio muestran cómo acceder a los mapas con distintos comandos de `bpf()`. Seleccionan la operación mediante el argumento `cmd`.

#### `BPF_MAP_CREATE`

El comando `BPF_MAP_CREATE` crea un mapa y devuelve un nuevo descriptor de archivo que hace referencia a él.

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

`map_type` determina el tipo del nuevo mapa. `key_size`, `value_size` y `max_entries` especifican sus demás atributos. Si la operación tiene éxito, devuelve un descriptor de archivo. Si falla, devuelve `-1` y asigna a `errno` el valor `EINVAL`, `EPERM` o `ENOMEM`.

Durante la carga del programa, el verificador usa `key_size` y `value_size` para comprobar que el programa invoca las funciones auxiliares `bpf_map_*_elem()` con una clave `key` bien inicializada y que los accesos al valor `value` del elemento respetan el límite `value_size`.

Por ejemplo, supóngase que se crea un mapa con `key_size` igual a 8 y que el programa eBPF realiza esta llamada.

```
bpf_map_lookup_elem(map_fd, fp - 4)
    
```

El verificador rechazará el programa. La función auxiliar del núcleo tiene la forma siguiente.

```
bpf_map_lookup_elem(map_fd, void *key)
    
```

La función espera leer 8 bytes a partir de la dirección indicada por `key`. Si empieza en `fp - 4`, donde `fp` es la cima de la pila, la lectura se sale de los límites de la pila.

Del mismo modo, si se crea un mapa con `value_size` igual a 1 y el programa eBPF contiene las siguientes instrucciones, el verificador lo rechazará.

```
value = bpf_map_lookup_elem(...);
*(u32 *) value = 1;
    
```

El acceso a través de `value` rebasa el límite de un byte fijado por `value_size`.

La página enumera los siguientes valores admitidos para `map_type`.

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

`map_type` selecciona una de las implementaciones de mapas del núcleo. Para todos los tipos, los programas eBPF acceden a los mapas mediante las mismas funciones auxiliares `bpf_map_lookup_elem()` y `bpf_map_update_elem()`. Más adelante se detallan los distintos tipos de mapas.

#### `BPF_MAP_LOOKUP_ELEM`

`BPF_MAP_LOOKUP_ELEM` busca el elemento con clave `key` en el mapa identificado por el descriptor de archivo `fd`.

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

Si lo encuentra, devuelve cero y guarda el valor del elemento en la dirección indicada por `value`, que debe apuntar a un búfer de `value_size` bytes. Si no lo encuentra, devuelve `-1` y asigna `ENOENT` a `errno`.

#### `BPF_MAP_UPDATE_ELEM`

`BPF_MAP_UPDATE_ELEM` crea o actualiza el elemento con el par clave-valor indicado en el mapa identificado por `fd`.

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

El argumento `flags` debe tomar uno de los valores siguientes.

- `BPF_ANY` crea un elemento nuevo o actualiza uno existente.
- `BPF_NOEXIST` crea el elemento solo si todavía no existe.
- `BPF_EXIST` actualiza un elemento existente.

Si la operación tiene éxito, devuelve cero. Si falla, devuelve `-1` y asigna a `errno` el valor `EINVAL`, `EPERM`, `ENOMEM` o `E2BIG`. El error `E2BIG` indica que el número de elementos ha alcanzado el límite `max_entries` fijado al crear el mapa. Si `flags` vale `BPF_NOEXIST` y la clave `key` ya existe, se obtiene `EEXIST`. Si `flags` vale `BPF_EXIST` y la clave no existe, se obtiene `ENOENT`.

#### `BPF_MAP_DELETE_ELEM`

`BPF_MAP_DELETE_ELEM` elimina el elemento con clave `key` del mapa identificado por `fd`.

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

Si la operación tiene éxito, devuelve cero. Si no encuentra el elemento, devuelve `-1` y asigna `ENOENT` a `errno`.

#### `BPF_MAP_GET_NEXT_KEY`

`BPF_MAP_GET_NEXT_KEY` busca la clave `key` en el mapa identificado por `fd` y entrega la clave del elemento siguiente a través de `next_key`.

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

- Si encuentra `key` y hay otro elemento a continuación, devuelve cero y entrega la clave del elemento siguiente en `next_key`.
- Si no encuentra `key`, devuelve cero y entrega la clave del primer elemento en `next_key`.
- Si `key` corresponde al último elemento, devuelve `-1` y asigna `ENOENT` a `errno`.

Otros valores posibles de `errno` son `ENOMEM`, `EFAULT`, `EPERM` y `EINVAL`. Este método permite recorrer todos los elementos del mapa.

#### `close(map_fd)`

Elimina el mapa al que se refiere el descriptor de archivo `map_fd`. Al terminar el programa de espacio de usuario que creó el mapa, todos los mapas se eliminarán automáticamente (véase, no obstante, **Notas**).

### Tipos de mapas eBPF

Se admiten los tipos de mapas que se describen a continuación.

#### `BPF_MAP_TYPE_HASH`

Los mapas basados en tablas hash están optimizados para la búsqueda rápida.

- Los programas de espacio de usuario crean y destruyen los mapas. Tanto estos programas como los programas eBPF pueden buscar, actualizar y eliminar elementos.
- El núcleo se encarga de reservar y liberar la memoria de los pares clave-valor.
- Cuando se alcanza `max_entries`, la función auxiliar `map_update_elem()` falla al intentar insertar un elemento nuevo. Este límite impide que los programas eBPF agoten la memoria.
- `map_update_elem()` sustituye los elementos existentes de forma atómica.

#### `BPF_MAP_TYPE_ARRAY`

Los mapas de tipo vector se optimizan para que la búsqueda sea lo más rápida posible. En el futuro, el verificador o el compilador JIT podría reconocer operaciones `lookup()` con clave constante y sustituirlas por un puntero constante. Incluso si la clave varía, se puede optimizar el acceso mediante aritmética directa de punteros, ya que los punteros y `value_size` permanecen constantes durante toda la vida del programa eBPF. Así, el verificador o el compilador JIT podría insertar en línea el cuerpo de `array_map_lookup_elem()` sin impedir el acceso simultáneo al mapa desde el espacio de usuario.

- Al inicializar el vector se reserva espacio para todos los elementos y se les asigna el valor cero.
- La clave es un índice del vector y debe ocupar exactamente cuatro bytes.
- `map_delete_elem()` falla con `EINVAL` porque no se pueden eliminar elementos.
- `map_update_elem()` sustituye los elementos de forma **no atómica**. Para actualizaciones atómicas se debe emplear una tabla hash. Hay un caso especial en los vectores. La función atómica intrínseca `__sync_fetch_and_add()` se puede aplicar a contadores atómicos de 32 y 64 bits. Puede actuar sobre el valor completo si representa un único contador o sobre cada contador por separado si el valor es una estructura con varios contadores. Es frecuente usarla para agrupar y contabilizar eventos.

Entre los usos de estos mapas figuran los siguientes.

- Conservar variables «globales» de eBPF. En un vector de un solo elemento con clave (índice) 0, el valor contiene un conjunto de variables «globales» que permite mantener el estado entre eventos.
- Agrupar eventos de rastreo en un número fijo de categorías.
- Contabilizar eventos de red, como el número y el tamaño de los paquetes.

#### `BPF_MAP_TYPE_PROG_ARRAY` (desde Linux 4.2)

Un vector de programas es un mapa de tipo vector cuyos valores solo contienen descriptores de archivo que hacen referencia a otros programas eBPF. Tanto `key_size` como `value_size` deben ser exactamente de cuatro bytes. Este mapa se usa junto con la función auxiliar `bpf_tail_call()`.

Un programa eBPF que tenga asociado un vector de programas puede invocar desde el núcleo la siguiente función.

```
void bpf_tail_call(void *context, void *prog_map,

                   unsigned int index);
    
```

Si hay un programa en la posición indicada del vector, su flujo de ejecución sustituye al del programa actual. El vector actúa como una tabla de saltos a otros programas eBPF. El programa invocado reutiliza la misma pila. Una vez efectuado el salto, la ejecución no vuelve al programa anterior.

La ejecución continúa en el programa actual si la posición no contiene un descriptor de programa válido, si el índice o clave está fuera de los límites del vector o si se ha superado el límite de 32 llamadas anidadas. Esto permite tratar los casos predeterminados en el código que sigue a la llamada.

En el rastreo o el procesamiento de red, por ejemplo, puede dedicarse un subprograma a cada llamada al sistema o protocolo y usar su identificador como índice del mapa. Esta organización puede mejorar el rendimiento y permite superar el límite de instrucciones de un solo programa eBPF. En entornos dinámicos, un demonio de espacio de usuario podría sustituir de forma atómica subprogramas concretos por versiones nuevas durante la ejecución para modificar el comportamiento general, por ejemplo, ante un cambio de las políticas globales.

### Programas eBPF

El comando `BPF_PROG_LOAD` carga un programa eBPF en el núcleo y devuelve un nuevo descriptor de archivo asociado al programa.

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

`prog_type` selecciona uno de los tipos de programa disponibles.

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

Más adelante se detallan los tipos de programas eBPF. Los restantes campos de `bpf_attr` se establecen del modo siguiente.

| Campo | Contenido |
|---|---|
| `insns` | Vector de instrucciones de tipo `struct bpf_insn`. |
| `insn_cnt` | Número de instrucciones del programa al que apunta `insns`. |
| `license` | Cadena que identifica la licencia. Para invocar funciones auxiliares marcadas como `gpl_only`, la licencia debe ser compatible con la GPL. Se aplican las mismas reglas que a los módulos del núcleo, por lo que también se admiten licencias duales como «Dual BSD/GPL». |
| `log_buf` | Puntero a un búfer reservado por quien hace la llamada. En él, el verificador del núcleo puede guardar el registro de verificación. El autor del programa puede consultar esta cadena de varias líneas para entender por qué el verificador concluyó que el programa eBPF era inseguro. El formato de salida puede cambiar en cualquier momento a medida que evolucione el verificador. |
| `log_size` | Tamaño del búfer al que apunta `log_buf`. Si no caben todos los mensajes del verificador, se devuelve `-1` y se asigna `ENOSPC` a `errno`. |
| `log_level` | Nivel de detalle de los mensajes del verificador. Con el valor cero no se genera un registro. En ese caso, `log_buf` debe ser un puntero nulo y `log_size` debe valer cero. |

Al aplicar `close(2)` al descriptor que devolvió `BPF_PROG_LOAD` se descarga el programa eBPF (véase, no obstante, **Notas**).

Los programas eBPF pueden acceder a los mapas para intercambiar datos entre sí y con programas de espacio de usuario. Por ejemplo, pueden procesar eventos como los de kprobe o la llegada de paquetes y almacenar sus datos en un mapa para que un programa de espacio de usuario los recupere después. En sentido inverso, un programa de espacio de usuario puede usar el mapa para configurar el programa eBPF. Escribe valores que el programa eBPF consulta para modificar su comportamiento durante la ejecución.

### Tipos de programas eBPF

El tipo de programa eBPF (`prog_type`) determina qué funciones auxiliares del núcleo puede invocar. También determina el formato de la entrada o contexto, `struct bpf_context`, el bloque de datos que recibe el programa eBPF como primer argumento.

Por ejemplo, los conjuntos de funciones auxiliares de un programa de rastreo y de un filtro de socket pueden coincidir en parte, pero no son idénticos. Asimismo, la entrada de un programa de rastreo es un conjunto de valores de registros, mientras que la de un filtro de socket es un paquete de red. En el futuro podrían ampliarse las funciones disponibles para cada tipo de programa.

La página recoge los siguientes tipos admitidos.

**`BPF_PROG_TYPE_SOCKET_FILTER`** (desde Linux 3.19)

El conjunto de funciones que se indica para `BPF_PROG_TYPE_SOCKET_FILTER` es el siguiente.

```
bpf_map_lookup_elem(map_fd, void *key)

                    /* look up key in a map_fd */
bpf_map_update_elem(map_fd, void *key, void *value)

                    /* update key/value */
bpf_map_delete_elem(map_fd, void *key)

                    /* delete key in a map_fd */
    
```

El argumento `bpf_context` es un puntero a `struct __sk_buff`.

- `BPF_PROG_TYPE_KPROBE` (desde Linux 4.1) queda pendiente de documentación en el original.
- `BPF_PROG_TYPE_SCHED_CLS` (desde Linux 4.1) queda pendiente de documentación en el original.
- `BPF_PROG_TYPE_SCHED_ACT` (desde Linux 4.1) queda pendiente de documentación en el original.

### Eventos

Una vez cargado un programa, se puede asociar a un evento. Cada subsistema del núcleo dispone de sus propios mecanismos para hacerlo.

Desde Linux 3.19, la siguiente llamada asocia el programa identificado por `prog_fd` al socket `sockfd`, creado previamente con `socket(2)`.

```
setsockopt(sockfd, SOL_SOCKET, SO_ATTACH_BPF,

           &prog_fd, sizeof(prog_fd));
```

Desde Linux 4.1, esta otra llamada permite asociar el programa eBPF identificado por el descriptor `prog_fd` al descriptor de evento de perf `event_fd`, creado previamente con `perf_event_open(2)`.

```
ioctl(event_fd, PERF_EVENT_IOC_SET_BPF, prog_fd);
```

## Valor de retorno

En caso de éxito, `BPF_MAP_CREATE` devuelve el nuevo descriptor de archivo asociado al mapa eBPF y `BPF_PROG_LOAD` devuelve el nuevo descriptor asociado al programa eBPF. Todos los demás comandos devuelven cero.

En caso de error se devuelve `-1` y se asigna a `errno` el valor que indica la causa.

## Errores

| Error | Causa |
|---|---|
| `E2BIG` | El programa eBPF es demasiado grande o un mapa ha alcanzado el número máximo de elementos, `max_entries`. |
| `EACCES` | En `BPF_PROG_LOAD`, aunque todas las instrucciones son válidas, el verificador ha rechazado el programa por considerarlo inseguro. Entre las causas posibles figuran un acceso a una zona de memoria prohibida, a una posición de pila o a un registro sin inicializar, una incompatibilidad entre las restricciones de una función y los tipos reales o un acceso a memoria mal alineado. Se recomienda repetir la llamada a `bpf()` con `log_level = 1` y consultar en `log_buf` el motivo concreto indicado por el verificador. |
| `EAGAIN` | En `BPF_PROG_LOAD`, los recursos necesarios están bloqueados. Esto sucede cuando el verificador detecta señales pendientes mientras comprueba la validez del programa. Basta con volver a llamar a `bpf()` con los mismos parámetros. |
| `EBADF` | `fd` no es un descriptor de archivo abierto. |
| `EFAULT` | Alguno de los punteros `key`, `value`, `log_buf` o `insns` queda fuera del espacio de direcciones accesible. |
| `EINVAL` | Este núcleo no reconoce el valor de `cmd`. |
| `EINVAL` | En `BPF_MAP_CREATE`, el tipo `map_type` o los atributos no son válidos. |
| `EINVAL` | En los comandos `BPF_MAP_*_ELEM`, alguno de los campos de `union bpf_attr` que el comando no usa tiene un valor distinto de cero. |
| `EINVAL` | En `BPF_PROG_LOAD`, se intentó cargar un programa no válido. Puede deberse a instrucciones desconocidas, uso de campos reservados, saltos fuera de rango, bucles infinitos o llamadas a funciones desconocidas. |
| `ENOENT` | En `BPF_MAP_LOOKUP_ELEM` o `BPF_MAP_DELETE_ELEM`, no se encontró el elemento con la clave `key` indicada. |
| `ENOMEM` | No se puede reservar suficiente memoria. |
| `EPERM` | Se hizo la llamada sin privilegios suficientes (sin la capacidad `CAP_SYS_ADMIN`). |

## Estándares

Linux.

## Historia

Linux 3.18.

## Notas

Antes de Linux 4.4, todos los comandos de `bpf()` exigían la capacidad `CAP_SYS_ADMIN`. A partir de Linux 4.4, un usuario sin privilegios puede crear programas de tipo `BPF_PROG_TYPE_SOCKET_FILTER` con ciertas limitaciones y sus mapas asociados. No puede almacenar punteros del núcleo en los mapas y, según esta edición, solo dispone de las funciones auxiliares `get_random`, `get_smp_processor_id`, `tail_call` y `ktime_get_ns`.

Se puede bloquear el acceso sin privilegios escribiendo el valor 1 en `/proc/sys/kernel/unprivileged_bpf_disabled`.

Los procesos pueden compartir objetos eBPF (mapas y programas). Tras `fork(2)`, por ejemplo, el proceso hijo hereda descriptores de archivo que hacen referencia a los mismos objetos eBPF. Estos descriptores también se pueden transferir a través de sockets de dominio UNIX y duplicar de la forma habitual con `dup(2)` y llamadas similares. Un objeto eBPF solo se libera después de que se hayan cerrado todos los descriptores que hacen referencia a él.

Los programas eBPF se pueden escribir en un subconjunto de C que `clang` compila a código de bytes eBPF. El subconjunto que describe la página omite, entre otras características, los bucles, las variables globales, las funciones con número variable de argumentos, los números en coma flotante y el paso de estructuras como argumentos de funciones. Los archivos `samples/bpf/*_kern.c` del árbol de fuentes del núcleo contienen ejemplos.

El núcleo incluye un compilador en tiempo de ejecución (JIT) que traduce el código de bytes eBPF a código máquina nativo para mejorar el rendimiento. Antes de Linux 4.15, la compilación JIT estaba desactivada por omisión. Se podía controlar escribiendo en `/proc/sys/net/core/bpf_jit_enable` una cadena con uno de los siguientes enteros.

| Valor | Efecto |
|---|---|
| `0` | Desactiva la compilación JIT (valor predeterminado). |
| `1` | Compilación normal. |
| `2` | Modo de depuración. Los códigos de operación generados se vuelcan en hexadecimal en el registro del núcleo. Después se pueden desensamblar mediante el programa `tools/net/bpf_jit_disasm.c` incluido en el árbol de fuentes del núcleo. |

Desde Linux 4.15 se puede configurar el núcleo con `CONFIG_BPF_JIT_ALWAYS_ON`. En ese caso, el compilador JIT está siempre activo y `bpf_jit_enable` se inicializa a 1 y no se puede modificar. Esta opción se incorporó para mitigar uno de los ataques de Spectre contra el intérprete BPF.

La página enumera las siguientes arquitecturas con compilador JIT para eBPF. La última columna recoge las versiones que el original indica también para cBPF.

| Arquitectura | eBPF desde Linux | cBPF desde Linux |
|---|---|---|
| x86-64 | 3.18 | 3.0 |
| ARM32 | 3.18 | 3.4 |
| SPARC 32 | 3.18 | 3.5 |
| ARM-64 | 3.18 | — |
| s390 | 4.1 | 3.7 |
| PowerPC 64 | 4.8 | 3.1 |
| SPARC 64 | 4.12 | — |
| x86-32 | 4.18 | — |
| MIPS 64 | 4.18 | 3.16 |
| riscv | 5.1 | — |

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

En el directorio `samples/bpf` del árbol de fuentes del núcleo se pueden encontrar ejemplos completos y funcionales.

## Véase también

`seccomp(2)`, `bpf-helpers(7)`, `socket(7)`, `tc(8)`, `tc-bpf(8)`

El archivo `Documentation/networking/filter.rst` del árbol de fuentes del núcleo explica tanto BPF clásico como BPF extendido.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
