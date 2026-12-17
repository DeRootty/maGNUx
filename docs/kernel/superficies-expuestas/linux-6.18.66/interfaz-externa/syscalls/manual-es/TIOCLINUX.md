# TIOCLINUX(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TIOCLINUX.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, James R. Van Zandt <jrv@vanzandt.mv.com>; Copyright 1995, Andries E. Brouwer <aeb@cwi.nl>; Copyright 1995, Rickard E. Faith <faith@cs.unc.edu>; Copyright 1995, H. Peter Anvin <hpa@storm.net>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2const/TIOCLINUX.2const`; SHA-256 `66151aebae0eb13ce983e45add91be19675ffe132e24ab8edb2cafe37cd94ebf`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`TIOCLINUX` - ioctls para consolas terminales y consolas virtuales

## Sinopsis

```
#include <linux/tiocl.h>  /* Definition of TIOCL_* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, TIOCLINUX, void *argp);
```

## Descripción

La acción de los siguientes ioctls depende del primer byte en la estructura apuntada por `argp`, a la que se refiere aquí como el `subcode`. Estos son legales sólo para el superusuario o el propietario del terminal actual.

`subcode`=`0`

: Desaparecido en Linux 1.1.92. (Con Linux 1.1.92 o posterior, lee desde `/dev/vcs`N o `/dev/vcsa`N en lugar).

`subcode`=`1`

: Obtener información de tarea. Desaparecido en Linux 1.1.92.

`subcode`=`TIOCL_SETSEL`

: Selección de conjunto. `argp` puntos a

:

```
struct {

    char  subcode;

    short xs, ys, xe, ye;

    short sel_mode;
};
    
```

: `xs` y `ys` son la columna inicial y la fila. `xe` y `ye` son la columna final y la fila. (La esquina izquierda de la esquina es fila=column=1.) `sel_mode` puede ser una de las siguientes operaciones:

`TIOCL_SELCHAR`

: Seleccione caracteres por caracteres. Los caracteres de pantalla indicados se resaltan y se guardan en un búfer de núcleo.

: Desde Linux 6.7, utilizando este modo de selección requiere la capacidad `CAP_SYS_ADMIN`.

`TIOCL_SELWORD`

: Seleccione palabra por palabra, ampliando la selección hacia fuera para alinearse con límites de palabras. Los caracteres de pantalla indicados se destacan y guardan en un búfer de núcleo.

: Desde Linux 6.7, utilizando este modo de selección requiere la capacidad `CAP_SYS_ADMIN`.

`TIOCL_SELLINE`

: Seleccione línea por línea, ampliando la selección hacia fuera para seleccionar líneas completas. Los caracteres de pantalla indicados se resaltan y se guardan en un búfer de núcleo.

: Desde Linux 6.7, utilizando este modo de selección requiere la capacidad `CAP_SYS_ADMIN`.

`TIOCL_SELPOINTER`

: Mostrar el puntero a la posición (`xs`, `ys`) o (`xe`, `ye`), que sea más tarde en orden de flujo de texto.

`TIOCL_SELCLEAR`

: Eliminar el actual punto de selección, si es que lo hay, de la consola que sostiene la selección.

: Esto no afecta el texto seleccionado almacenado.

`TIOCL_SELMOUSEREPORT`

: Haga el informe terminal (`xs`, `ys`) como la ubicación actual del ratón utilizando el protocolo de seguimiento `xterm(1)` del ratón (ver `console_codes(4)`).Los bits 4 inferiores de `sel_mode` (`TIOCL_SELBUTTONMASK`) indican la pulsación del botón deseado y modifican la información clave para el evento del ratón.

: Si no se permite la presentación de informes de ratón para el terminal, esta operación produce un error `EINVAL`.

: Desde Linux 6.7, utilizando este modo de selección requiere la capacidad `CAP_SYS_ADMIN`.

`subcode`=`TIOCL_PASTESEL`

: Selección de sabores. Los caracteres en el búfer de selección se escriben a `fd`.

: Desde Linux 6.7, usando este subcódigo requiere la capacidad `CAP_SYS_ADMIN`.

`subcode`=`TIOCL_UNBLANKSCREEN`

: Desbloquear la pantalla.

`subcode`=`TIOCL_SELLOADLUT`

