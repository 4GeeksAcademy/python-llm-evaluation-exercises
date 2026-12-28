# `002` ¿Pregunta larga o respuesta larga?

Dos llamadas al mismo modelo:

| Llamada | Tokens que envías | Tokens que escribe |
| ------- | ----------------- | ------------------ |
| `A` | 4000 | 50 |
| `B` | 50 | 800 |

¿Cuál tarda más? **Antes de seguir**, escribe tu predicción. Si calculas primero, no descubrirás qué creías.

En este ejemplo, el modelo lee 5000 tokens por segundo y escribe 50. Los números reales cambian con cada modelo, pero leer es siempre mucho más rápido que escribir: lee todo a la vez y escribe los tokens uno a uno.

## 📝 Instrucciones:

1. Escribe `A` o `B` en `PREDICTION`. Los tests no comprueban si acertaste.

2. Completa `seconds(sent, written)`. Suma el tiempo que necesita para leer y el que necesita para escribir.

3. Haz clic en **Run** y compara el resultado con tu predicción.

4. En `CONCLUSION`, explica en una frase qué acortarías para tener una respuesta más rápida, y por qué.

## 📎 Resultado esperado:

```text
A: 1.8 s
B: 16.0 s
```

## 💡 Pistas:

+ Si lee 5000 tokens por segundo, ¿cuántos segundos necesita para leer 4000?

+ Una respuesta corta no siempre es mejor. Piensa en quién la va a leer.
