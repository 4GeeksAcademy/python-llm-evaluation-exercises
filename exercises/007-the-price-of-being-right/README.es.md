# `007` El precio de acertar

Dos modelos hicieron el mismo trabajo. El primero cuesta menos por llamada. Pero, cuando una respuesta está mal, una persona tiene que repetir el trabajo.

Por eso el coste total no basta. El número más útil es lo que cuesta cada respuesta **correcta**.

Pagas por los tokens que envías y por los que escribe el modelo, y los segundos son más caros. Los precios se dan por millón de tokens. Los de este ejercicio son inventados.

## 📝 Instrucciones:

1. Completa `total_cost(calls, prices)`. En cada llamada, multiplica `sent` y `written` por sus precios, `prices["sent"]` y `prices["written"]`, y divide entre un millón.

2. Completa `cost_per_right(calls, prices)`. Divide el coste total de **todas** las llamadas entre el número de respuestas correctas. Las incorrectas también se pagan.

3. Si no hay respuestas correctas, retorna `None`.

## 📎 Resultado esperado:

```text
Total: $0.0028
Per right answer: $0.0014
```

## 💡 Pistas:

+ Python te deja escribir un millón como `1_000_000`.

+ ¿Usas `total_cost` dentro de `cost_per_right`? Si un día cambia la forma de cobrar, solo tendrás que corregir un sitio.
