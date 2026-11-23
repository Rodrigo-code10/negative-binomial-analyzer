# Negative Binomial Analyzer

## Descripción

Aplicación para analizar y visualizar la distribución binomial negativa. Permite calcular probabilidades, graficar distribuciones y obtener estadísticas descriptivas dado un número de éxitos *r* y una probabilidad de éxito *p*.

## Características

- Cálculo de probabilidades P(X = k), P(X ≤ k) y P(X ≥ k)
- Gráfica interactiva de la función de masa de probabilidad (PMF)
- Gráfica de la función de distribución acumulada (CDF)
- Estadísticas: media, varianza y desviación estándar
- Entrada de parámetros *r* y *p* con validación
- Exportación de resultados

## Requisitos e instalación

**Requisitos**

- Python 3.8+
- pip

**Instalación**

```bash
# Clona el repositorio
git clone https://github.com/Rodrigo-code10/negative-binomial-analyzer.git
cd negative-binomial-analyzer
```

## Uso

```bash
python main.py
```

1. Ingresa el número de éxitos *r* (entero positivo).
2. Ingresa la probabilidad de éxito *p* (valor entre 0 y 1).
3. Ingresa el valor de *k* para calcular probabilidades puntuales.
4. La aplicación mostrará la PMF, la CDF y las estadísticas de la distribución.

## Estructura del proyecto

```
negative-binomial-analyzer/
├── src/
│   ├── distribution.py   # Lógica de la distribución binomial negativa
│   ├── statistics.py     # Cálculo de estadísticas descriptivas
│   └── plotter.py        # Generación de gráficas
├── tests/
│   └── test_distribution.py
├── docs/
├── main.py               # Punto de entrada
├── requirements.txt
└── README.md
```

## Fundamento matemático

La distribución binomial negativa modela el número de fracasos *k* antes de obtener *r* éxitos, con probabilidad de éxito *p* constante en cada ensayo.

**Función de masa de probabilidad:**

$$P(X = k) = \binom{k + r - 1}{k} p^r (1-p)^k$$

**Estadísticas:**

| Estadístico | Fórmula |
| --- | --- |
| Media | r(1-p) / p |
| Varianza | r(1-p) / p² |
| Desviación estándar | √(r(1-p) / p²) |
| Asimetría (α₃) | (2-p) / √(r(1-p)) |
| Curtosis (α₄) | 3 + p² / (r(1-p)) + 6/r |
