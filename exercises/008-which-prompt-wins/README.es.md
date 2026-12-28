# `008` ¿Qué prompt gana?

Cambiaste una frase del prompt y ahora acierta 8 de 10 en lugar de 7. ¿Lo publicas?

No es tan fácil. El prompt nuevo puede arreglar tres casos y **estropear** dos que funcionaban. Y no todos importan igual: si te equivocas con una persona que está en el aeropuerto sin vuelo, un acierto más no lo compensa.

El archivo `comparison.json` tiene los diez casos, con el resultado de cada prompt. Los `critical` son los que no pueden fallar.

## 📝 Instrucciones:

1. Completa `compare(cases)`. Retorna un diccionario:

   | Clave | Valor |
   | ----- | ----- |
   | `v1` y `v2` | Cuántos acertó cada uno |
   | `fixed` | Los `id` de los casos que `v1` falló y `v2` acierta |
   | `broken` | Los `id` de los casos que `v1` acertó y `v2` falla |

2. Completa `decide(cases)`. Retorna `v2` solo si acierta **más** que `v1` y no estropea ningún caso crítico. Si no, retorna `v1`.

3. Haz clic en **Run** y mira el caso que `v2` ha estropeado.

4. En `DECISION`, escribe en dos o tres frases qué prompt usarías, con los números que lo apoyan, y qué harías después.

## 📎 Resultado esperado:

```text
{'v1': 7, 'v2': 8, 'fixed': [3, 6], 'broken': [1]}
v1
```

## 💡 Pistas:

+ Con la misma puntuación, quédate con `v1`. Un cambio que no mejora nada solo añade riesgo.

+ Con diez casos, uno más o uno menos puede ser casualidad. ¿Qué necesitarías para estar más seguro o segura?

+ Prueba otra versión del prompt que cambie **una sola cosa**. Si cambias tres, no sabrás cuál funcionó.
