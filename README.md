# Resolución de ecuaciones diferenciales: Separación de variables y método de Euler

## Descripción del proyecto

Este proyecto consiste en resolver una ecuación diferencial separable utilizando dos métodos diferentes:

- **Método analítico:** separación de variables.
- **Método numérico:** método de Euler.

El objetivo es comparar ambos resultados, comprender cómo funciona cada método e identificar las diferencias entre una solución exacta y una aproximación numérica.

## 1. Planteamiento del problema

Se seleccionó la siguiente ecuación diferencial:

\[
\frac{dy}{dt}=-2y
\]

Con la condición inicial:

\[
y(0)=1
\]

Se trabajará en el intervalo:

\[
t \in [0,1]
\]

Utilizando un paso de:

\[
h=0.2
\]

Esta ecuación representa un fenómeno de decaimiento exponencial, donde una cantidad disminuye progresivamente con el tiempo.

## 2. Solución analítica mediante separación de variables

Partimos de la ecuación:

\[
\frac{dy}{dt}=-2y
\]

Separamos las variables:

\[
\frac{1}{y}dy=-2dt
\]

Integramos ambos lados:

\[
\int \frac{1}{y}dy=\int -2dt
\]

Obtenemos:

\[
\ln|y|=-2t+C
\]

Despejamos la variable:

\[
y=Ce^{-2t}
\]

Aplicamos la condición inicial \(y(0)=1\):

\[
1=Ce^0
\]

Por lo tanto:

\[
C=1
\]

La solución exacta es:

\[
\boxed{y(t)=e^{-2t}}
\]

## 3. Aplicación del método de Euler

Para aproximar la solución utilizamos la fórmula:

\[
y_{n+1}=y_n+h f(t_n,y_n)
\]

Nuestra ecuación tiene la derivada:

\[
f(t,y)=-2y
\]

Sustituyendo el paso \(h=0.2\):

\[
y_{n+1}=y_n+0.2(-2y_n)
\]

Simplificando:

\[
\boxed{y_{n+1}=0.6y_n}
\]

El procedimiento se repite hasta alcanzar el tiempo final \(t=1\).

## 4. Resultados obtenidos

| Tiempo | Solución exacta | Método de Euler |
|---|---:|---:|
| 0.0 | 1.00000 | 1.00000 |
| 0.2 | 0.67032 | 0.60000 |
| 0.4 | 0.44933 | 0.36000 |
| 0.6 | 0.30119 | 0.21600 |
| 0.8 | 0.20190 | 0.12960 |
| 1.0 | 0.13534 | 0.07776 |

## 5. Análisis y comparación

Al comparar los resultados podemos observar que la solución analítica proporciona valores exactos mediante una expresión matemática.

Por otro lado, el método de Euler aproxima la solución mediante pequeños pasos de tiempo.

En este ejercicio, Euler presenta diferencias respecto a la solución exacta debido a los errores de aproximación propios del método numérico.

Esto demuestra que el tamaño del paso influye directamente en la precisión del resultado.

## 6. Conclusión

Este proyecto permitió comprender cómo resolver una ecuación diferencial utilizando dos procedimientos diferentes.

La separación de variables permite obtener una solución exacta cuando la ecuación es separable, mientras que el método de Euler permite aproximar soluciones mediante cálculos sucesivos.

Ambos métodos son herramientas importantes para estudiar fenómenos que cambian con el tiempo y comprender el comportamiento de diferentes sistemas matemáticos.

## 7. Tecnologías utilizadas

- Python 3
- Biblioteca estándar `math`
- Visual Studio Code
- Git
- GitHub

## 8. Cómo ejecutar el proyecto

1. Descargar o clonar este repositorio.
2. Abrir la carpeta del proyecto en Visual Studio Code.
3. Abrir una terminal.
4. Ejecutar:

```bash
python main.py
```

No se requiere instalar bibliotecas externas.

## Autor

Proyecto académico de ecuaciones diferenciales.
