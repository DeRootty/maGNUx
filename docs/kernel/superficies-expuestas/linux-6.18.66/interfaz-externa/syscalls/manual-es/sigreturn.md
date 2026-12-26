# sigreturn(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sigreturn.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2008-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sigreturn.2`; SHA-256 `2d632f219a64d9f63fc06fac6171dffd4317dcd49ce78d06b0be2582cdf537b2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`sigreturn, rt_sigreturn` - retornar del manejador de señales y limpiar el marco de pila

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
int sigreturn(...);
```

## Descripción

Si el kernel Linux detecta una señal pendiente no bloqueada para un proceso, en la siguiente transición de dicho proceso al modo de usuario (por ejemplo, al retornar de una llamada al sistema o al volver a ser planificado en la CPU) crea un nuevo marco en la pila del espacio de usuario donde guarda diversos elementos del contexto del proceso: palabra de estado del procesador, registros, máscara de señales y configuración de la pila de señales.

El kernel dispone también que, durante la transición al modo de usuario, se invoque al manejador de señales y que, al retornar este, el control pase a código del espacio de usuario denominado habitualmente «trampolín de señales». Este código invoca a su vez `sigreturn()`.

La llamada `sigreturn()` deshace todos los cambios realizados para invocar al manejador de señales: el cambio de la máscara de señales del proceso y el cambio de pilas de señales (véase `sigaltstack(2)`). Utilizando la información guardada antes en la pila del espacio de usuario, restaura la máscara de señales, cambia de pila y restaura el contexto del proceso (indicadores y registros del procesador, incluidos los punteros de pila y de instrucción), de modo que el proceso reanuda la ejecución en el punto en que la señal la interrumpió.

## Valor de retorno

`sigreturn()` nunca retorna.

## Versiones

Muchos sistemas de `UNIX` tienen una llamada al sistema `sigreturn()` o casi equivalente. Sin embargo, esta llamada no se especifica en `POSIX`, y los detalles de su comportamiento varían entre sistemas.

## Estándares

Ninguno.

## Notas

`sigreturn()` existe solamente para permitir la implementación de los manejadores de señales. Nunca debe llamarse directamente. (De hecho, una función envoltorio sencilla de `sigreturn()` en la biblioteca C de GNU se limita a devolver -1 y establecer `errno` a `ENOSYS`.) Detalles de los argumentos (si los hay) pasados a `sigreturn()` varían dependiendo de la arquitectura. (En algunas arquitecturas, como x86-64, `sigreturn()` no toma argumentos, ya que toda la información que requiere está disponible en el marco de pila que el kernel creó previamente en la pila del espacio de usuario.)

Antiguamente, los sistemas UNIX colocaban el código de trampolín de señal en la pila de usuario. Actualmente, las páginas de la pila de usuario están protegidas para impedir la ejecución de código. Por lo tanto, en los sistemas Linux contemporáneos, dependiendo de la arquitectura, el código del trampolín de señales reside en la `vdso(7)` o en la biblioteca C. En este último caso, la función envoltorio `sigaction(2)` de la biblioteca C informa al kernel de la ubicación del código trampolín colocando su dirección en el campo `sa_restorer` de la estructura `sigaction`, y establece el indicador `SA_RESTORER` en el campo `sa_flags`.

La información guardada del contexto del proceso se coloca en una estructura `ucontext_t` (ver `<sys/ucontext.h>`). Esa estructura es visible dentro del manejador de señales como el tercer argumento de un manejador establecido a través de `sigaction(2)` con el indicador `SA_SIGINFO`.

En algunos otros sistemas `UNIX`, el funcionamiento del trampolín de señales difiere ligeramente. En particular, en algunos sistemas, al volver a la modalidad de usuario, el kernel transfiere el control al trampolín (en lugar de al manejador de señales), y el código del trampolín invoca al manejador y, cuando este retorna, invoca a `sigreturn()`.

### Diferencias entre la biblioteca C y el kernel

La llamada original al sistema Linux se llamaba `sigreturn()`. Con la incorporación de señales de tiempo real en Linux 2.2 se añadió `rt_sigreturn()` para admitir un tipo `sigset_t` ampliado. La biblioteca C de GNU oculta estos detalles utilizando `rt_sigreturn()` de manera transparente cuando el kernel la proporciona.

## Véase también

`kill(2)`, `restart_syscall(2)`, `sigaltstack(2)`, `signal(2)`, `getcontext(3)`, `signal(7)`, `vdso(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
