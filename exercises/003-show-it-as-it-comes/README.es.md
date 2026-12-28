# `003` Muéstralo según llega

Si esperas la respuesta completa para mostrarla, se pierde toda la ventaja del streaming. Pero al final también necesitas el texto completo, para guardarlo o comprobarlo.

Y cuidado: los últimos trozos de un stream real pueden ser `None`, porque traen otra información, no texto.

## 📝 Instrucciones:

1. Completa `show(stream)`. Imprime cada trozo en cuanto llega, todos en la misma línea.

2. Ignora los trozos que sean `None`.

3. Al terminar, imprime un salto de línea y retorna el texto completo.

## 📎 Resultado esperado:

```text
The train leaves at nine.
25 characters
```

## 💡 Pistas:

+ `print` tiene dos parámetros que necesitas aquí: `end` cambia el salto de línea y `flush=True` muestra el texto al momento.

+ Sin `flush`, Python puede guardarse los trozos y mostrarlos todos juntos al final. Es justo lo que quieres evitar.
