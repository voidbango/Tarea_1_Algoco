import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

sns.set_theme(style="whitegrid", context="talk")

def graficar_matrices():
    ruta_csv = r"C:\Users\verónica\Downloads\template-tarea-1\code\matrix_multiplication\data\measurements\matrix_multiplication\resultados_matrices.csv"
    carpeta_plots = r"C:\Users\verónica\Downloads\template-tarea-1\code\matrix_multiplication\data\plots"
    
    if not os.path.exists(ruta_csv):
        print(f"archivo no encontrado en: {ruta_csv}")
        return

    os.makedirs(carpeta_plots, exist_ok=True)

    df = pd.read_csv(ruta_csv)

    df['Tiempo_Microsegundos'] = df['Tiempo_Microsegundos'].apply(lambda x: 1 if x <= 0 else x)

    df_mean = df.groupby(['Algoritmo', 'N']).mean(numeric_only=True).reset_index()

    # paleta coloress
    palette = {'Naive': '#E13333', 'Strassen': '#3344E1'} 

    # 1. GRÁFICO DE TIEMPO VS TAMAÑO 
    plt.figure(figsize=(10, 6))
    sns.lineplot(data=df_mean, x='N', y='Tiempo_Microsegundos', hue='Algoritmo', 
                 marker='o', markersize=8, linewidth=2, palette=palette)

    plt.xscale('log', base=2)
    plt.yscale('log')
    plt.title('Escalabilidad Temporal: Naive vs Strassen', fontweight='bold')
    plt.xlabel('Dimensión de la Matriz (N)')
    plt.ylabel('Tiempo (µs)')
    plt.grid(True, which="both", ls="-", alpha=0.2)
    
    plt.savefig(os.path.join(carpeta_plots, "grafico_matrices_tiempo.png"), dpi=300, bbox_inches='tight')
    plt.close()

    #  2. GRÁFICO DE RAZÓN DE TIEMPOS(Strassen/naive)
    plt.figure(figsize=(10, 6))
    naive_times = df_mean[df_mean['Algoritmo'] == 'Naive'].set_index('N')['Tiempo_Microsegundos']
    strassen_times = df_mean[df_mean['Algoritmo'] == 'Strassen'].set_index('N')['Tiempo_Microsegundos']
    
    if not naive_times.empty and not strassen_times.empty:
        speedup = strassen_times / naive_times
        plt.plot(speedup.index, speedup.values, marker='D', color='purple', linewidth=2, label='Strassen / Naive')
        
        plt.axhline(y=1, color='black', linestyle='--', alpha=0.5, label='Punto de Equilibrio')
        plt.xscale('log', base=2)
        plt.title('Factor de Diferencia de Rendimiento', fontweight='bold')
        plt.xlabel('Dimensión de la Matriz (N)')
        plt.ylabel('Razón de Tiempos (x veces)')
        plt.legend()
        plt.savefig(os.path.join(carpeta_plots, "grafico_matrices_speedup.png"), dpi=300, bbox_inches='tight')
        plt.close()

    #  3. GRÁFICO TEORÍA VS EXPERIMENTAL 
    plt.figure(figsize=(10, 6))
    sns.lineplot(data=df_mean, x='N', y='Tiempo_Microsegundos', hue='Algoritmo', 
                 palette=palette, marker='o', alpha=0.8)


    n_range = np.geomspace(df_mean['N'].min(), df_mean['N'].max(), 100)
    # O(n^3) para Naive
    t_ref_n = df_mean[df_mean['Algoritmo'] == 'Naive']['Tiempo_Microsegundos'].iloc[0]
    n_ref_n = df_mean[df_mean['Algoritmo'] == 'Naive']['N'].iloc[0]
    plt.plot(n_range, t_ref_n * (n_range/n_ref_n)**3, '--', color='red', alpha=0.3, label='Teórico O(n³)')
    
    # O(n^2.81) para Strassen
    t_ref_s = df_mean[df_mean['Algoritmo'] == 'Strassen']['Tiempo_Microsegundos'].iloc[0]
    n_ref_s = df_mean[df_mean['Algoritmo'] == 'Strassen']['N'].iloc[0]
    plt.plot(n_range, t_ref_s * (n_range/n_ref_s)**2.81, '--', color='blue', alpha=0.3, label='Teórico O(n².⁸¹)')

    plt.xscale('log', base=2)
    plt.yscale('log')
    plt.title('Rendimiento Empírico vs Complejidad Asintótica', fontweight='bold')
    plt.legend()
    plt.savefig(os.path.join(carpeta_plots, "grafico_matrices_teoria.png"), dpi=300, bbox_inches='tight')
    plt.close()

    print(f"3 gráficos guardados en: {carpeta_plots}")

if __name__ == "__main__":
    graficar_matrices()