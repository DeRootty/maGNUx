# Protocolo de recuperación intermedia de lotes T-002

> [Índice semántico](README.md) · [Pendientes de maGNUx](../../../../notas/PENDIENTES.md)

**Adoptado y precisado el 27-12-2026 por instrucción del autor.** Aplicable a los lotes siguientes y al trabajo que se retome. Una interrupción de sesión, cuota, red o entorno no debe obligar a repetir evidencias comprobadas. Un checkpoint NO es un lote terminado, no avanza el contador, no altera prioridades ni acredita revisión humana o ingeniería.

## Secuencia de trabajo y persistencia

1. **Fijación y adquisición.** Registrar lote, alcance y exclusiones, SHA base de maGNUx y revisiones exactas upstream, rutas, hashes Git/SHA-256 comprobados, consultas fallidas, inventarios (incluidas limitaciones de paginación) y ubicación de artefactos. Guardar un checkpoint al completar este paso o antes de esperar una recuperación larga.
2. **Análisis incremental.** Por cada grupo coherente de contratos/fichas, conservar borradores y evidencia de cada caso, estados (confirmado estáticamente, incertidumbre, pendiente), límites y acciones restantes. Guardar otro checkpoint al terminar cada grupo; si se aproxima una restricción o interrupción, guardar también el estado alcanzado sin esperar una ficha completa.
3. **Integración provisional.** Guardar manifiesto, borradores y detalle de pendientes antes de ejecutar auditorías de navegación, integridad o de publicación; anotar el resultado de cada prueba y la versión exacta a la que corresponde. Guardar inmediatamente si una auditoría falla o queda pendiente.
4. **Cierre del alcance.** Solo tras revisar los criterios de cierre documental del índice, verificar que el árbol preparado corresponde al auditado y publicar en la rama principal sin sobrescribir avances ajenos. Registrar commit y verificar head/manifiesto en remoto; distinguir cotejo estático focalizado, textual/bilingüe y ejecución. El siguiente lote se propone solo tras esta comprobación.
5. **Retirada de artefactos provisionales.** Una vez verificada la publicación definitiva y comprobado que no queda evidencia exclusiva en la rama provisional, eliminar la rama de recuperación y sus borradores/cachés exclusivos que ya no resulten necesarios. Conservar en master las fuentes identificadas, hashes, contratos, alcance, auditorías y pendientes necesarios para la revisión humana. Verificar que la rama provisional ya no existe; no confundir retirada de la referencia con borrado físico inmediato de objetos Git. Si la herramienta no permite eliminar la rama, registrar la retirada pendiente y comunicarlo; no marcarla eliminada sin comprobarlo.

## Formato y ubicación

- Rama separada por lote: `recuperacion/T-002-lote-NNN`. Cada actualización es un commit de avance no contabilizable, con parent verificable y sin forzar refs. Mantener el histórico únicamente mientras el lote esté abierto o no haya sido verificada su integración definitiva.
- Manifiesto `checkpoint-lote-NNN.json`: lote, fecha, `estado=checkpoint-incompleto-no-contabilizar`, SHA de base principal, refs upstream, rutas y hashes, artefactos redactados y sus hashes, pruebas realizadas/pendientes, incertidumbres, descripción exacta del siguiente paso. No registrar claves ni datos privados. No duplicar fuentes de terceros innecesariamente; conservar URL fijada y huella verificable, y archivo de origen autorizado cuando sea necesario para recuperar miembros exactos y no esté ya garantizada su disponibilidad.
- Guardar fichas parciales en la misma rama. Comprobar que commit/ref remoto existen y coinciden con el artefacto preparado; no confundir caché local, commit sin referencia ni borrador conversacional con persistencia remota. Si falla la publicación, declarar el checkpoint local no sincronizado y su ruta; no atribuirle persistencia remota.
- En la reanudación, leer primero el head de master y el último checkpoint; si ya está integrado, verificar y no duplicar. En caso contrario, comparar base, hashes y estado de artefactos, recuperar únicamente lo ausente o inconsistente, revalidar sin redescargar fuentes íntegras y continuar por los pendientes. Si cambió master, reconciliar explícitamente antes de integrar; nunca forzar la actualización. Si tarball/artefacto no disponible, conservar huellas y registrar limitación; no atribuir nueva comprobación al resultado histórico.
- No introducir la rama provisional en la tabla de lotes completados de master. El documento final debe ser autosuficiente: puede registrar la recuperación como dato histórico, pero no depender de enlaces a commits o ramas provisionales que se retirarán al cierre. Mantener los pendientes de ejecución y revisión humana; el presente procedimiento no es el futuro proceso de revisión humana, que sigue por desarrollar tras el cotejo.

## Primer ejercicio de recuperación

Lote 025 (checkpoint independiente verificado durante el trabajo): se recuperaron 205 blobs de fuentes, 103 rutas y cuatro fichas que contenían 19 contratos; sus hashes se comprobaban localmente y la rama provisional se confirmó remotamente antes de continuar. No se contabiliza el checkpoint. La reanudación conserva L025-T, pues no estaban accesibles los tarballs de man-pages. El [manifiesto del lote](lote-025.json) registra el alcance efectivamente integrado y los pendientes. Su publicación definitiva se verificó en el corte a089971b36c0a769abd4c60733245d9e05a31062; el árbol del candidato auditado coincide con el integrado. La rama de recuperación ya no es necesaria.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
