#include <iostream>
#include <fstream>
#include <vector>
#include <chrono>
#include <string>

#include "algorithms/naive.cpp"
#include "algorithms/strassen.cpp"

using namespace std;
using namespace std::chrono;

vector<vector<int>> cargar_matriz(string ruta) {
    ifstream archivo(ruta);
    int n;
    if (!(archivo >> n)){
        cout << "Error: No se pudo abrir o leer el archivo  :C " << ruta << endl;
        return {}; 
    }

    vector<vector<int>> matriz(n, vector<int>(n));
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            archivo >> matriz[i][j];
        }
    }
    archivo.close();
    return matriz;
}

int main() {
    string dimensiones[] = {"16", "256", "512", "1024"};
    string muestras[] = {"a", "b", "c"};

    ofstream resultados("data/measurements/matrix_multiplication/resultados_matrices.csv");
    resultados << "Algoritmo,N,Muestra,Tiempo_Microsegundos\n";


    for (string n_str : dimensiones) {
        for (string m : muestras) {
            
            string fileA = "data/matrix_input/" + n_str + "_densa_D0_" + m + "_1.txt";
            string fileB = "data/matrix_input/" + n_str + "_densa_D0_" + m + "_2.txt";  

            vector<vector<int>> A = cargar_matriz(fileA);
            vector<vector<int>> B = cargar_matriz(fileB);

            if (!A.empty() && !B.empty()) {
                // medicion naive
                auto start_n = high_resolution_clock::now();
                vector<vector<int>> res_n = multiply_naive(A, B);
                auto stop_n = high_resolution_clock::now();
                auto dur_n = duration_cast<microseconds>(stop_n - start_n);
                
                resultados << "Naive," << n_str << "," << m << "," << dur_n.count() << "\n";
                cout << "Procesado Naive: N=" << n_str << " Muestra=" << m << endl;

                // medicion strassen
                auto start_s = high_resolution_clock::now();
                vector<vector<int>> res_s = strassen(A, B); 
                auto stop_s = high_resolution_clock::now();
                auto dur_s = duration_cast<microseconds>(stop_s - start_s);
                
                resultados << "Strassen," << n_str << "," << m << "," << dur_s.count() << "\n";
            }
        }
    }

    resultados.close();
    cout << "¡Listo! Resultados de matrices guardados." << endl;
    return 0;
}