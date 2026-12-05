# Colaboradores de GCC — bloque 0377

> [Colaboradores](colaboradores.md) · [Siguiente](colaboradores-0378.md) · [Original](originales/contrib.texi)

**Fuente:** `gcc/doc/contrib.texi`, líneas 1–364; blob `6594fe78d2cbfe7619e09c2ef65ad4faf1d77221`. Copyright © 1988–2026 Free Software Foundation, Inc. Traducción asistida de estudio, GFDL 1.3 o posterior; revisión humana y cotejo HTML pendientes. [Edición y licencia](00-edicion-y-licencia.md).

<!-- node Contributors; cindex contributors -->

El proyecto GCC desea dar las gracias a sus numerosos colaboradores. Sin ellos, el proyecto no habría tenido ni de lejos tanto éxito como ha tenido. Cualquier omisión en esta lista es accidental. No dude en ponerse en contacto con jlaw@ventanamicro.com o gerald@pfeifer.com si se le ha omitido o no se enumeran algunas de sus contribuciones. Manténgase esta lista en orden alfabético.

- Analog Devices ayudó a implementar el soporte de tipos de datos complejos e iteradores.
- John David Anglin, por las correcciones relativas a hilos, las mejoras de libstdc++-v3 y la adaptación a HP-UX.
- James van Artsdalen escribió el código que utiliza eficientemente la pila de registros del Intel 80387.
- Abramo y Roberto Bagnara, por la adaptación a SysV68 de la serie Motorola 3300 Delta.
- Alasdair Baird, por diversas correcciones de errores.
- Giovanni Bajo, por analizar numerosos informes de problemas complicados de C++.
- Peter Barada, por mejorar la generación de código para los nuevos núcleos ColdFire.
- Gerald Baumgartner añadió la extensión de firmas al frontal de C++.
- Godmar Back, por sus mejoras de Java y su ánimo.
- Scott Bambrough, por ayudar a portar el compilador de Java.
- Wolfgang Bangerth, por tramitar multitud de informes de errores.
- Jon Beniston, por su adaptación de Java a Microsoft Windows y la adaptación a Lattice Mico32.
- Daniel Berlin, por mejorar el soporte de DWARF 2, acelerar y mejorar las optimizaciones, mejorar el análisis de alias y migrar GCC a Bugzilla.
- Geoff Berry, por su trabajo de serialización de objetos Java y diversos parches.
- Richard Biener, por sus continuas contribuciones y correcciones en la parte intermedia del compilador y por la gestión de versiones.
- David Binderman, por probar la rama principal de GCC con Fedora Rawhide y csmith.
- Laurynas Biveinis, por la gestión de memoria y las correcciones de la adaptación DJGPP.
- Uros Bizjak, por implementar las funciones matemáticas integradas de x87 y por diversas mejoras y correcciones de la parte intermedia y del backend i386.
- Eric Blake, por ayudar a que GCJ y libgcj se ajustaran a las especificaciones.
- Janne Blomqvist, por sus contribuciones a GNU Fortran.
- Hans-J. Boehm, por su recolector de basura, la adaptación de libffi a IA-64 y otros trabajos en Java.
- Segher Boessenkool, por ayudar a mantener la adaptación PowerPC y el combinador de instrucciones, además de diversas contribuciones a la parte intermedia.
- Neil Booth, por su trabajo en cpplib, los puntos de extensión de lenguaje y depuración y otras limpiezas diversas.
- Steven Bosscher, por integrar el frontal de GNU Fortran en GCC y contribuir a la rama tree-ssa.
- Eric Botcazou, por corregir errores de la parte intermedia y del backend por todas partes.
- Per Bothner, por su dirección mediante el comité directivo y diversas mejoras de la infraestructura para admitir nuevos lenguajes. Implementación del frontal de Chill. Implementaciones iniciales de cpplib, fix-header, config.guess, libio y anterior mantenimiento de la biblioteca C++ (libg++). Por idear, diseñar e implementar gran parte de GCJ.
- Devon Bowen ayudó a portar GCC a Tahoe.
- Don Bowman, por sus contribuciones a mips-vxworks.
- James Bowman, por la adaptación a FT32.
- Dave Brolley, por su trabajo en cpplib y Chill.
- Paul Brook, por su trabajo en ARM y el mantenimiento de GNU Fortran.
- Robert Brown implementó el soporte para los sistemas Encore 32000.
- Christian Bruel, por mejorar la eliminación de almacenamientos locales.
- Herman A.J. ten Brugge, por diversas correcciones.
- Joerg Brunsmann, por trabajar en el compilador Java y ayudar con las preguntas frecuentes de GCJ.
- Joe Buck, por su dirección mediante el comité directivo desde su creación hasta 2013.
- Iain Buclaw, por el frontal de D.
- Craig Burley, por dirigir el esfuerzo de G77 Fortran.
- Tobias Burnus, por sus contribuciones a GNU Fortran.
- Stephan Buys, por aportar notas Doxygen para libstdc++.
- Paolo Carlini, por el trabajo en libstdc++: numerosas mejoras de eficiencia de cadenas, búferes de flujo y E/S con formato de C++; ardua labor de investigación sobre los frustrantes problemas de localización y seguimiento de los informes de problemas.
- John Carr, por su trabajo sobre alias, SPARC, mejoras de infraestructura, anteriores contribuciones al comité directivo, optimizaciones de bucles, etc.
- Stephane Carrez, por las adaptaciones a 68HC11 y 68HC12.
- Steve Chamberlain, por el soporte de los procesadores Renesas SH, H8 y PicoJava, y por correcciones de configuración de GCJ.
- Glenn Chambers, por ayudar con las preguntas frecuentes de GCJ.
- John-Marc Chandonia, por diversos parches de libgcj.
- Denis Chertykov, por contribuir y mantener la adaptación AVR, primera adaptación de GCC a una arquitectura de 8 bits.
- Kito Cheng, por su trabajo en RISC-V, incluida la puesta en funcionamiento de la batería de pruebas y el mantenimiento.
- Scott Christley, por sus contribuciones a Objective-C.
- Eric Christopher, por ayudar a portar Java y por sus limpiezas.
- Branko Cibej, por más contribuciones a las advertencias.
- El [proyecto GNU Classpath](https://www.gnu.org/software/classpath/), por todo su código de ejecución incorporado.
- Nick Clifton, por su trabajo en arm, mcore, fr30, v850, m32r, msp430 y rx, `--help` y otros trabajos diversos.
- Michael Cook, por parches de limpieza de libstdc++ para reducir las advertencias.
- R. Kelley Cook, por permitir construir GCC desde un directorio de solo lectura y por otras limpiezas del proceso de construcción y de la documentación.
- Ralf Corsepius, por las pruebas de SH y correcciones menores.
- François-Xavier Coudert, por sus contribuciones a GNU Fortran.
- Stan Cox, por cuidar y mantener la adaptación x86 y por mucho trabajo entre bastidores.
- Alex Crain aportó cambios para el 3b1.
- Ian Dall, por importantes mejoras de la adaptación NS32k.
- Paul Dale, por añadir soporte de la plataforma uClinux al backend m68k.
- Palmer Dabbelt, por mantener la adaptación RISC-V.
- Dario Dariol aportó las cuatro variantes de programas de ejemplo que imprimen una copia de su propio fuente.
- Russell Davidson, por correcciones de fstream y stringstream en libstdc++.
- Bud Davis, por su trabajo en los compiladores G77 y GNU Fortran.
- Mo DeJong, por correcciones de GCJ y libgcj.
- Jerry DeLisle, por sus contribuciones a GNU Fortran.
- DJ Delorie, por la adaptación DJGPP, el mantenimiento de la construcción y de libiberty, diversas correcciones y las adaptaciones M32C, MeP, MSP430 y RL78.
- Arnaud Desitter, por ayudar a depurar GNU Fortran.
- Gabriel Dos Reis, por sus contribuciones a G++, sus contribuciones y mantenimiento de la infraestructura de diagnósticos de GCC y libstdc++-v3, incluidos `valarray<>` y `complex<>`, mantener la biblioteca numérica (incluido ese molesto `<limits>` :-) y mantener al día todo lo relacionado con números.
- Ulrich Drepper, por su trabajo en glibc, las pruebas de GCC con glibc, el soporte ISO C99, el volcado de CFG, etc.; además del soporte de las bibliotecas de ejecución C++, con todo tipo de cuestiones de interfaz C, contribuir y mantener `complex<>`, comprobaciones de coherencia y distribución, arquitectura de configuración, mantenimiento de libio y trabajos iniciales de matemáticas.
- Robert J. Dubner, por su trabajo en el frontal COBOL, acoplando la salida del analizador sintáctico al árbol GENERIC.
- François Dumont, por su trabajo en libstdc++-v3, especialmente el mantenimiento y mejora de `debug-mode` y los contenedores asociativos y no ordenados.
- Zdenek Dvorak, por un nuevo desenrollador de bucles y diversas correcciones.
- Michael Eager, por su trabajo en la adaptación Xilinx MicroBlaze.
- Richard Earnshaw, por su continuo trabajo en ARM.
- David Edelsohn, por su dirección mediante el comité directivo, su continuo trabajo en RS6000/PowerPC, ayudar a limpiar los cambios de bucles de Haifa, realizar por sí solo toda la adaptación AIX de libstdc++ y garantizar que GCC siga funcionando correctamente en AIX.
- Kevin Ediger, por el formato de coma flotante de num_put::do_put en libstdc++.
- Phil Edwards, por su trabajo en libstdc++, incluido el trabajo de configuración, mantenimiento de la documentación, ser el principal responsable de romper las páginas web, la ocasional corrección de iostream y el versionado de símbolos de bibliotecas compartidas.
- Paul Eggert, por trabajos diversos por todo GCC.
- Mark Elbrecht, por diversas mejoras de DJGPP y por el soporte de configuración de localizaciones y correcciones relativas a fstream de libstdc++.
- Vadim Egorov, por correcciones de cadenas, búferes de flujo e iostreams en libstdc++.
- Christian Ehrhardt, por atender los informes de errores.
- Ben Elliston, por trasladar el entorno de ejecución Objective-C a su propio subdirectorio y por su trabajo en autoconf.
- Oleg Endo, por el desarrollo y mantenimiento continuados del backend SuperH.
- Revital Eres, por su trabajo en la adaptación PowerPC 750CL.
- Marc Espie, por el soporte OpenBSD.
- Doug Evans, por gran parte de la infraestructura de optimización global y su trabajo en arc, m32r y SPARC.
- Christopher Faylor, por su trabajo en Cygwin, cuidar y mantener la máquina gcc.gnu.org y ahorrar a sus usuarios multitud de mensajes basura.
- Fred Fish, por el soporte BeOS y correcciones de Ada.
- Ivan Fontes Garcia, por traducir al portugués las preguntas frecuentes de GCJ.
- Peter Gerwinski, por diversas correcciones y el frontal Pascal.
- Kaveh R. Ghazi, por su dirección mediante el comité directivo, el extraordinario trabajo para hacer útiles `-W -Wall -W* -Werror` y probar GCC en multitud de plataformas. Kaveh agradece al CAIP Center de Rutgers University los recursos informáticos que le proporcionó para trabajar en software libre desde finales de los años ochenta hasta 2010.
- John Gilmore, por una donación a la FSF destinada a mejorar GNU Java.
- Judy Goldberg, por sus contribuciones a C++.
- Torbjorn Granlund, por diversas correcciones y la batería de pruebas c-torture, optimización de multiplicación y división por constantes, mejor soporte de long long, mejor asignación de registros de funciones hoja y su dirección mediante el comité directivo.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
