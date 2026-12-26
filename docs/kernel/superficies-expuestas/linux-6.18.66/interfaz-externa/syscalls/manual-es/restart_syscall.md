# restart_syscall(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/restart_syscall.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques de código del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2013, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/restart_syscall.2`; SHA-256 `eadaf23901a192b78d93b9c4060c4e6d348d628e719e40f8ca8b34bd33043cde`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 2.

## Nombre

`restart_syscall` - reiniciar una llamada al sistema después de la interrupción por una señal de parada

## Sinopsis

```
long restart_syscall(void);
```

Nota: glibc no proporciona una función envoltorio para esta llamada al sistema; véase Notas.

## Descripción

La llamada al sistema `restart_syscall()` se utiliza para reiniciar determinadas llamadas al sistema después de que un proceso detenido por una señal (por ejemplo, `SIGSTOP` o `SIGTSTP`) se reanude al recibir una señal `SIGCONT`. Está diseñada exclusivamente para uso interno del kernel.

`restart_syscall()` se utiliza únicamente para reiniciar aquellas llamadas al sistema que, al reiniciarse, deben ajustar sus parámetros temporales: `poll(2)` (desde Linux 2.6.24), `nanosleep(2)` (desde Linux 2.6), `clock_nanosleep(2)` (desde Linux 2.6) y `futex(2)` con las operaciones `FUTEX_WAIT` (desde Linux 2.6.22) y `FUTEX_WAIT_BITSET` (desde Linux 2.6.31). `restart_syscall()` reinicia la llamada interrumpida con un argumento temporal ajustado para tener en cuenta el tiempo ya transcurrido, incluido el tiempo durante el cual el proceso estuvo detenido por una señal. Sin este mecanismo, al reanudar la ejecución no se descontaría correctamente el tiempo transcurrido.

## Valor de retorno

El valor de retorno de `restart_syscall()` es el valor de retorno de la llamada al sistema que se está reiniciando.

## Errores

`errno` se establece de acuerdo con los errores de la llamada al sistema que `restart_syscall()` está reiniciando.

## Estándares

Linux.

## Historia

Linux 2.6.

## Notas

glibc no proporciona una función envoltorio para esta llamada al sistema, porque es de uso exclusivo del kernel y las aplicaciones nunca deben invocarla.

El kernel utiliza `restart_syscall()` para garantizar que, al reiniciar una llamada después de que el proceso haya sido detenido por una señal y reanudado por `SIGCONT`, el tiempo pasado en estado detenido se descuente del intervalo de espera especificado en la llamada original. Por el contrario, en las llamadas al sistema que reciben un argumento de tiempo de espera y se reinician automáticamente tras una señal de parada seguida de `SIGCONT`, pero carecen del mecanismo `restart_syscall()`, al reanudarse el proceso no se descuenta del tiempo de espera el período que permaneció detenido. Ejemplos destacables de llamadas que presentan este problema son `ppoll(2)`, `select(2)` y `pselect(2)`.

Desde el espacio de usuario, la operación de `restart_syscall()` es en gran medida invisible: al proceso que hizo la llamada al sistema que se reinicia, parece que la llamada al sistema se ejecutó y retornó de la manera habitual.

## Véase también

`sigaction(2)`, `sigreturn(2)`, `signal(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