: Establece contenidos de una tabla de búsqueda 256-bit que define caracteres en una "palabra", para la selección de palabras por palabra. (Desde Linux 1.1.32.)

: Desde Linux 6.7, usando este subcódigo requiere la capacidad `CAP_SYS_ADMIN`.

`subcode`=`TIOCL_GETSHIFTSTATE`

: `argp` apunta a un char que se establece al valor de la variable del núcleo `shift_state`. (Desde Linux 1.1.32.)

`subcode`=`TIOCL_GETMOUSEREPORTING`

: `argp` apunta a un char que se establece al valor de la variable del núcleo `report_mouse`. (Desde Linux 1.1.33.)

`subcode`=`8`

: Ancho y altura de pantalla, posición de cursor y todos los pares de caracteres atributos. (Linux 1.1.67 a través de Linux 1.1.91 solamente. Con Linux 1.1.92 o posterior, lee desde *`/dev/vcsa`** en lugar.)

`subcode`=`9`

: Restaurar ancho y altura de pantalla, posición de cursor y todos los pares de caracteres atributos. (Linux 1.1.67 a través de Linux 1.1.91 solamente. Con Linux 1.1.92 o posterior, escriba a *`/dev/vcsa`** en su lugar.)

`subcode`=`TIOCL_SETVESABLANK`

: Maneja la función de ahorro de potencia de la nueva generación de monitores. `VESA` modo de en blanco de pantalla se establece a `argp[1]`, que rige lo que hace el en blanco de pantalla:

`0`

: El en blanco de la pantalla está deshabilitado.

`1`

: Los ajustes de registro del adaptador de vídeo actual se guardan, luego el controlador se programa para apagar los pulsos de sincronización vertical. Esto pone el monitor en modo "standby". Si su monitor tiene un temporizador `Off_Mode`, entonces eventualmente se apagará por sí mismo.

`2`

: Los ajustes actuales se guardan, entonces se apagan los pulsos de sincronización vertical y horizontal. Esto pone el monitor en modo "off". Si su monitor no tiene un temporizador `Off_Mode`, o si desea que su monitor se accione inmediatamente cuando el `blank_timer` se da la vuelta, entonces usted elige esta opción. (`Caution:` Acelerar frecuentemente dañará el monitor.) (Desde Linux 1.1.76.)

`subcode`=`TIOCL_SETKMSGREDIRECT`

: Cambiar el objetivo de mensajes del núcleo ("consola"): por defecto, y si se establece a `0`, los mensajes se escriben al VT actualmente activo. El VT a escribir es un byte único siguiente `subcode`. (Desde Linux 2.5.36.)

`subcode`=`TIOCL_GETFGCONSOLE`

: Devuelve el número de VT actualmente en primer plano. (Desde Linux 2.5.36.)

`subcode`=`TIOCL_SCROLLCONSOLE`

: Desplazar el primer plano VT por la cantidad especificada de `lines` hacia abajo, o la mitad de la pantalla si `0`. `lines` es `(((int32_t `) adultosubcode) + 1. (Desde Linux 2.5.67.)

`subcode`=`TIOCL_BLANKSCREEN`

: Enciende el primer plano de VT, ignorando "pokes" (tipificación): sólo puede ser desenmascarado explícitamente (cambiando VTs, al modo de texto, etc.) (Desde Linux 2.5.71.)

`subcode`=`TIOCL_BLANKEDSCREEN`

: Devuelve el número de VT actualmente en blanco, `0` si ninguno. (Desde Linux 2.5.71.)

`subcode`=`16`

: Nunca se usó.

`subcode`=`TIOCL_GETKMSGREDIRECT`

: Devuelve el objetivo de mensajes del núcleo. (Desde Linux 2.6.17.)

`subcode`=`TIOCL_GETBRACKETEDPASTE`

: Devuelve `1` si la aplicación anuncia compatibilidad entre corchetes con pasta al terminal, `0` de otra manera. (Desde Linux 6.16.)

## Valor de retorno

En caso de éxito, 0 es devuelto (excepto dónde se indica). En el fallo, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `argp` es inválido.

`EPERM`

: Un permiso insuficiente.

## Estándares

Linux.

## Véase también

`ioctl(2)`, `ioctl_console(2)`
