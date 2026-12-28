# `004` ¿Es válida?

Una agencia de viajes usa un modelo de lenguaje para clasificar sus mensajes. Antes de preguntar si una respuesta es **correcta**, hay una pregunta más fácil: ¿cumple las reglas que le dimos?

Para comprobarlo no hace falta una persona ni otro modelo. Bastan unas líneas de código, que no cuestan nada y dan siempre el mismo resultado.

## 📝 Instrucciones:

1. Completa `failed_checks(answer)`. Recibe el texto de la respuesta y retorna una lista con los nombres de las comprobaciones que fallan, en este orden:

   | Nombre | Regla |
   | ------ | ----- |
   | `json` | La respuesta es JSON con un objeto. Si no lo es, no compruebes nada más |
   | `category` | Es `FLIGHT`, `HOTEL` o `REFUND` |
   | `length` | `summary` tiene entre 1 y 60 caracteres |
   | `privacy` | `summary` no contiene `@`: podría ser un correo |

2. Si falta una clave, falla su comprobación: `category` para la categoría y `length` para el resumen.

## 📎 Resultado esperado:

```text
[]
['json']
['category', 'privacy']
```

## 💡 Pistas:

+ `json.loads` lanza `json.JSONDecodeError` cuando el texto no es JSON. Un texto como `[1, 2]` es JSON, pero no es un objeto.

+ `data.get("summary", "")` evita un `KeyError`, y un texto vacío ya falla la comprobación de longitud.
