# ioctl_kd(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ioctl_kd.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 22-12-2026 (CD-20261222-116). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-116.md).

Autoría: Copyright 1995, James R. Van Zandt <jrv@vanzandt.mv.com>; Copyright 1995, Andries E. Brouwer <aeb@cwi.nl>; Copyright 1995, Rickard E. Faith <faith@cs.unc.edu>; Copyright 1995, H. Peter Anvin <hpa@storm.net>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/ioctl_kd.2`; SHA-256 `c29936564f65069c713e0ae66f693b49869978621ede712e6fa6c477fe516bf2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 1.

## Nombre

`ioctl_kd` — operaciones ioctl para terminales de consola y consolas virtuales

## Sinopsis

```
#include <linux/kd.h>  /* Definition of op constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, unsigned long op, void *argp);
```

## Descripción

Las siguientes operaciones de `ioctl(2)`, específicas de Linux, se admiten para terminales de consola y consolas virtuales.

`KDGETLED`

: Obtiene el estado de los LED. `argp` apunta a un `uint8_t`. Los tres bits de menor peso de `*argp` se establecen según el estado de los LED, del siguiente modo:

| Indicador | Valor | Función |
| --- | --- | --- |
| `LED_CAP` | `0x04` | LED de bloqueo de mayúsculas |
| `LED_NUM` | `0x02` | LED de bloqueo numérico |
| `LED_SCR` | `0x01` | LED de bloqueo de desplazamiento |

`KDSETLED`

: Establece los LED. Los LED se ajustan a los tres bits de menor peso del entero `unsigned long` en `argp`. Sin embargo, si se establece un bit de mayor peso, los LED vuelven a su comportamiento normal: mostrar el estado de las funciones del teclado de bloqueo de mayúsculas, bloqueo numérico y bloqueo de desplazamiento.

Antes de Linux 1.1.54, los LED reflejaban simplemente el estado de los indicadores correspondientes del teclado, y KDGETLED/KDSETLED también modificaban dichos indicadores. Desde Linux 1.1.54, es posible hacer que los LED muestren información arbitraria, pero de manera predeterminada muestran los indicadores del teclado. Las dos operaciones siguientes permiten acceder a dichos indicadores.

`KDGKBLED`

: Obtiene los indicadores de teclado CapsLock, NumLock y ScrollLock (no las luces). `argp` apunta a un `uint8_t` que se establece según el estado de los indicadores. Los tres bits de menor peso (máscara `0x7`) reciben el estado actual de los indicadores, y los bits de menor peso del siguiente grupo de cuatro bits (máscara `0x70`) reciben su estado predeterminado. (Desde Linux 1.1.54.)

`KDSKBLED`

: Establece los indicadores del teclado CapsLock, NumLock y ScrollLock (no las luces). `argp` es un entero `unsigned long` que contiene el estado deseado. Los tres bits de menor peso (máscara `0x7`) contienen el estado de los indicadores, y los bits de menor peso del siguiente grupo de cuatro bits (máscara `0x70`) contienen su estado predeterminado. (Desde Linux 1.1.54.)

`KDGKBTYPE`

: Obtiene el tipo de teclado. Devuelve el valor `KB_101`, definido como `0x02`.

`KDADDIO`

: Añade un puerto de E/S como válido. Equivale a `ioperm(arg,1,1)`.

`KDDELIO`

: Elimina un puerto de E/S del conjunto de puertos válidos. Equivale a `ioperm(arg,1,0)`.

`KDENABIO`

: Habilita la E/S a la tarjeta de vídeo. Equivale a `ioperm(0x3b4, 0x3df-0x3b4+1, 1)`.

`KDDISABIO`

: Deshabilita la E/S a la tarjeta de vídeo. Equivale a `ioperm(0x3b4, 0x3df-0x3b4+1, 0)`.

`KDSETMODE`

: Establece el modo texto/gráficos. `argp` es un entero sin signo que contiene uno de los valores siguientes:

| Modo | Valor |
| --- | --- |
| `KD_TEXT` | `0x00` |
| `KD_GRAPHICS` | `0x01` |

`KDGETMODE`

: Obtiene el modo texto/gráficos. `argp` apunta a un `int` que se establece con uno de los valores anteriores de KDSETMODE.

`KDMKTONE`

: Genera un tono de duración especificada. Los 16 bits de menor peso del entero `unsigned long` en `argp` especifican el período en ciclos de reloj, y los 16 bits de mayor peso indican la duración en milisegundos. Si la duración es cero, el sonido se apaga. Se devuelve el control inmediatamente. Por ejemplo, `argp = (125<<16) + 0x637` especificaría el pitido normalmente asociado a Ctrl-G. (Así desde Linux 0.99pl1; no funcionaba en Linux 2.1.49-50.)

`KIOCSOUND`

