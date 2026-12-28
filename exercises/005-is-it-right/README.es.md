# `005` ¿Es correcta?

Una respuesta puede cumplir todas las reglas y estar mal. Si alguien pide que le devuelvan el dinero y el modelo responde `HOTEL`, el formato es perfecto y el mensaje llega a la persona equivocada.

Para saber si es correcta, alguien tiene que escribir antes la respuesta buena. Con la categoría es fácil: es la misma o no lo es. Con un resumen, dos textos buenos pueden ser distintos, así que comprobaremos solo que menciona lo importante.

## 📝 Instrucciones:

1. Completa `score(expected, answer)`. Retorna un diccionario con tres valores, `True` o `False`:

   | Clave | Es `True` cuando |
   | ----- | ---------------- |
   | `category` | Las dos categorías son iguales |
   | `urgent` | Los dos valores son iguales |
   | `summary` | El resumen contiene **todas** las palabras de `must_mention`, en mayúsculas o minúsculas |

## 📎 Resultado esperado:

```text
{'category': True, 'urgent': False, 'summary': True}
```

## 💡 Pistas:

+ `all(...)` es `True` cuando lo son todos sus valores. Puedes darle una comparación por cada palabra.

+ Esta comprobación es sencilla y se equivoca: "no refund" también contiene "refund". Tenlo en cuenta cuando leas tus resultados.
