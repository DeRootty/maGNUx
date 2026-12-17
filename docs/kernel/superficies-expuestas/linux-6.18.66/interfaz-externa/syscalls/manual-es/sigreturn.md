# sigreturn(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sigreturn.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2008-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sigreturn.2`; SHA-256 `2d632f219a64d9f63fc06fac6171dffd4317dcd49ce78d06b0be2582cdf537b2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`sigreturn, rt_sigreturn` - volver desde el controlador de señal y el marco de la pila de limpieza

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
int sigreturn(...);
```

## Descripción

Si el kernel de Linux determina que una señal desbloqueada está pendiente para un proceso, entonces, en la próxima transición de nuevo al modo de usuario en ese proceso (por ejemplo, a la vuelta de una llamada al sistema o cuando el proceso se reescalifica en el `CPU`), crea un nuevo marco en la pila de espacio-usuario donde guarda varias piezas de contexto de proceso (palabra de estado del procesador, registros, máscara de señal y configuración de la pila).

El núcleo también organiza que, durante la transición de nuevo al modo de usuario, se llama el manejador de señales, y que, a su regreso del manejador, el control pasa a un pedazo de código de usuario-espacio comúnmente llamado la "planolina de señal". `sigreturn()`.

Esta llamada `sigreturn()` deshacer todo lo que se hizo - cambiar la máscara de señal del proceso, cambiar las pilas de señal (ver `sigaltstack(2)`)- para invocar el manipulador de señal. Usando la información que se guardó anteriormente en la pila de espacio-usuario `sigreturn()` restaura la máscara de señal del proceso, cambia las pilas y restaura el contexto del proceso (importadores indicadores y registros, incluyendo el punto de ejecución y la instrucción de reiniciación señal.

## Valor de retorno

`sigreturn()` nunca regresa.

## Versiones

Muchos sistemas de `UNIX` tienen una llamada al sistema `sigreturn()` o casi equivalente. Sin embargo, esta llamada no se especifica en `POSIX`, y los detalles de su comportamiento varían en todos los sistemas.

## Estándares

Ninguno.

## Notas

`sigreturn()` existe solamente para permitir la implementación de los manipuladores de señal. Nunca debe llamarse directamente. (De hecho, un simple envoltorio `sigreturn()` en la biblioteca `GNU` C simplemente devuelve -1, con `errno` set a `ENOSYS`.) Detalles de los argumentos (si los hay) pasados a `sigreturn()` varían dependiendo de la arquitectura. (En algunas arquitecturas, como x86-64, `sigreturn()` no toma argumentos, ya que toda la información que requiere está disponible en el marco de pila que fue creado previamente por el núcleo en la pila de espacio-usuario.)

Una vez por vez, los sistemas `UNIX` colocan el código de trampolín de señal en la pila de usuario. Actualmente, las páginas de la pila de usuario están protegidas para desactivar la ejecución de código. Por lo tanto, en los sistemas Linux contemporáneos, dependiendo de la arquitectura, el código de trampolín de señal vive ya sea en la `vdso(7)` o en la biblioteca C. En este último caso, la función de envoltura `sigaction(2)` de la biblioteca C informa al núcleo de la ubicación del código trampolín colocando su dirección en el campo `sa_restorer` de la estructura `sigaction`, y establece el indicador `SA_RESTORER` en el campo `sa_flags`.

La información de contexto de proceso guardado se coloca en una estructura `ucontext_t` (ver `<sys/ucontext.h>`). Esa estructura es visible dentro del manipulador de señal como el tercer argumento de un manejador establecido a través de `sigaction(2)` con el indicador `SA_SIGINFO`.

En algunos otros sistemas `UNIX`, la operación de la trampolina de señal difiere un poco. En particular, en algunos sistemas, al volver a la modalidad de usuario, el núcleo pasa el control a la trampolina (en lugar del manipulador de señal), y el código trampolín llama al manejador de señal (y luego llama `sigreturn()` una vez que el manejador regrese).

### Diferencias de biblioteca/canal C

La llamada original del sistema Linux fue nombrada `sigreturn()`. Sin embargo, con la adición de señales en tiempo real en Linux 2.2, una nueva llamada al sistema, `rt_sigreturn()` fue agregado para apoyar un tipo agrandado `sigset_t`. La biblioteca `GNU` C esconde estos detalles de nosotros, empleando transparentemente `rt_sigreturn()` cuando el núcleo lo proporciona.

## Véase también

`kill(2)`, `restart_syscall(2)`, `sigaltstack(2)`, `signal(2)`, `getcontext(3)`, `signal(7)`, `vdso(7)`
