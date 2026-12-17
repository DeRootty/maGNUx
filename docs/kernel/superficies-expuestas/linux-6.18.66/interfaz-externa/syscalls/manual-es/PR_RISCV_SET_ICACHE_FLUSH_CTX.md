# PR_RISCV_SET_ICACHE_FLUSH_CTX(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_RISCV_SET_ICACHE_FLUSH_CTX.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2024, Rivos, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_RISCV_SET_ICACHE_FLUSH_CTX.2const`; SHA-256 `67a01a6a06f34b316d1db48a68ecd2182b520a3f1eab8a46383980349b05d7f2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_RISCV_SET_ICACHE_FLUSH_CTX` - instrucciones de conmutación de icache activables en el espacio de usuario

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_RISCV_SET_ICACHE_FLUSH_CTX, unsigned long ctx,
          unsigned long scope);
```

## Descripción

El contexto y el alcance pueden ser proporcionados utilizando `ctx` y `scope` respectivamente.

Cuando `scope` se establece en `PR_RISCV_SCOPE_PER_PROCESS`, todos los hilos del proceso tienen permitido emitir instrucciones de vaciado de la caché de instrucciones (icache). Cuando se migra cualquier hilo del proceso, se garantiza que la icache del hart correspondiente sea coherente con el almacenamiento de instrucciones. Esto no establece garantías fuera de la migración. Si un hilo modifica una instrucción que otro hilo podría intentar ejecutar, este último aún debe emitir una instrucción de vaciado de la icache antes de intentar ejecutar la instrucción potencialmente modificada. Debe hacerlo el programa del espacio de usuario.

En el contexto per-tread (es decir, `scope` se establece a `PR_RISCV_SCOPE_PER_THREAD`) sólo el hilo llamando a esta función se permite emitir instrucciones de flushing icache. Cuando el hilo se migra, el icache de la correspondiente hart se garantizará que sea consistente con el almacenamiento de instrucciones.

En los núcleos configurados sin `SMP`, este prctl `PR_RISCV_SET_ICACHE_FLUSH_CTX` es un nop ya que las migraciones a través de harts no ocurrirán.

Se pueden especificar los siguientes valores para `ctx`:

`PR_RISCV_CTX_SW_FENCEI_ON` (desde Linux 6.10)

: Permitir vallas.i en el espacio de usuario.

`PR_RISCV_CTX_SW_FENCEI_OFF` (desde Linux 6.10)

: Disallow fence.i en espacio de usuario. Todos los hilos en un proceso se verá afectado cuando `scope` se establece a `PR_RISCV_SCOPE_PER_PROCESS`. Por lo tanto, hay que tomar precaución; utilizar esta indicador sólo cuando usted puede garantizar que ningún hilo en el proceso emitirá cerca.i desde este punto en adelante.

Se pueden especificar los siguientes valores para `scope`:

`PR_RISCV_SCOPE_PER_PROCESS` (desde Linux 6.10)

: Asegurar que la icache de cualquier hilo en este proceso sea coherente con el almacenamiento de instrucciones sobre migración.

`PR_RISCV_SCOPE_PER_THREAD` (desde Linux 6.10)

: Asegurar que la icache del hilo actual sea coherente con el almacenamiento de instrucciones sobre migración.

## Ejemplos

Los siguientes archivos están destinados a ser compilados y vinculados entre sí. La función `modify_instruction`() reemplaza una adición con cero con una adición, causando la secuencia de instrucciones en `get_value`() para cambiar de devolver un cero a devolver uno.

### Fuente del programa: cmodx.c

```
#include <stdio.h>
#include <sys/prctl.h>
extern int get_value(void);
extern void modify_instruction(void);
int
main(void)
{

    int value = get_value();

    printf("Value before cmodx: %d\n", value);

    // Call prctl before first fence.i is called

    prctl(PR_RISCV_SET_ICACHE_FLUSH_CTX, PR_RISCV_CTX_SW_FENCEI_ON,

          PR_RISCV_SCOPE_PER_PROCESS);

    modify_instruction();

    // Call prctl after final fence.i is called in process

    prctl(PR_RISCV_SET_ICACHE_FLUSH_CTX, PR_RISCV_CTX_SW_FENCEI_OFF,

          PR_RISCV_SCOPE_PER_PROCESS);

    value = get_value();

    printf("Value after cmodx: %d\n", value);

    return 0;
}
```

### Fuente del programa: cmodx.S

```
.option norvc
.text
.global modify_instruction
modify_instruction:
lw a0, new_insn
lui a5,%hi(old_insn)
sw  a0,%lo(old_insn)(a5)
fence.i
ret
.section modifiable, "awx"
.global get_value
get_value:
li a0, 0
old_insn:
addi a0, a0, 0
ret
.data
new_insn:
addi a0, a0, 1
```

### Resultado previsto

```
Value before cmodx: 0
Value after cmodx: 1
```

## Estándares

Linux. `RISC`-V solamente.

## Historia

Linux 6.10 (`RISC`-V).

## Véase también

`prctl(2)`