: Inicia o detiene la generación de sonido. Los 16 bits de menor peso de `argp` especifican el período en ciclos de reloj (es decir, `argp = 1193180/frequency`, donde frequency es la frecuencia). `argp = 0` apaga el sonido. En ambos casos se devuelve el control inmediatamente.

`GIO_CMAP`

: Obtiene del núcleo el mapa de colores predeterminado actual. `argp` apunta a un array de 48 bytes. (Desde Linux 1.3.3.)

`PIO_CMAP`

: Modifica el mapa de colores predeterminado del modo texto. `argp` apunta a un array de 48 bytes que contiene, por orden, los valores rojo, verde y azul de los 16 colores disponibles en pantalla: 0 indica apagado y 255 intensidad máxima. Los colores predeterminados son, por orden: negro, rojo oscuro, verde oscuro, marrón, azul oscuro, púrpura oscuro, cian oscuro, gris claro, gris oscuro, rojo brillante, verde brillante, amarillo, azul brillante, púrpura brillante, cian brillante y blanco. (Desde Linux 1.3.3.)

`GIO_FONT`

: Obtiene la fuente de pantalla de 256 caracteres en formato expandido. `argp` apunta a un array de 8192 bytes. Falla con el código de error `EINVAL` si la fuente cargada actualmente es de 512 caracteres o si la consola no está en modo texto.

`GIO_FONTX`

: Obtiene la fuente de pantalla e información asociada. `argp` apunta a una `struct consolefontdesc` (véase PIO_FONTX). Al efectuar la llamada, el campo `charcount` debe establecerse al número máximo de caracteres que cabrían en el búfer al que apunta `chardata`. Al retornar, `charcount` y `charheight` se rellenan con los datos respectivos de la fuente cargada actualmente, y el array `chardata` contiene los datos de la fuente si el valor inicial de `charcount` indicaba que había espacio suficiente; en caso contrario, el búfer queda intacto y `errno` se establece en `ENOMEM`. (Desde Linux 1.3.1.)

`PIO_FONT`

: Establece la fuente de pantalla de 256 caracteres. Carga la fuente en el generador de caracteres EGA/VGA. `argp` apunta a un mapa de 8192 bytes, con 32 bytes por carácter. Solo se utilizan los primeros N de esos bytes para una fuente de 8×N (`0 < N <= 32`). Esta llamada también invalida la correspondencia Unicode.

`PIO_FONTX`

: Establece la fuente de pantalla y la información asociada de representación. `argp` apunta a:

```
struct consolefontdesc {

    unsigned short charcount;  /* characters in font

                                  (256 or 512) */

    unsigned short charheight; /* scan lines per

                                  character (1-32) */

    char          *chardata;   /* font data in

                                  expanded form */
};
    
```

: Si es necesario, la pantalla se redimensionará adecuadamente y se enviará `SIGWINCH` a los procesos correspondientes. Esta llamada también invalida la correspondencia Unicode. (Desde Linux 1.3.1.)

`PIO_FONTRESET`

: Restablece la fuente de pantalla, el tamaño y la correspondencia Unicode a los valores predeterminados del arranque. `argp` no se utiliza, pero debe establecerse en NULL para garantizar la compatibilidad con versiones futuras de Linux. (Desde Linux 1.3.28.)

`GIO_SCRNMAP`

: Obtiene del núcleo la correspondencia de pantalla. `argp` apunta a un área de tamaño `E_TABSZ`, que se rellena con las posiciones en la fuente utilizadas para mostrar cada carácter. Es probable que esta llamada devuelva información inútil si la fuente cargada actualmente tiene más de 256 caracteres.

`GIO_UNISCRNMAP`

: Obtiene del núcleo la correspondencia Unicode completa de pantalla. `argp` apunta a un área de tamaño `E_TABSZ*sizeof(unsigned short)`, que se rellena con los valores Unicode que representa cada carácter. Se utiliza un conjunto especial de valores Unicode, a partir de U+F000, para representar correspondencias directas a la fuente. (Desde Linux 1.3.1.)

`PIO_SCRNMAP`

: Carga en el núcleo la tabla (cuarta) configurable por el usuario, que establece la correspondencia entre bytes y símbolos de la pantalla de consola. `argp` apunta a un área de tamaño `E_TABSZ`.

`PIO_UNISCRNMAP`

: Carga en el núcleo la tabla (cuarta) configurable por el usuario, que establece la correspondencia entre bytes y valores Unicode; estos se traducen después a símbolos de pantalla según la correspondencia Unicode-a-fuente cargada actualmente. Se pueden usar valores Unicode especiales a partir de U+F000 para establecer correspondencias directas con símbolos de la fuente. (Desde Linux 1.3.1.)

`GIO_UNIMAP`

: Obtiene del núcleo la correspondencia Unicode-a-fuente. `argp` apunta a:

```
struct unimapdesc {

    unsigned short  entry_ct;

    struct unipair *entries;
};
    
```

: donde `entries` apunta a un array de:

```
struct unipair {

    unsigned short unicode;

    unsigned short fontpos;
};
    
```

