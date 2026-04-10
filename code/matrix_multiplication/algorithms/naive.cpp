/**
 * INF-221 - TAREA 1 (2026-1)
 * Nombre: Verónica Torres | Rol: 202373503-5
 * FUENTE: https://heycoach.in/blog/naive-approach-to-matrix-multiplication 
 * - El codigo fue adaptado de Python a C++!!
 */

#include <vector>

using namespace std;

vector<vector<int>> multiply_naive(const vector<vector<int>>& A, const vector<vector<int>>& B) {
    int m = A.size();
    int n = A[0].size();
    int p = B[0].size();
    
    vector<vector<int>> C(m, vector<int>(p, 0));
    
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < p; j++) {
            for (int k = 0; k < n; k++) {
                C[i][j] += A[i][k] * B[k][j];
            }
        }
    }
    return C;
}