# CD-20261220-058 — Consumo de recursos de procesos e hilos

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-058.json) · [Base](https://github.com/DeRootty/maGNUx/commit/d350e724a26de92981b76f4637241fb789f285fc)

20-12-2026. Se incorpora una página. El acumulado alcanza 437 de 501 (87,23 %). Quedan 64 pendientes.

## CD-20261220-058-01 — [getrusage(2)](../getrusage.md) · [Original roff](../original/getrusage.2)

El borrador confundía los descendientes de generaciones posteriores con procesos eliminados, invertía la causalidad de los cambios involuntarios de contexto y omitía el nombre de la función en la tabla de atributos. Se aclararon la recogida del estado de los hijos, la memoria residente máxima y la seguridad multihilo. Una nota con la fuente de glibc aclara las versiones citadas por el original para vtimes().

Se cotejaron 11 apartados, 3 bloques literales, los 3 selectores, los 16 campos de la estructura y las 2 entradas de error.

### Pruebas independientes en Linux 6.18.64

Un programa en C compilado con GCC y pthreads midió los incrementos de tiempo de CPU de usuario y de sistema sumados. Las cifras son observaciones de una ejecución.

- Al ejecutar una carga en otro hilo, RUSAGE_SELF aumentó 31 582 µs y RUSAGE_THREAD del hilo principal aumentó 87 µs.
- Tras la terminación de un hijo, waitid con WNOWAIT permitió observarlo sin recoger su estado. RUSAGE_CHILDREN había aumentado 0 µs en ese punto y 31 448 µs tras waitpid.
- El selector 9999 produjo −1 con EINVAL.

Los 57 manifiestos anteriores contienen 436 páginas distintas. Se conservaron el original, la autoría y la licencia. Quedan pendientes la revisión humana y las pruebas en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
