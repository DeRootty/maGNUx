# PR_RISCV_SET_ICACHE_FLUSH_CTX(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_RISCV_SET_ICACHE_FLUSH_CTX.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2024, Rivos, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_RISCV_SET_ICACHE_FLUSH_CTX.2const`; SHA-256 `67a01a6a06f34b316d1db48a68ecd2182b520a3f1eab8a46383980349b05d7f2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_RISCV_SET_ICACHE_FLUSH_CTX` - habilitar o deshabilitar instrucciones de vaciado de la caché de instrucciones en espacio de usuario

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

En el contexto por hilo (es decir, `scope` se establece en `PR_RISCV_SCOPE_PER_THREAD`), solo el hilo que invoca la función puede emitir instrucciones de vaciado de la caché de instrucciones. Cuando se migra ese hilo, se garantiza que la caché de instrucciones del hart correspondiente sea coherente con el almacenamiento de instrucciones.

En los núcleos configurados sin `SMP`, la operación `PR_RISCV_SET_ICACHE_FLUSH_CTX` de prctl no tiene efecto (nop), puesto que no se producen migraciones entre harts.

Se pueden especificar los siguientes valores para `ctx`:

`PR_RISCV_CTX_SW_FENCEI_ON` (desde Linux 6.10)

: Permite `fence.i` en espacio de usuario.

`PR_RISCV_CTX_SW_FENCEI_OFF` (desde Linux 6.10)

: Prohíbe `fence.i` en espacio de usuario. Afecta a todos los hilos del proceso cuando `scope` se establece en `PR_RISCV_SCOPE_PER_PROCESS`. Por tanto, debe usarse con precaución: solo cuando pueda garantizarse que ningún hilo del proceso emitirá `fence.i` desde ese momento.

Se pueden especificar los siguientes valores para `scope`:

`PR_RISCV_SCOPE_PER_PROCESS` (desde Linux 6.10)

: Asegurar que la icache de cualquier hilo en este proceso sea coherente con el almacenamiento de instrucciones al migrar.

`PR_RISCV_SCOPE_PER_THREAD` (desde Linux 6.10)

: Asegurar que la icache del hilo actual sea coherente con el almacenamiento de instrucciones al migrar.

## Ejemplos

Los siguientes archivos están destinados a ser compilados y vinculados entre sí. La función `modify_instruction()` sustituye una suma de cero por una suma de uno, de modo que la secuencia de instrucciones de `get_value()` pasa de devolver cero a devolver uno.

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

Linux. RISC-V solamente.

## Historia

Linux 6.10 (RISC-V).

## Véase también

`prctl(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
