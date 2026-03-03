# Solucionador de Ecuaciones - Sistema Matemático Completo

Sistema interactivo para resolver ecuaciones, calcular derivadas/integrales/límites, trabajar con trigonometría, números complejos, matrices y realizar conversiones matemáticas.

---

## INICIO RÁPIDO

```bash
cd equation_solver
python main.py
```

Comandos principales:
```
ecuación        → Resolver ecuaciones (escribe directamente)
calculo         → Derivadas, integrales, límites
trigonometria   → Calculadora, identidades, hiperbólicas
funciones       → Análisis de funciones
complejos       → Números complejos
matrices        → Sistemas y operaciones matriciales
sistemas        → Sistemas de ecuaciones
convertir       → Conversiones matemáticas
ejemplos        → Ver ejemplos
ayuda           → Mostrar ayuda
salir           → Salir
```

---

## INSTALACIÓN

```bash
pip install -r requirements.txt
```

Dependencias: sympy, numpy, matplotlib, rich, pytest, pyyaml

---

## NOTACIÓN MATEMÁTICA

### Reglas obligatorias

**Multiplicación:**
```
✅ 2*x        ❌ 2x
✅ 3*x*y      ❌ 3xy
```

**Potencias:**
```
✅ x^2  o  x**2
❌ x²
```

**Fracciones:**
```
✅ (x+1)/(x-1)
❌ x+1/x-1
```

### Funciones disponibles

**Trigonométricas:**
```
sin(x), cos(x), tan(x), cot(x), sec(x), csc(x)
asin(x), acos(x), atan(x)  → Inversas
```

**Hiperbólicas:**
```
sinh(x), cosh(x), tanh(x), coth(x), sech(x), csch(x)
asinh(x), acosh(x), atanh(x)  → Inversas
```

**Otras:**
```
exp(x)      → e^x
log(x)      → Logaritmo base 10
ln(x)       → Logaritmo natural
sqrt(x)     → Raíz cuadrada
abs(x)      → Valor absoluto
pi, e       → Constantes
```

---

## MÓDULOS

### 1. ECUACIONES

Escribe directamente la ecuación. El sistema detecta el tipo automáticamente.

**Tipos soportados:**
- **Lineales:** `2*x + 3 = 0`
- **Cuadráticas:** `x^2 - 5*x + 6 = 0`
- **Cúbicas:** `x^3 - 6*x^2 + 11*x - 6 = 0`
- **Polinomiales:** `x^4 - 5*x^2 + 4 = 0`
- **Exponenciales:** `2^x = 8`
- **Logarítmicas:** `log(x) = 2`
- **Trigonométricas:** `sin(x) = 0.5`
- **Racionales:** `(x-2)/(x+3) = 0`
- **No lineales:** `x*sin(x) = 1`

**Ejemplos:**
```
> x^2 - 5*x + 6 = 0
📊 Tipo: quadratic
Discriminante: 1
✅ x = 2, x = 3

> sin(x) = 0.5
📊 Tipo: trigonometric
✅ x ≈ 0.524 rad (30°)

> 2^x = 8
📊 Tipo: exponential
✅ x = 3
```

### 2. NÚMEROS COMPLEJOS

```
> complejos
```

**Operaciones:**
- **sumar:** Suma de complejos
- **restar:** Resta de complejos
- **multiplicar:** Multiplicación de complejos
- **dividir:** División de complejos
- **conjugado:** Conjugado de un número
- **modulo:** Módulo y argumento
- **a-polar:** Rectangular → Polar
- **a-rectangular:** Polar → Rectangular
- **potencia:** Potencias de complejos
- **raices:** Raíces n-ésimas
- **resolver:** Resolver ecuaciones con soluciones complejas

**Formato:** `3+4i` o `3+4j`

**Ejemplos:**
```
> sumar
z₁: 3+4i
z₂: 2-i
✅ 5+3i

> resolver
Ecuación: x^2 + 1 = 0
✅ x = i, x = -i
📊 Gráfica en plano complejo
```

**Detección automática:** Si escribes una ecuación con discriminante negativo, el sistema automáticamente usa el solver complejo.

### 3. CÁLCULO

```
> calculo
```

#### Derivadas
```
> derivada
Función: x^3 - 2*x^2 + 5*x
Variable: x
Orden: 1

✅ f'(x) = 3x² - 4x + 5
📊 Gráfica: derivada_grafica.png
```

**Funciones soportadas:** Polinomios, trigonométricas, exponenciales, logarítmicas, compuestas

#### Integrales

**Indefinidas:**
```
> integral
Tipo: indefinida
Función: x^2

✅ ∫ x² dx = x³/3 + C
📊 Gráfica: integral_indefinida_grafica.png
```

**Definidas:**
```
Tipo: definida
Función: x^2
Límite inferior: 0
Límite superior: 2

✅ ∫[0→2] x² dx = 8/3 ≈ 2.667
📊 Gráfica con área sombreada
```

#### Límites
```
> limite
Función: sin(x)/x
Punto: 0
Tipo: bilateral

✅ lim(x→0) sin(x)/x = 1
📊 Gráfica: limite_grafica.png
```

