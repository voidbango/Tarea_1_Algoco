#include <iostream>
#include <vector>
#include <algorithm> 
#include <chrono>
#include <fstream>
#include <string>
#include <windows.h>
#include <psapi.h>

// algoritmos
#include "algorithms/mergesort.cpp"
#include "algorithms/quicksort.cpp"

using namespace std;
using namespace std::chrono;

// funcion para medir memoria RAM
size_t getPeakRSS() {
    PROCESS_MEMORY_COUNTERS info;
    GetProcessMemoryInfo(GetCurrentProcess(), &info, sizeof(info));
    return (size_t)(info.PeakWorkingSetSize / 1024);
}

// función para generar los casos de prueba
vector<int> generar_datos(int n, string tipo) {
    vector<int> arr(n);
    if (tipo == "aleatorio") {
        for (int i = 0; i < n; i++) arr[i] = rand() % 1000000;
    } else if (tipo == "ascendente") {
        for (int i = 0; i < n; i++) arr[i] = i;
    } else if (tipo == "descendente") {
        for (int i = 0; i < n; i++) arr[i] = n - i;
    }
    return arr;
}

int main() {
    string ruta = "data/measurements/resultados_sorting.csv";
    
    ofstream archivo(ruta);
    if (!archivo.is_open()) {
        cout << "error: No se pudo crear el archivo CSV." << endl;
        return 1;
    }

    archivo << "Algoritmo,N,Tipo,Dominio,Tiempo_Microsegundos,peak_kib\n";

    vector<int> tamanos = {10, 100, 1000, 10000, 100000, 1000000}; 
    vector<string> tipos = {"aleatorio", "ascendente", "descendente"};

    for (int n : tamanos) {
        for (string tipo : tipos) {
            cout << "Ejecutando N=" << n << " [" << tipo << "]..." << endl;
            vector<int> base = generar_datos(n, tipo);

            // 1. MergeSort
            vector<int> m_copy = base;
            auto start = high_resolution_clock::now();
            mergeSort(m_copy, 0, n - 1); 
            auto stop = high_resolution_clock::now();
            archivo << "MergeSort," << n << "," << tipo << ",D7," << duration_cast<microseconds>(stop - start).count() << "," << getPeakRSS() << "\n";

            // 2. QuickSort 
            if (!(n >= 10000 && tipo != "aleatorio")) {
                vector<int> q_copy = base;
                start = high_resolution_clock::now();
                quickSort(q_copy, 0, n - 1); 
                stop = high_resolution_clock::now();
                archivo << "QuickSort," << n << "," << tipo << ",D7," << duration_cast<microseconds>(stop - start).count() << "," << getPeakRSS() << "\n";
            }

            // 3. STL Sort 
            vector<int> s_copy = base;
            start = high_resolution_clock::now();
            std::sort(s_copy.begin(), s_copy.end());
            stop = high_resolution_clock::now();
            archivo << "STL_Sort," << n << "," << tipo << ",D7," << duration_cast<microseconds>(stop - start).count() << "," << getPeakRSS() << "\n";
        }
    }

    archivo.close();
    cout << "Proceso terminado ^^" << endl;
    return 0;
}