: (Desde Linux 1.1.92.)

`PIO_UNIMAP`

: Establece en el núcleo la correspondencia Unicode-a-fuente. `argp` apunta a una `struct unimapdesc`. (Desde Linux 1.1.92.)

`PIO_UNIMAPCLR`

: Vacía la tabla, con la posibilidad de indicar una preferencia para el algoritmo hash. `argp` apunta a:

```
struct unimapinit {

    unsigned short advised_hashsize;  /* 0 if no opinion */

    unsigned short advised_hashstep;  /* 0 if no opinion */

    unsigned short advised_hashlevel; /* 0 if no opinion */
};
    
```

: (Desde Linux 1.1.92.)

`KDGKBMODE`

: Obtiene el modo actual del teclado. `argp` apunta a un `long` que se establece en uno de los valores siguientes:

| Modo | Valor | Significado |
| --- | --- | --- |
| `K_RAW` | `0x00` | Modo sin procesar (código de exploración, scancode) |
| `K_XLATE` | `0x01` | Traduce códigos de tecla utilizando el mapa de teclado |
| `K_MEDIUMRAW` | `0x02` | Modo intermedio sin procesar (código de exploración) |
| `K_UNICODE` | `0x03` | Modo Unicode |
| `K_OFF` | `0x04` | Modo deshabilitado (desde Linux 2.6.39) |

`KDSKBMODE`

: Establece el modo actual del teclado. `argp` es un `long` igual a uno de los valores indicados para KDGKBMODE.

`KDGKBMETA`

: Obtiene el modo de tratamiento de la tecla Meta. `argp` apunta a un `long` que se establece en uno de los valores siguientes:

| Modo | Valor | Significado |
| --- | --- | --- |
| `K_METABIT` | `0x03` | Establece el bit de mayor peso |
| `K_ESCPREFIX` | `0x04` | Prefijo de escape |

`KDSKBMETA`

: Establece el modo de tratamiento de la tecla Meta. `argp` es un `long` igual a uno de los valores anteriores de KDGKBMETA.

`KDGKBENT`

: Obtiene una entrada de la tabla de traducción de teclas (de código de tecla a código de acción). `argp` apunta a:

```
struct kbentry {

    unsigned char  kb_table;

    unsigned char  kb_index;

    unsigned short kb_value;
};
    
```

: con los dos primeros miembros cumplimentados: `kb_table` selecciona la tabla de teclas (`0 <= kb_table < MAX_NR_KEYMAPS`), y `kb_index` es el código de tecla (`0 <= kb_index < NR_KEYS`). `kb_value` se establece en el código de acción correspondiente, o en `K_HOLE` si no existe tal tecla, o en `K_NOSUCHMAP` si `kb_table` no es válido.

`KDSKBENT`

: Establece una entrada de la tabla de traducción. `argp` apunta a una `struct kbentry`.

`KDGKBSENT`

: Obtiene una cadena de tecla de función. `argp` apunta a:

```
struct kbsentry {

    unsigned char kb_func;

    unsigned char kb_string[512];
};
    
```

: `kb_string` se establece en la cadena terminada en nulo correspondiente al código de acción de la tecla de función de índice `kb_func`.

`KDSKBSENT`

: Establece una entrada de cadena de tecla de función. `argp` apunta a una `struct kbsentry`.

`KDGKBDIACR`

: Lee la tabla de acentos del núcleo. `argp` apunta a:

```
struct kbdiacrs {

    unsigned int   kb_cnt;

    struct kbdiacr kbdiacr[256];
};
    
```

: donde `kb_cnt` es el número de entradas del array, cada una de las cuales es una:

```
struct kbdiacr {

    unsigned char diacr;

    unsigned char base;

    unsigned char result;
};
    
```

`KDGETKEYCODE`

: Lee una entrada de la tabla de códigos de tecla del núcleo (de código de exploración a código de tecla). `argp` apunta a:

```
struct kbkeycode {

    unsigned int scancode;

    unsigned int keycode;
};
    
```

: `keycode` se establece de modo que corresponda al `scancode` indicado. (Solo para `89 <= scancode <= 255`. Para `1 <= scancode <= 88`, `keycode == scancode`.) (Desde Linux 1.1.63.)

`KDSETKEYCODE`

: Escribe una entrada de la tabla de códigos de tecla del núcleo. `argp` apunta a una `struct kbkeycode`. (Desde Linux 1.1.63.)

`KDSIGACCEPT`

: El proceso invocante indica que está dispuesto a aceptar la señal `argp` cuando se genere al pulsar una combinación de teclas apropiada. (`1 <= argp <= NSIG`.) (Véase `spawn_console()` en `linux/drivers/char/keyboard.c`.)

## Valor de retorno

En caso de éxito se devuelve 0 (excepto donde se indique lo contrario). En caso de fallo se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `argp` no es válido.

## Estándares

Linux.

## Véase también

`ioctl(2)`, `ioctl_console(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
