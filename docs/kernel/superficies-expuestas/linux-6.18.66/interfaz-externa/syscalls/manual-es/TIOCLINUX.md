# TIOCLINUX(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TIOCLINUX.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 22-12-2026 (CD-20261222-113). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-113.md).

Autoría: Copyright 1995, James R. Van Zandt <jrv@vanzandt.mv.com>; Copyright 1995, Andries E. Brouwer <aeb@cwi.nl>; Copyright 1995, Rickard E. Faith <faith@cs.unc.edu>; Copyright 1995, H. Peter Anvin <hpa@storm.net>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2const/TIOCLINUX.2const`; SHA-256 `66151aebae0eb13ce983e45add91be19675ffe132e24ab8edb2cafe37cd94ebf`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`TIOCLINUX` — operaciones ioctl para el terminal de consola y las consolas virtuales

## Sinopsis

```
#include <linux/tiocl.h>  /* Definition of TIOCL_* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, TIOCLINUX, void *argp);
```

## Descripción

La acción de las siguientes operaciones ioctl depende del primer byte de la estructura a la que apunta `argp`, denominado aquí `subcode`. Estas operaciones solo están permitidas para el superusuario o el propietario del terminal actual.

`subcode = 0`

: Vuelca el contenido de la pantalla. Desapareció en Linux 1.1.92. (Con Linux 1.1.92 o posterior, léase en su lugar de `/dev/vcsN` o `/dev/vcsaN`).

`subcode = 1`

: Obtiene información de tareas. Desapareció en Linux 1.1.92.

`subcode = TIOCL_SETSEL`

: Establece la selección. `argp` apunta a una estructura:

```
struct {

    char  subcode;

    short xs, ys, xe, ye;

    short sel_mode;
};
    
