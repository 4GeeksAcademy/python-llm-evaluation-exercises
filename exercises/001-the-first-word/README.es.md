# `001` La primera palabra

Dos chatbots tardan lo mismo en responder: un segundo. El primero no muestra nada hasta el final. El segundo empieza a escribir casi al instante. Todo el mundo dice que el segundo es más rápido.

Por eso medimos dos tiempos: cuánto tarda el **primer trozo** y cuánto tarda la **respuesta completa**.

En este LearnPack, los modelos de lenguaje son falsos. Un stream es un generador que da el texto trozo a trozo, con pequeñas esperas.

## 📝 Instrucciones:

1. Completa `measure(stream)`. Retorna un diccionario con tres claves:

   | Clave | Valor |
   | ----- | ----- |
   | `text` | Todos los trozos juntos |
   | `first` | Los segundos hasta el primer trozo |
   | `total` | Los segundos hasta el final |

2. Si el stream no da nada, `first` es `None`.

## 📎 Resultado esperado:

```text
Hello, how are you?
First: 0.3 s
Total: 0.6 s
```

## 💡 Pistas:

+ `time.perf_counter()` es un cronómetro muy preciso. Resta dos de sus valores para obtener los segundos que hay entre ellos.

+ Un generador empieza a trabajar cuando le pides el primer trozo. Pon en marcha el cronómetro antes del bucle.

+ Solo el primer trozo cambia `first`. ¿Cómo sabes que todavía no lo has guardado?
