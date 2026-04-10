import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os


sns.set_theme(style="whitegrid", context="talk")

# paleta de colores
PALETA_ALGORITMOS = {
    'MergeSort': '#4C72B0',
    'QuickSort': '#DD8452',
    'STL_Sort': '#55A868'  
}

# 1. Tiempo vs Tamaño 
def grafico_tiempo_vs_n(df, carpeta_plots):
    df_d7 = df[df['Dominio'] == 'D7']
    df_mean = df_d7.groupby(['Algoritmo', 'N'])['Tiempo_Microsegundos'].mean().reset_index()

    plt.figure(figsize=(10, 6))

    sns.lineplot(
        data=df_mean,
        x='N',
        y='Tiempo_Microsegundos',
        hue='Algoritmo',
        palette=PALETA_ALGORITMOS,
        marker='o'
    )

    plt.xscale('log')
    plt.yscale('log')

    plt.title('Tiempo vs Tamaño del Input (D7)', fontweight='bold')
    plt.xlabel('Tamaño del arreglo (N)')
    plt.ylabel('Tiempo (µs)')

    plt.grid(True, linestyle='--', alpha=0.3)
    plt.tight_layout()

    plt.savefig(os.path.join(carpeta_plots, "grafico_tiempo_vs_n.png"), dpi=300)
    plt.close()


# 2. gráfico de comparación con Teoría 
def grafico_teoria(df, carpeta_plots):
    df_d7 = df[df['Dominio'] == 'D7']
    df_mean = df_d7.groupby(['Algoritmo', 'N'])['Tiempo_Microsegundos'].mean().reset_index()

    plt.figure(figsize=(12, 8))

    sns.lineplot(
        data=df_mean,
        x='N',
        y='Tiempo_Microsegundos',
        hue='Algoritmo',
        marker='o',
        linewidth=3,
        palette=PALETA_ALGORITMOS,
        zorder=3
    )


    n_range = np.geomspace(df_mean['N'].min(), df_mean['N'].max(), 200)

    #  O(n log n) 
    df_ms = df_mean[(df_mean['Algoritmo'] == 'MergeSort') & (df_mean['N'] >= 1000)]
    if not df_ms.empty:
        n_ref = df_ms['N'].iloc[-1]
        t_ref = df_ms['Tiempo_Microsegundos'].iloc[-1]
        escala_nlogn = t_ref / (n_ref * np.log2(n_ref))
        ref_nlogn = escala_nlogn * n_range * np.log2(n_range)
        plt.plot(n_range, ref_nlogn, '--', color='gray', label='Teórico O(n log n)', zorder=2)

    #  O(n²) 
    df_qs = df_mean[(df_mean['Algoritmo'] == 'QuickSort') & (df_mean['N'] >= 1000)]
    if not df_qs.empty:
        n_ref_qs = df_qs['N'].iloc[-1]
        t_ref_qs = df_qs['Tiempo_Microsegundos'].iloc[-1]
        escala_n2 = t_ref_qs / (n_ref_qs**2)
        ref_n2 = escala_n2 * (n_range**2)
        plt.plot(n_range, ref_n2, ':', color='red', label='O(n²)', zorder=2)

    plt.xscale('log')
    plt.yscale('log')

    plt.title('Rendimiento vs Complejidad Teórica (D7)', fontweight='bold')
    plt.xlabel('N')
    plt.ylabel('Tiempo (µs)')

    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.3)

    plt.tight_layout()
    plt.savefig(os.path.join(carpeta_plots, "grafico_teoria.png"), dpi=300)
    plt.close()


