# ioctl_kd(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ioctl_kd.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, James R. Van Zandt <jrv@vanzandt.mv.com>; Copyright 1995, Andries E. Brouwer <aeb@cwi.nl>; Copyright 1995, Rickard E. Faith <faith@cs.unc.edu>; Copyright 1995, H. Peter Anvin <hpa@storm.net>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/ioctl_kd.2`; SHA-256 `c29936564f65069c713e0ae66f693b49869978621ede712e6fa6c477fe516bf2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 1.

## Nombre

`ioctl_kd` - ioctls para consolas terminales y consolas virtuales

## Sinopsis

```
#include <linux/kd.h>  /* Definition of op constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, unsigned long op, void *argp);
```

## Descripción

Las siguientes operaciones `ioctl(2)` específicas para Linux son compatibles con terminales de consolas y consolas virtuales.

`KDGETLED`

: Obtener el estado de los LEDs. `argp` puntos a `uint8_t`. Los tres pedazos inferiores de ``argp* se fijan al estado de los LEDs, como sigue:

|  |  |  |
    | --- | --- | --- |
| `LED_CAP` | `0x04` | capucha de cierre led |
| `LED_NUM` | `0x02` | bloqueo num led |
| `LED_SCR` | `0x01` | Pergamino de bloqueo led |

`KDSETLED`

: Los LEDs se ajustan a los tres pedazos inferiores del entero largo no firmado en `argp`. Sin embargo, si se establece un bit de orden superior, los LED se vuelven a la normalidad: mostrando el estado de las funciones de teclado de la bloqueo de tapas, bloqueo num y bloqueo de desplazamiento.

Antes de Linux 1.1.54, los LEDs simplemente reflejaban el estado de los indicadores de teclado correspondientes, y `KDGETLED`/`KDSETLED` también cambiarían los indicadores de teclado. Desde Linux 1.1.54 los LEDs pueden ser hechos para mostrar información arbitraria, pero por defecto muestran los indicadores de teclado. Los siguientes dos ioctls se utilizan para acceder a los indicadores de teclado.

`KDGKBLED`

: Obtener indicadores de teclado CapsLock, NumLock, ScrollLock (no luces). `argp` puntos a `uint8_t` que se establece en el estado de el indicador. Los tres bits de bajo orden (mask `0x7`) obtienen el estado de el indicador actual, y los bits de bajo pedido de la siguiente nibble (mask `0x70`) obtienen el estado de el indicador predeterminada. (Desde Linux 1.1.54.)

`KDSKBLED`

: Establece los indicadores del teclado CapsLock, NumLock y ScrollLock (no las luces). `argp` es un entero `unsigned long` que contiene el estado deseado. Los tres bits de menor peso (máscara `0x7`) contienen el estado del indicador, y los bits de menor peso del siguiente grupo de cuatro bits (máscara `0x70`) contienen el estado predeterminado. (Desde Linux 1.1.54.)

`KDGKBTYPE`

: Obtener el tipo de teclado. Esto devuelve el valor `KB_101`, definido como `0x02`.

`KDADDIO`

: Añadir puerto I/O como válido. Equivalente a `ioperm(arg,1,1)`.

`KDDELIO`

: Eliminar el puerto I/O como válido. Equivalente a `ioperm(arg,1,0)`.

`KDENABIO`

: Permite I/O a videoconferencia. Equivalente a `ioperm(0x3b4, 0x3df-0x3b4+1, 1)`.

`KDDISABIO`

: Desactivar I/O a videoconferencia. Equivalente a `ioperm(0x3b4, 0x3df-0x3b4+1, 0)`.

`KDSETMODE`

: Establece el modo texto/gráficos. `argp` es un entero sin signo que contiene uno de los valores siguientes:

|  |  |
    | --- | --- |
| `KD_TEXT` | `0x00` |
| `KD_GRAPHICS` | `0x01` |

`KDGETMODE`

: Obtener el modo de texto/imágenes. `argp` apunta a un `int` que se establece a uno de los valores mostrados anteriormente para `KDSETMODE`.

`KDMKTONE`

: Generar tono de longitud especificada. Los bits inferiores 16 del entero largo no firmado en `argp` especificar el período en ciclos de reloj, y los bits superiores 16 dan la duración en msec. Si la duración es cero, el sonido se apaga. El control devuelve inmediatamente. Por ejemplo, `argp` = (125 se indicaron identificado16) + `0x637`G especificaría el beep (Así, desde Linux 0.99pl1; roto en Linux 2.1.49-50.)

`KIOCSOUND`

