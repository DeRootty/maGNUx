# restart_syscall(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/restart_syscall.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2013, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/restart_syscall.2`; SHA-256 `eadaf23901a192b78d93b9c4060c4e6d348d628e719e40f8ca8b34bd33043cde`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 2.

## Nombre

`restart_syscall` - reiniciar una llamada al sistema después de la interrupción por una señal de stop

## Sinopsis

```
long restart_syscall(void);
```

`Note`: No hay envoltura de glibc para esta llamada al sistema; ver `NOTES`.

## Descripción

La llamada al sistema `restart_syscall()` se utiliza para reiniciar ciertas llamadas al sistema después de un proceso que fue detenido por una señal (por ejemplo, `SIGSTOP` o `SIGTSTP`) se retoma después de recibir una señal `SIGCONT`. Esta llamada al sistema está diseñada sólo para uso interno por el núcleo.

`restart_syscall()` se utiliza para reiniciar solamente las llamadas al sistema que, cuando se reinicia, deben ajustar sus parámetros relacionados con el tiempo —nombre `poll(2)` (desde Linux 2.6.24), `nanosleep(2)` (desde Linux 2.6), `clock_nanosleep(2)` (desde Linux 2.6), y `futex(2)`, cuando se emplea con el `FUTEX_WAIT` (desde Linux 2.6.22) y `FUTEX_WAIT_BITSET` (desde Linux 2.6.31) operaciones. `restart_syscall()` reinicie la llamada al sistema interrumpida con un argumento de tiempo que se ajusta adecuadamente para explicar el tiempo que ya ha transcurrido (incluyendo el tiempo en que el proceso fue detenido por una señal). Sin el mecanismo `restart_syscall()`, reiniciar estas llamadas al sistema no se deducir correctamente el tiempo ya transcurrido cuando el proceso continuó la ejecución.

## Valor de retorno

El valor de retorno de `restart_syscall()` es el valor de retorno de cualquier llamada al sistema que se está restableciendo.

## Errores

`errno` se establece según los errores para cualquier llamada al sistema está siendo reiniciada por `restart_syscall()`.

## Estándares

Linux.

## Historia

Linux 2.6.

## Notas

No hay envoltura de glibc para esta llamada al sistema, porque está destinado a ser utilizado sólo por el núcleo y nunca debe ser llamado por aplicaciones.

El núcleo utiliza `restart_syscall()` para asegurar que cuando una llamada al sistema se reinicia después de que un proceso haya sido detenido por una señal y luego reanudado por `SIGCONT`, entonces el tiempo que el proceso que se gasta en el estado detenido se cuenta con el intervalo de tiempo especificado en la llamada al sistema original. En el caso de llamadas al sistema que toman un argumento de tiempo y reinician automáticamente después de una señal de parada más `SIGCONT`, pero que no tienen `restart_syscall()` mecanismo construido en, entonces, después de que el proceso reanudar la ejecución, el tiempo que el proceso gastado en el estado de parada no se cuenta con el valor de tiempo de salida. `ppoll(2)`, `select(2)`, y `pselect(2)`.

Desde el espacio de usuario, la operación de `restart_syscall()` es en gran medida invisible: al proceso que hizo la llamada al sistema que se reinicia, parece como si esa llamada al sistema se ejecutara y volviera de la manera habitual.

## Véase también

`sigaction(2)`, `sigreturn(2)`, `signal(7)`
