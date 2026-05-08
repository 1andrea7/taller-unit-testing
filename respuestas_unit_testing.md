# Taller Unit Testing - Respuestas

## Parte 2 - Analisis critico de las pruebas

**¿Las pruebas actuales garantizan que el codigo es correcto?**

No, para nada. Los tests que habian solo verificaban que la funcion no se cayera y que el resultado fuera un numero decimal. Pero nunca verificaban si ese numero era el correcto. O sea podria estar retornando cualquier cosa y los tests igual pasarian.

**¿Que aspectos del comportamiento NO estan siendo validados?**

Varios. Primero, nunca se verifica el valor exacto del promedio. Tampoco se prueban casos como listas con un solo elemento, listas con numeros negativos o listas con muchos valores mezclados. Basicamente solo probaban el caso mas basico y ni siquiera bien.

**¿Que tipo de errores podrian pasar desapercibidos?**

Si alguien cambia la funcion para que siempre retorne un numero fijo como 3.14, los tests no lo detectarian. Tambien si la formula del promedio estuviera mal escrita, tampoco lo detectarian porque nunca comparan con el resultado correcto.

---

## Parte 3 - El lado oscuro de las pruebas

**¿Las pruebas detectaron el error?**

No. Al modificar calcular_promedio para que siempre retorne 3.14, los tres tests siguieron pasando sin ningun problema. Verde total aunque el codigo estaba completamente roto.

**¿Por que siguen pasando?**

Porque el primer test solo verificaba que el resultado fuera un float, y 3.14 si es un float. El segundo test era con lista vacia que igual retornaba None. Y el tercero solo verificaba que no lanzara una excepcion, lo cual tampoco pasaba.

**¿Que debilidad tienen estos tests?**

Que no verifican el valor correcto. Son tests muy superficiales que dan una falsa sensacion de seguridad. Uno podria pensar que todo esta bien porque los tests pasan, pero en realidad el codigo no sirve para nada.

---

## Parte 4 - Mejora de pruebas

Se modifico el archivo test_estadistica.py para que los tests verifiquen el valor exacto del promedio y no solo el tipo. Se agregaron casos para:

- Lista vacia (retorna None)
- Un solo elemento
- Multiples valores normales
- Valores negativos
- Mezcla de positivos y negativos
- Un test especifico que detecta si alguien daña la funcion para retornar siempre el mismo valor

Con estos tests mejorados, si alguien modifica la funcion para retornar 3.14, minimo tres tests fallarian de inmediato.

---

## Parte 5 - Pruebas con mocks

Para probar analizar_texto sin usar internet real se usaron mocks. La idea es reemplazar la llamada a requests.get con una respuesta inventada que nosotros controlamos.

Se crearon tres tests:

**Test 1 - respuesta exitosa:** Se simula que la URL responde bien con un texto de 3 lineas y se verifica que la funcion retorne los valores correctos.

**Test 2 - fallo luego exito:** Se simula que la primera llamada falla pero la segunda funciona. Esto prueba que el sistema de reintentos de la funcion esta funcionando bien.

**Test 3 - fallo total:** Se simula que todas las llamadas fallan y se verifica que la funcion lanza el RuntimeError correcto despues de los 3 intentos.

Lo importante es que ninguno de estos tests hace llamadas reales a internet. Todo es simulado.

---

## Parte 6 - Reflexion sobre cobertura

**¿Que diferencia hay entre cobertura y calidad de pruebas?**

La cobertura mide cuantas lineas del codigo se ejecutaron durante los tests. La calidad mide si esos tests realmente verifican que el codigo hace lo correcto. Son cosas muy diferentes. Puedes tener 100% de cobertura con tests malísimos, como pasaba en este taller donde los tests ejecutaban el codigo pero no verificaban nada util.

**¿Por que 100% coverage no garantiza correccion?**

Porque ejecutar una linea no es lo mismo que verificarla. Si un test llama a la funcion pero no hace ninguna asercion sobre el resultado, esa linea cuenta como cubierta pero nadie esta revisando si el resultado es correcto. La cobertura es util para saber que partes del codigo nunca se prueban, pero no dice nada sobre si lo que se prueba esta bien.

---

## Parte 7 - Reflexion final

**¿Que aprendiste sobre las limitaciones de las pruebas unitarias?**

Que los tests pueden pasar y el codigo puede estar completamente mal. Un test en verde no garantiza nada si el test esta mal disenado. Lo importante no es que los tests pasen sino que las aserciones tengan sentido y verifiquen cosas utiles.

**¿Que significa realmente que los tests pasen?**

Significa que el codigo cumple exactamente lo que el test verifica, nada mas. Si el test verifica cosas superficiales, el codigo solo necesita cumplir esas cosas superficiales para pasar. No significa que el codigo sea correcto.

**¿Como evitarias falsas confianzas en un proyecto real?**

Primero siempre verificar el valor exacto y no solo el tipo. Segundo probar los casos raros como listas vacias o valores negativos porque ahi es donde suelen estar los errores. Tercero usar mocks para no depender de cosas externas como internet. Y lo mas importante, antes de escribir un test pensar en si ese test realmente detectaria un error si alguien dañara el codigo a proposito.