```

: `xs` e `ys` son la columna y la fila iniciales. `xe` e `ye` son la columna y la fila finales. (La esquina superior izquierda corresponde a fila=columna=1). `sel_mode` puede ser una de las siguientes operaciones:

`TIOCL_SELCHAR`

: Selecciona carácter por carácter. Los caracteres indicados de la pantalla se resaltan y guardan en un búfer del núcleo.

: Desde Linux 6.7, el uso de este modo de selección requiere la capacidad `CAP_SYS_ADMIN`.

`TIOCL_SELWORD`

: Selecciona palabra por palabra, ampliando hacia fuera la selección para ajustarla a los límites de las palabras. Los caracteres indicados de la pantalla se resaltan y guardan en un búfer del núcleo.

: Desde Linux 6.7, el uso de este modo de selección requiere la capacidad `CAP_SYS_ADMIN`.

`TIOCL_SELLINE`

: Selecciona línea por línea, ampliando hacia fuera la selección para seleccionar líneas completas. Los caracteres indicados de la pantalla se resaltan y guardan en un búfer del núcleo.

: Desde Linux 6.7, el uso de este modo de selección requiere la capacidad `CAP_SYS_ADMIN`.

`TIOCL_SELPOINTER`

: Muestra el puntero en la posición (`xs`, `ys`) o (`xe`, `ye`), la que sea posterior en el orden de recorrido del texto.

`TIOCL_SELCLEAR`

: Elimina el resaltado de la selección actual, si lo hay, de la consola que contiene la selección.

: Esto no afecta al texto seleccionado que se ha almacenado.

`TIOCL_SELMOUSEREPORT`

: Hace que el terminal comunique (`xs`, `ys`) como posición actual del ratón, mediante el protocolo de seguimiento del ratón de `xterm(1)` (véase `console_codes(4)`). Los cuatro bits menos significativos de `sel_mode` (`TIOCL_SELBUTTONMASK`) indican la pulsación de botón deseada y la información sobre teclas modificadoras del evento de ratón.

: Si no está habilitada la notificación de eventos de ratón para el terminal, esta operación genera un error `EINVAL`.

: Desde Linux 6.7, el uso de este modo de selección requiere la capacidad `CAP_SYS_ADMIN`.

`subcode = TIOCL_PASTESEL`

: Pega la selección. Los caracteres del búfer de selección se escriben en `fd`.

: Desde Linux 6.7, el uso de este subcódigo requiere la capacidad `CAP_SYS_ADMIN`.

`subcode = TIOCL_UNBLANKSCREEN`

: Reactiva la visualización de la pantalla.

`subcode = TIOCL_SELLOADLUT`

: Establece el contenido de una tabla de consulta de 256 bits que define los caracteres de una «palabra» para la selección palabra por palabra. (Desde Linux 1.1.32).

: Desde Linux 6.7, el uso de este subcódigo requiere la capacidad `CAP_SYS_ADMIN`.

`subcode = TIOCL_GETSHIFTSTATE`

: `argp` apunta a un `char` que se establece al valor de la variable del núcleo `shift_state`. (Desde Linux 1.1.32).

`subcode = TIOCL_GETMOUSEREPORTING`

: `argp` apunta a un `char` que se establece al valor de la variable del núcleo `report_mouse`. (Desde Linux 1.1.33).

`subcode = 8`

: Vuelca la anchura y altura de la pantalla, la posición del cursor y todos los pares carácter-atributo. (Solo desde Linux 1.1.67 hasta Linux 1.1.91. Con Linux 1.1.92 o posterior, léase en su lugar de `/dev/vcsa*`).

`subcode = 9`

: Restaura la anchura y altura de la pantalla, la posición del cursor y todos los pares carácter-atributo. (Solo desde Linux 1.1.67 hasta Linux 1.1.91. Con Linux 1.1.92 o posterior, escríbase en su lugar en `/dev/vcsa*`).

`subcode = TIOCL_SETVESABLANK`

: Gestiona la función de ahorro de energía de la nueva generación de monitores. El modo VESA de apagado de la visualización de pantalla se establece a `argp[1]`, que determina el efecto de dicho apagado:

`0`

: Se deshabilita el apagado de la visualización de pantalla.

`1`

: Se guardan los ajustes actuales de los registros del adaptador de vídeo y se programa el controlador para desactivar los pulsos de sincronización vertical. Esto pone el monitor en modo «standby» (espera). Si el monitor tiene un temporizador `Off_Mode`, terminará apagándose por sí solo.

`2`

: Se guardan los ajustes actuales y, a continuación, se desactivan tanto los pulsos de sincronización vertical como los horizontales. Esto pone el monitor en modo «off» (apagado). Si el monitor no posee un temporizador `Off_Mode` o si se desea que se apague inmediatamente cuando expire `blank_timer`, se elige esta opción. (Precaución: el apagado frecuente dañará el monitor). (Desde Linux 1.1.76).

`subcode = TIOCL_SETKMSGREDIRECT`

: Cambia el destino de los mensajes del núcleo («consola»): por omisión y si se establece a 0, los mensajes se escriben en el terminal virtual (VT) que está activo en ese momento. El VT en el que debe escribirse se especifica mediante un único byte situado a continuación de `subcode`. (Desde Linux 2.5.36).

`subcode = TIOCL_GETFGCONSOLE`

: Devuelve el número del VT que está actualmente en primer plano. (Desde Linux 2.5.36).

`subcode = TIOCL_SCROLLCONSOLE`

: Desplaza el VT en primer plano hacia abajo el número especificado de líneas (`lines`), o media pantalla si es 0. `lines` es `*(((int32_t *)&subcode) + 1)`. (Desde Linux 2.5.67).

`subcode = TIOCL_BLANKSCREEN`

: Apaga la visualización del VT en primer plano, ignorando los «pokes» (pulsaciones de teclado): solo puede reactivarse explícitamente (cambiando de VT, pasando al modo de texto, etc.). (Desde Linux 2.5.71).

`subcode = TIOCL_BLANKEDSCREEN`

: Devuelve el número del VT cuya visualización está actualmente apagada, o 0 si no hay ninguno. (Desde Linux 2.5.71).

`subcode = 16`

: Nunca se ha utilizado.

`subcode = TIOCL_GETKMSGREDIRECT`

: Devuelve el destino de los mensajes del núcleo. (Desde Linux 2.6.17).

`subcode = TIOCL_GETBRACKETEDPASTE`

: Devuelve 1 si la aplicación ha anunciado al terminal su compatibilidad con el pegado entre delimitadores (bracketed paste), o 0 en caso contrario. (Desde Linux 6.16).

## Valor de retorno

En caso de éxito se devuelve 0 (excepto donde se indique otra cosa). En caso de fallo se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `argp` no es válido.

`EPERM`

: Permisos insuficientes.

## Estándares

Linux.

## Véase también

`ioctl(2)`, `ioctl_console(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
