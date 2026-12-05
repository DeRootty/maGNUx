# 16. Comunicación de errores

> [Índice](README.md) · [Edición y licencia](00-edicion-y-licencia.md) · [Anterior](15-problemas-gcc.md) · [Siguiente](17-obtener-ayuda.md)

**Fuente:** GCC 16.1.0, `gcc/doc/bugreport.texi`, líneas 1–83, blob `f9684c8e161bdc7c9ad949dd1ae53550123b23fb`. Traducción directa asistida, pendiente de revisión humana y cotejo HTML íntegro. Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior, conforme al aviso de la edición.

## Bloque 0365

<!-- node Bugs; cindex bugs; cindex reporting bugs -->

Los informes de errores desempeñan un papel esencial para que GCC sea fiable.

Cuando se encuentra un problema, lo primero que se debe hacer es comprobar si ya se conoce. Véase [Causas conocidas de problemas con GCC](15-problemas-gcc.md). Si no se conoce, se debe informar del problema.

- [Criterios](#161-ha-encontrado-un-error): ¿se ha encontrado realmente un error?
- [Comunicación](#162-cómo-y-dónde-comunicar-errores): cómo informar de un error eficazmente.

## 16.1. ¿Ha encontrado un error?

<!-- node Bug Criteria; cindex bug criteria -->

Si no se tiene la certeza de haber encontrado un error, las siguientes pautas pueden servir de orientación:

<!-- cindex fatal signal; cindex core dump -->
- Si el compilador recibe una señal fatal, cualquiera que sea la entrada, se trata de un error del compilador. Los compiladores fiables nunca se bloquean por un fallo.
<!-- cindex invalid assembly code; cindex assembly code, invalid -->
- Si el compilador genera código ensamblador no válido, cualquiera que sea la entrada (salvo una sentencia `asm`), se trata de un error del compilador, a menos que este comunique errores (no solo advertencias) que normalmente impedirían la ejecución del ensamblador.
<!-- cindex undefined behavior; cindex undefined function value; cindex increment operators -->
- Si el compilador genera código ensamblador válido que no ejecuta correctamente el código fuente de entrada, se trata de un error del compilador.

  Sin embargo, es necesario comprobarlo de nuevo para asegurarse, porque puede tratarse de un programa cuyo comportamiento no está definido y que, por casualidad, produjo los resultados deseados con otro compilador de C o C++.

  A menudo los problemas proceden de expresiones con dos operadores de incremento, como `f (*p++, *p++)`. El compilador anterior podría haber interpretado esa expresión de la manera pretendida; GCC podría interpretarla de otra manera. Ninguno de los dos compiladores se equivoca. El error está en el código.

  Una vez localizado el error en una sola línea del código fuente, debería ser fácil comprobar estas cuestiones. Si el programa es correcto y está bien definido, se ha encontrado un error del compilador.
- Si el compilador genera un mensaje de error para una entrada válida, se trata de un error del compilador.
<!-- cindex invalid input -->
- Si el compilador no genera un mensaje de error para una entrada no válida, se trata de un error del compilador. Sin embargo, debe tenerse en cuenta que lo que se considera una «entrada no válida» podría ser para otra persona una «extensión» o una «compatibilidad con la práctica tradicional».
- Si se tiene experiencia como usuario de alguno de los lenguajes admitidos por GCC, las sugerencias para mejorar GCC son bienvenidas en cualquier caso.

## 16.2. Cómo y dónde comunicar errores

<!-- node Bug Reporting; cindex compiler bugs, reporting -->

Los errores deben comunicarse a la base de datos de errores en [GCC Bugzilla](https://gcc.gnu.org/bugzilla/) (`@value{BUGURL}` en la fuente).

---

**Nota editorial:** se conserva el ejemplo de los incrementos tal como figura en la fuente; su interpretación precisa depende del lenguaje y dialecto. No se propone ejecutarlo como prueba de una garantía. El criterio general del diagnóstico se estudia con el estándar aplicable y las extensiones habilitadas.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