**Tipos:** bilateral, derecha, izquierda, infinito

### 4. TRIGONOMETRÍA

```
> trigonometria
```

**Opciones:**
- **calcular:** Calculadora trigonométrica
- **inversas:** Funciones inversas (arcsin, arccos, arctan...)
- **hiperbolica:** Funciones hiperbólicas (sinh, cosh, tanh...)
- **inv-hiper:** Hiperbólicas inversas (asinh, acosh, atanh...)
- **identidad:** Verificar identidades
- **simplificar:** Simplificar expresiones
- **tabla:** Tabla de valores notables
- **identidades:** Ver lista completa (150+)
- **id-hiper:** Identidades hiperbólicas

**Ejemplos:**
```
> calcular
Función: sin
Ángulo: 30
Unidad: degrees
✅ sin(30°) = 1/2 = 0.5

> identidad
Izquierda: sin(x)**2 + cos(x)**2
Derecha: 1
✅ IDENTIDAD VERDADERA

> hiperbolica
Función: sinh
Valor: 1
✅ sinh(1) = 1.175201
```

### 5. FUNCIONES

```
> funciones
```

**Tipos de funciones:**
- **lineal:** Análisis de f(x) = mx + b
- **cuadratica:** Vértice, raíces, concavidad
- **cubica:** Puntos críticos, inflexión
- **exponencial:** Análisis exponencial
- **logaritmica:** Análisis logarítmico
- **racional:** Asíntotas, discontinuidades
- **personalizada:** Cualquier función

**Operaciones especiales:**
- **ecuacion-exp:** Resolver ecuaciones exponenciales
- **ecuacion-log:** Resolver ecuaciones logarítmicas

**Ejemplos:**
```
> cuadratica
f(x): x^2 - 4*x + 3
✅ Vértice: (2, -1)
✅ Raíces: x=1, x=3
📊 Gráfica generada

> logaritmica
Base: e
Argumento: 10
✅ ln(10) ≈ 2.303
```

### 6. MATRICES

```
> matrices
```

#### Sistemas de Ecuaciones
```
> sistema

Método 1 - Ecuaciones:
Ecuación 1: 2*x + 3*y = 8
Ecuación 2: 4*x - y = 5

Método 2 - Matriz:
Matriz A: 2 3; 4 -1
Vector b: 8 5

✅ x = 1.857
✅ y = 1.429
```

**Formatos aceptados:**
- Matriz: `2 3; 4 -1` o `2 3 / 4 -1` o `[[2,3],[4,-1]]`
- Vector: `8 5` o `[8, 5]`

#### Operaciones
```
> operaciones

Opciones:
• determinante  - Calcular det(A)
• inversa       - Calcular A⁻¹
• multiplicar   - Calcular A × B
```

### 7. SISTEMAS

```
> sistemas
```

**Tipos:**
- **2x2-lineal:** Sistema lineal 2×2
- **3x3-lineal:** Sistema lineal 3×3
- **2x2-nolineal:** Sistema no lineal 2×2
- **trigonometrico:** Sistema trigonométrico
- **2-funciones:** Análisis comparativo de 2 funciones
- **3-funciones:** Análisis comparativo de 3 funciones
- **grafico:** Análisis gráfico

**Ejemplos:**
```
> 2x2-lineal
Ecuación 1: 2*x + 3*y = 7
Ecuación 2: x - y = 1
✅ x = 2.8, y = 0.4

> 2x2-nolineal
Ecuación 1: x^2 + y^2 = 25
Ecuación 2: x + y = 7
✅ Múltiples soluciones

> trigonometrico
Ecuación 1: sin(x) + cos(y) = 1
Ecuación 2: sin(x) - cos(y) = 0
✅ Soluciones periódicas
📊 Gráfica trigonométrica
```

### 8. CONVERSOR

```
> convertir
```

**Opciones:**
- **fraccion:** Fracción ↔ Decimal
- **radianes:** Radianes ↔ Grados
- **expresion:** Simplificar expresiones

**Ejemplos:**
```
> fraccion
Fracción: 22/7
✅ 3.1428571429

> radianes
Radianes: pi/2
✅ 90.00°

> expresion
Expresión: sqrt(2) + sqrt(8)
✅ 3√2 ≈ 4.242641
```

---

## GRÁFICAS

Las gráficas se guardan automáticamente en `output/graphs/`

**Ver gráficas en Termux:**
```bash
termux-open output/graphs/ecuacion_*.png
termux-open output/graphs/derivada_grafica.png
```

**Listar gráficas:**
```bash
ls -lh output/graphs/
```

**Configurar método de apertura:**

Edita `config.yaml`:
```yaml
output:
  plot_open_method: auto  # auto, termux, browser, ask
```

Opciones:
- `auto`: Detecta Termux automáticamente
- `termux`: Usa termux-open siempre
- `browser`: Usa navegador web
- `ask`: Pregunta cada vez

---

## CONFIGURACIÓN