: Inicio o parar la generación de sonido. Los bits 16 inferiores de `argp` especifican el período en ciclos de reloj (es decir, `argp` = 1193180/frecuencia). `argp` = 0 apaga el sonido. En cualquier caso, el control devuelve inmediatamente.

`GIO_CMAP`

: Obtenga el mapa de color predeterminado actual del kernel. `argp` puntos a una matriz 48-byte. (Desde Linux 1.3.3.)

`PIO_CMAP`

: Cambiar el mapa de color de texto predeterminado. `argp` apunta a una matriz 48-byte que contiene, en orden, los valores rojo, verde y azul para los colores de pantalla disponibles 16: 0 está apagado, y 255 es de intensidad completa. Los colores predeterminados son, en orden: negro, rojo oscuro, verde oscuro, azul oscuro, oscuro, gris claro, rojo brillante, rojo brillante (Desde Linux 1.3.3.)

`GIO_FONT`

: Consigue 256-character screen font en formato ampliado. `argp` puntos a una matriz 8192-byte. Fails con código de error `EINVAL` si la fuente actualmente cargada es una fuente 512-character, o si la consola no está en modo de texto.

`GIO_FONTX`

: Consigue la fuente de pantalla e información asociada. `argp` puntos a una consolafontdesc estructura (ver `PIO_FONTX`). En llamada, el `charcount` campo debe establecerse al máximo número de caracteres que caben en el búfer señalado por `chardata`A cambio, el `charcount` y `charheight` están llenos de los datos correspondientes para la fuente actualmente cargada, y el `chardata` array contiene los datos de fuentes si el valor inicial `charcount` se indicó que había suficiente espacio disponible; de lo contrario, el búfer es intacto y `errno` se establece a `ENOMEM`. (Desde Linux 1.3.1.)

`PIO_FONT`

: Establece la fuente de pantalla de 256 caracteres. Carga la fuente en el generador de caracteres EGA/VGA. `argp` apunta a un mapa de 8192 bytes, con 32 bytes por carácter. Solo se utilizan los primeros N para una fuente de 8×N (`0 < N <= 32`). Esta llamada también invalida el mapeo Unicode.

`PIO_FONTX`

: Configura la fuente de pantalla y la información de renderización asociada. `argp` puntos a

:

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

: Si es necesario, la pantalla será redimensionada apropiadamente, y `SIGWINCH` enviado a los procesos apropiados. Esta llamada también invalida la asignación Unicode. (Desde Linux 1.3.1.)

`PIO_FONTRESET`

: Se reinicia la fuente de pantalla, tamaño y asignación Unicode a los defectos de arranque. `argp` no se utiliza, pero debe configurarse a `NULL` para garantizar la compatibilidad con futuras versiones de Linux. (Desde Linux 1.3.28.)

`GIO_SCRNMAP`

: Obtener mapeo de pantalla desde el kernel. `argp` puntos a un área de tamaño `E_TABSZ`, que se carga con las posiciones de fuentes utilizadas para mostrar cada personaje. Esta llamada es probable que devuelva información inútil si la fuente actualmente cargada es más que 256 caracteres.

`GIO_UNISCRNMAP`

: Obtiene del kernel el mapa Unicode completo de la pantalla. `argp` apunta a un área de tamaño `E_TABSZ * sizeof(unsigned short)`, que se rellena con los valores Unicode que representa cada carácter. Se utiliza un conjunto especial de valores Unicode, a partir de U+F000, para representar mapeos directos a la fuente tipográfica. (Desde Linux 1.3.1.)

`PIO_SCRNMAP`

: Carga la tabla "desfinable del usuario" (cuarta) en el núcleo que mapas bytes en símbolos de pantalla de consola. `argp` puntos a una zona de tamaño `E_TABSZ`.

`PIO_UNISCRNMAP`

: Carga la tabla "desfinable de usuario" (cuarta) en el núcleo que mapas bytes en Unicodes, que se traducen en símbolos de pantalla según el mapa Unicode-to-font actualmente cargado. Los Unicodes Especiales que comienzan en U+`F000` pueden ser utilizados para mapear directamente a los símbolos de fuente. (Desde Linux 1.3.1.)

`GIO_UNIMAP`

: Obtener la asignación Unicode-to-font del kernel. `argp` puntos a a

:

```
struct unimapdesc {

    unsigned short  entry_ct;

    struct unipair *entries;
};
    
```

: donde `entries` apunta a una matriz de:

```
struct unipair {

    unsigned short unicode;

    unsigned short fontpos;
};
    
```

: (Desde Linux 1.1.92.)

`PIO_UNIMAP`

