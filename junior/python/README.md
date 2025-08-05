# Tarea Dev Junior - Ruuf

## 🎯 Objetivo

El objetivo de este ejercicio es poder entender tus habilidades como programador/a, la forma en que planteas un problema, cómo los resuelves y finalmente cómo comunicas tu forma de razonar y resultados.

## 🛠️ Problema

El problema a resolver consiste en encontrar la máxima cantidad de rectángulos de dimensiones "a" y "b" (paneles solares) que caben dentro de un rectángulo de dimensiones "x" e "y" (techo).

## 🚀 Cómo Empezar

### Opción 1: Solución en TypeScript
```bash
cd typescript
npm install
npm start
```

### Opción 2: Solución en Python
```bash
cd python
python3 main.py
```

## ✅ Casos de Prueba

Tu solución debe pasar los siguientes casos de prueba:
- Paneles 1x2 y techo 2x4 ⇒ Caben 4
- Paneles 1x2 y techo 3x5 ⇒ Caben 7
- Paneles 2x2 y techo 1x10 ⇒ Caben 0

---

## 📝 Tu Solución

La solucion se efectuo por capas, para rehusarlas mas adelanta de ser necesario, primero el caso donde uno rellenaba todo el roof sin ninguna rotacion de los paneles.

Luego el caso donde uno rellenaba todo sin rotaciones y luego rotaba para el espacio sobrante (mirabamos si sobraba mas largo o ancho y trabajabamos sobre el espacio mas grande)

Finalmente para desarrollar el problema usamos el punto anterior, primero con paneles inicialmente sin rotar y luego rotados, tras ello retornamos el valor maximo que era lo pedido.

---

## 💰 Bonus (Opcional)

Si completaste alguno de los ejercicios bonus, explica tu solución aquí:

### Bonus Implementado
Implementamos el bonus triangular.(Bonus 1)



### Explicación del Bonus
(no fue necesario modificar nuestras funciones anteriores, agregamos una nueva que hacia uso de ellas simplemente)

Seguimos con el proceso anterior de las capas, como estaba ya todo bien formado, simplemente recorrimos el triangulo desde su base (por su estructura isoceles era el mejor punto donde partir, si hubieramos partido desde lo mas alto si o si hubiera sido peor o igual que el resultado desde la base), segmentandolo en rectangulos (como el calculo de area de una derivada), tras hacer el recorrido retornamos el resultado.



---

## 🤔 Supuestos y Decisiones

Acorte el nombre de las variables, pues la forma en que se veian me estaba confundiendo mas que la complejidad del codigo como tal (en un ambiente real posiblemente las hubiera dejado igual)

Copie todo el repositorio de su github aunque solo desarrolle en la carpeta junior/python, pense en solo copiar esa carpeta, pero queria mantener el historial de actualizaciones del repositorio entero.