Edita `config.yaml` para personalizar:

**Gráficas:**
```yaml
plotting:
  figsize: {width: 10, height: 6}
  num_points: 1000
  dpi: 100
```

**Cálculo:**
```yaml
calculation:
  precision: 10
  tolerance: 1e-10
```

**Interfaz:**
```yaml
interface:
  language: es
  theme: cyan
  show_banner: true
```

**Salida:**
```yaml
output:
  show_steps: true
  auto_plot: true
  plot_open_method: auto
```

---

## ESTRUCTURA DEL PROYECTO

```
equation_solver/
├── main.py                    # Punto de entrada
├── config.yaml                # Configuración
├── requirements.txt           # Dependencias
├── output/                    # Salidas
│   └── graphs/               # Gráficas generadas
├── tests/                     # Tests
│   ├── unit/                 # Tests unitarios (43)
│   ├── integration/          # Tests integración (6)
│   └── manual/               # Tests manuales
├── interface/                 # Interfaz CLI
├── solvers/                   # Solucionadores de ecuaciones
├── calculus/                  # Cálculo diferencial/integral
├── trigonometry/              # Trigonometría
├── functions/                 # Funciones exponenciales/logarítmicas
├── complex/                   # Números complejos
├── systems/                   # Sistemas de ecuaciones
├── matrix/                    # Operaciones matriciales
├── utils/                     # Utilidades
├── parser/                    # Parseo de expresiones
├── steps/                     # Formateo de pasos
└── graphs/                    # Generación de gráficas
```

---

## TESTING

**Ejecutar todos los tests:**
```bash
pytest
```

**Solo unitarios:**
```bash
pytest -m unit
```

**Solo integración:**
```bash
pytest -m integration
```

**Con coverage:**
```bash
pytest --cov=. --cov-report=html
termux-open htmlcov/index.html
```

---

## CARACTERÍSTICAS TÉCNICAS

**Módulos:** 8 principales
- Ecuaciones (9 tipos)
- Números Complejos
- Cálculo (derivadas, integrales, límites)
- Trigonometría (básica + avanzada + hiperbólica)
- Funciones (análisis completo)
- Matrices (sistemas + operaciones)
- Sistemas de ecuaciones
- Conversor

**Implementación:**
- 46 archivos Python
- 43 tests unitarios + 6 integración
- Coverage: 70%+
- Type hints en módulos principales
- Sistema de logging centralizado
- Configuración YAML
- 150+ identidades trigonométricas

**Solvers:**
- Linear, Quadratic, Cubic, Polynomial
- Exponential, Logarithmic
- Trigonometric, Rational
- Nonlinear, Complex
- System (2x2, 3x3, nonlinear, trigonometric)

---

## SOLUCIÓN DE PROBLEMAS

**Error: "No reconozco el comando"**
- Causa: Falta `*` para multiplicar
- Solución: Escribir `2*x` en lugar de `2x`

**Error: "Matrix size mismatch"**
- Causa: Dimensiones incorrectas en vector b
- Solución: Verificar que b tenga el mismo número de elementos que ecuaciones

**Error: "Sympify failed"**
- Causa: Sintaxis incorrecta
- Solución: Revisar notación matemática

**Error: División por cero**
- El sistema automáticamente indica restricciones en ecuaciones racionales

---

## EJEMPLOS RÁPIDOS

**Ecuación cuadrática:**
```
> x^2 - 5*x + 6
✅ x = 2, x = 3
```

**Derivada:**
```
> calculo > derivada
Función: sin(x)*cos(x)
✅ f'(x) = cos²(x) - sin²(x)
```

**Integral definida:**
```
> calculo > integral > definida
Función: x^2, Límites: [0→2]
✅ 8/3 ≈ 2.667
```

**Límite:**
```
> calculo > limite
Función: sin(x)/x, Punto: 0
✅ lim = 1
```

**Número complejo:**
```
> complejos > multiplicar
z₁: 1+i, z₂: 1-i
✅ 2
```

**Sistema de ecuaciones:**
```
> matrices > sistema
A: 2 3; 4 -1, b: 8 5
✅ x = 1.857, y = 1.429
```

---

## AYUDA

Dentro del programa:
```
> ayuda          # Ayuda completa
> ejemplos       # Ver ejemplos
> h              # Atajo de ayuda
```

Atajos disponibles:
```
h        → ayuda
ej       → ejemplos
q        → salir
calc     → calculo
trig     → trigonometria
conv     → convertir
```

---

## INFORMACIÓN

**Versión:** 2.2
**Licencia:** Uso educativo
**Año:** 2025

Características principales:
- ✅ 9 tipos de ecuaciones
- ✅ Números complejos completos
- ✅ Derivadas de cualquier orden
- ✅ Integrales indefinidas y definidas
- ✅ Límites (bilateral, laterales, infinito)
- ✅ Trigonometría completa (150+ identidades)
- ✅ Funciones hiperbólicas
- ✅ Análisis de funciones
- ✅ Matrices y sistemas
- ✅ Gráficas automáticas
- ✅ Solución paso a paso