# 3. grafico de consumo RAM
def grafico_memoria(df, carpeta_plots):
    if 'peak_kib' not in df.columns:
        return

    df_d7 = df[df['Dominio'] == 'D7']
    df_mem = df_d7.groupby(['Algoritmo', 'N'])['peak_kib'].mean().reset_index()

    plt.figure(figsize=(10, 6))

    desfases = {'MergeSort': 1.0, 'QuickSort': 1.15, 'STL_Sort': 1.30}
    marcadores = {'MergeSort': 's', 'QuickSort': 'o', 'STL_Sort': '^'}
    estilos = {'MergeSort': '-', 'QuickSort': '--', 'STL_Sort': ':'}

    for algo in df_mem['Algoritmo'].unique():
        data_algo = df_mem[df_mem['Algoritmo'] == algo]
        if not data_algo.empty:
            plt.plot(
                data_algo['N'] * desfases.get(algo, 1.0), 
                data_algo['peak_kib'], 
                color=PALETA_ALGORITMOS.get(algo), 
                marker=marcadores.get(algo, 'x'), 
                markersize=8, 
                linewidth=3, 
                linestyle=estilos.get(algo, '-'),
                label=algo
            )

    plt.xscale('log')

    plt.title('Consumo de Memoria RAM (D7)', fontweight='bold')
    plt.xlabel('N')
    plt.ylabel('Memoria Peak (KiB)')

    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.3)

    plt.tight_layout()
    plt.savefig(os.path.join(carpeta_plots, "grafico_memoria.png"), dpi=300)
    plt.close()


# 4. grafico por Tipo de Entrada
def grafico_tipo_input(df, carpeta_plots):
    df_d7 = df[df['Dominio'] == 'D7']
    df_mean = df_d7.groupby(['Algoritmo', 'N', 'Tipo']).mean(numeric_only=True).reset_index()

    tipos_ordenados = ['aleatorio', 'ascendente', 'descendente']
    tipos_presentes = [t for t in tipos_ordenados if t in df_mean['Tipo'].unique()]

    fig, axes = plt.subplots(1, len(tipos_presentes), figsize=(18, 5), sharey=True)

    if len(tipos_presentes) == 1: axes = [axes]

    for ax, tipo in zip(axes, tipos_presentes):
        data_tipo = df_mean[df_mean['Tipo'] == tipo]

        sns.lineplot(
            data=data_tipo,
            x='N',
            y='Tiempo_Microsegundos',
            hue='Algoritmo',
            palette=PALETA_ALGORITMOS,
            marker='o',
            ax=ax
        )

        ax.set_xscale('log')
        ax.set_yscale('log')
        ax.set_title(f'Tipo: {tipo}')
        ax.set_xlabel('N')
        ax.grid(True, linestyle='--', alpha=0.3)
        ax.get_legend().remove() 

    axes[0].set_ylabel('Tiempo (µs)')


    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc='lower center', bbox_to_anchor=(0.5, -0.05), ncol=3)

    plt.suptitle('Tiempo vs Tamaño según Tipo de Entrada (D7)', fontweight='bold')

    plt.tight_layout(rect=[0, 0.08, 1, 0.92]) 
    plt.savefig(os.path.join(carpeta_plots, "grafico_tipo_input.png"), dpi=300)
    plt.close()



def main():
    ruta_csv = r"C:\Users\verónica\Downloads\template-tarea-1\code\sorting\data\measurements\resultados_sorting.csv"
    carpeta_plots = r"C:\Users\verónica\Downloads\template-tarea-1\code\sorting\data\plots"

    os.makedirs(carpeta_plots, exist_ok=True)

    if not os.path.exists(ruta_csv):
        print(" CSV no encontrado en la ruta :(  ).")
        return

    df = pd.read_csv(ruta_csv)
    df['Tiempo_Microsegundos'] = df['Tiempo_Microsegundos'].apply(lambda x: 1 if x <= 0 else x)

    # llamados
    grafico_tiempo_vs_n(df, carpeta_plots)
    grafico_teoria(df, carpeta_plots)
    grafico_memoria(df, carpeta_plots)
    grafico_tipo_input(df, carpeta_plots)

    print(f"los 4 gráficos se guardaron en: {carpeta_plots}")


if __name__ == "__main__":
    main()