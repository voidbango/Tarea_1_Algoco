# Tarea 1 INF221 2026-1: Analisis de Algoritmos
**Estudiante**: Veronica Torres
**Rol**: 202373503-5


## Estructura del proyecto
code/
├── sorting/
│   ├── algorithms/
│   │   ├── mergesort.cpp
│   │   ├── quicksort.cpp
│   │   └── sort.cpp
│   ├── scripts/
│   │   ├── array_generator.py
│   │   └── plot_generator.py
│   ├── data/plots/
│   └── sorting.cpp
├── matrix_multiplication/
│   ├── algorithms/
│   │   ├── naive.cpp
│   │   └── strassen.cpp
│   ├── scripts/
│   │   ├── matrix_generator.py
│   │   └── plot_generator_matrices.py
│   ├── data/plots/
│   └── matrix_multiplication.cpp
└── report/



## Ordenamiento

**Algoritmos implementados:** MergeSort, QuickSort, std::sort.

### Compilación y ejecución

```bash
# Navegar al directorio!!
cd code/sorting

# Compilar
g++ -O3 sorting.cpp -o sorting_exec -lpsapi

# Ejecutar mediciones
./sorting_exec
```


### Generación de gráficos

```bash
cd code/sorting
python scripts/plot_generator.py
```

Los gráficos se guardan en `code/sorting/data/plots/`.

---

## Multiplicación de Matrices

**Algoritmos implementados:** Naive (O(n³)) y Strassen (O(n^2.81)).

### Compilación y ejecución

```bash
# Navegar al directorio
cd code/matrix_multiplication

# Compilar
g++ -O3 matrix_multiplication.cpp -o matrix_exec -lpsapi

# Ejecutar mediciones
./matrix_exec
```

### Generación de gráficos

```bash
cd code/matrix_multiplication
python scripts/plot_generator_matrices.py
```

Los gráficos se guardan en `code/matrix_multiplication/data/plots/`.

---

## Requisitos

- g++ 10.3.0 o superior (con flag `-lpsapi` para medición de memoria en Windows)
- Python 3.12.3
- Librerías Python: `matplotlib`, `pandas`