: Ponga unicode-to-font mapping en kernel. `argp` apunta a un struct unimapdesc. (Desde Linux 1.1.92)

`PIO_UNIMAPCLR`

: Mesa clara, posiblemente aconsejar algoritmo hash. `argp` apunta a un

:

```
struct unimapinit {

    unsigned short advised_hashsize;  /* 0 if no opinion */

    unsigned short advised_hashstep;  /* 0 if no opinion */

    unsigned short advised_hashlevel; /* 0 if no opinion */
};
    
```

: (Desde Linux 1.1.92.)

`KDGKBMODE`

: Consigue el modo de teclado actual. `argp` puntos a `long` que se establece a uno de estos:

|  |  |
    | --- | --- |
| `K_RAW` | `0x00` /` Raw (scancode) mode `/ |
| `K_XLATE` | `0x01` /` Translate keycodes using keymap `/ |
| `K_MEDIUMRAW` | `0x02` /` Medium raw (scancode) mode `/ |
| `K_UNICODE` | `0x03` /` Unicode mode `/ |
| `K_OFF` | `0x04` /` Disabled mode (since Linux 2.6.39) `/ |

`KDSKBMODE`

: Configura el modo de teclado actual. `argp` es un `long` igual a uno de los valores mostrados para `KDGKBMODE`.

`KDGKBMETA`

: Consigue meta modo de manejo de claves. `argp` apunta a `long` que se establece a uno de estos:

|  |  |  |
    | --- | --- | --- |
| `K_METABIT` | `0x03` | set alta orden bit |
| `K_ESCPREFIX` | `0x04` | escape prefijo |

`KDSKBMETA`

: Establece un modo de manejo de claves meta. `argp` es un `long` igual a uno de los valores mostrados anteriormente para `KDGKBMETA`.

`KDGKBENT`

: Consigue una entrada en la tabla de traducción clave (código de acción). `argp` puntos a

:

```
struct kbentry {

    unsigned char  kb_table;

    unsigned char  kb_index;

    unsigned short kb_value;
};
    
```

: con los dos primeros miembros rellenados: `kb_table` selecciona la tabla de teclas (`0 <= kb_table < MAX_NR_KEYMAPS`), y `kb_index` es el código de tecla (`0 <= kb_index < NR_KEYS`). `kb_value` se establece en el código de acción correspondiente, o en `K_HOLE` si no existe esa tecla, o en `K_NOSUCHMAP` si `kb_table` no es válido.

`KDSKBENT`

: Se establece una entrada en la tabla de traducción. `argp` puntos a un kbentry struct.

`KDGKBSENT`

: Consigue una cadena de teclas de función. `argp` puntos a

:

```
struct kbsentry {

    unsigned char kb_func;

    unsigned char kb_string[512];
};
    
```

: `kb_string` se establece en la cadena (noll-terminated) correspondiente al código de acción clave de función `kb_func`th.

`KDSKBSENT`

: Se establece una entrada de cadena de clave de función. `argp` apunta a un kbsentry struct.

`KDGKBDIACR`

: Lea la tabla de acento del núcleo. `argp` puntos a

:

```
struct kbdiacrs {

    unsigned int   kb_cnt;

    struct kbdiacr kbdiacr[256];
};
    
```

: donde `kb_cnt` es el número de entradas en el array, cada una de las cuales es una :

```
struct kbdiacr {

    unsigned char diacr;

    unsigned char base;

    unsigned char result;
};
    
```

`KDGETKEYCODE`

: Lea la entrada de la tabla de código clave del núcleo (puede código a código clave). `argp` apunta a un

:

```
struct kbkeycode {

    unsigned int scancode;

    unsigned int keycode;
};
    
```

: `keycode` se establece para corresponder al código de exploración indicado (`89 <= scancode <= 255` únicamente; para `1 <= scancode <= 88`, `keycode == scancode`). (Desde Linux 1.1.63.)

`KDSETKEYCODE`

: Escribe la entrada de la tabla de claves del núcleo. `argp` apunta a un código de claves struct. (Desde Linux 1.1.63.)

`KDSIGACCEPT`

: El proceso invocante indica que está dispuesto a aceptar la señal `argp` cuando se genere al pulsar una combinación de teclas apropiada (`1 <= argp <= NSIG`). (Véase `spawn_console()` en `linux/drivers/char/keyboard.c`.)

## Valor de retorno

En caso de éxito, 0 es devuelto (excepto dónde se indica). En el fallo, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `argp` es inválido.

## Estándares

Linux.

## Véase también

`ioctl(2)`, `ioctl_console(2)`
