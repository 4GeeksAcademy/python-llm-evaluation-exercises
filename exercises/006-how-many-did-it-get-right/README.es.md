# `006` ¿Cuántas acertó?

Probar un prompt con un mensaje y decir "funciona" no es una evaluación. Un **golden set** es una lista pequeña de casos con su respuesta correcta, siempre la misma. Con ella puedes decir "acierta 7 de 10", cambiar algo y volver a medir.

La agencia de viajes ha preparado uno en `golden.json`. Las respuestas del modelo están en `results.json`. Están en otro orden y falta una, porque esa llamada falló.

## 📝 Instrucciones:

1. Mira los dos archivos. El `id` te dice qué respuesta corresponde a cada mensaje.

2. Completa `evaluate(golden, results)`. Recibe las dos listas y retorna dos valores: cuántas categorías son correctas y una lista con los `id` de las que no lo son, en el orden del golden set.

3. Un mensaje sin respuesta cuenta como fallo. Si lo dejas fuera, el modelo parece mejor de lo que es.

## 📎 Resultado esperado:

```text
7 of 10
Wrong: [6, 9, 10]
```

## 💡 Pistas:

+ Primero, construye un diccionario que te dé la categoría a partir del `id`. Así no necesitas un bucle dentro de otro.

+ Lee los mensajes 6, 9 y 10. El número te dice cuántos fallaron. Solo leyendo sabrás por qué.
