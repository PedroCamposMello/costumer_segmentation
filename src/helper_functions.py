from src.imports import *

def numeric_description(df, r=3, bins=50):
    '''
    Gera um relatório univariado descritivo para um daraframe composto de variáveis numéricas.

    Parâmetros:
        df (pd.DataFrame): Dataframe com as variáveis numéricas.
        r (int): Número de casas decimais para arredondamento.
        bins (int): Número de bins nos gráficos de distribuição.

    Retorna:
        Dataframe com relatório estatístico descritivo e gráficos de distribuição.
    '''

    # Tendência central - média, meadina:
    ct1 = pd.DataFrame( df.apply( np.mean ) ).T
    ct2 = pd.DataFrame( df.apply( np.median ) ).T

    # Disperção - std, min, max, range, skew, kurtosis:
    d1 = pd.DataFrame( df.apply( np.std ) ).T 
    d2 = pd.DataFrame( df.apply( min ) ).T 
    d3 = pd.DataFrame( df.apply( max ) ).T 
    d4 = pd.DataFrame( df.apply( lambda x: x.max() - x.min() ) ).T 
    d5 = pd.DataFrame( df.apply( lambda x: x.skew() ) ).T 
    d6 = pd.DataFrame( df.apply( lambda x: x.kurtosis() ) ).T 

    # Concatenar:
    m = pd.concat( [d2, d3, d4, ct1, ct2, d1, d5, d6] ).T.reset_index()
    m.columns = ['attributes', 'min', 'max', 'range', 'mean', 'median', 'std', 'skew', 'kurtosis']


    # Plotando a distribuição das variáveis numéricas:

    plt.rcParams['figure.figsize'] = [30, 15]
    df.hist( bins=bins );

    return round(m, r)

def silhouette_average_analysis_chart(n_clusters, sil_avgs: list, figsize = (14, 5)):
    '''
    Gera um gráfico relacionando a métrica Silhouette Score com o número de clusters testados.

    Parâmetros:
        n_clusters (ndarray ou list): Lista ou array com o número de clusters testados.
        sil_avgs (list): Lista com o Silhouette Score médio para cada teste com k número de clusters.
        figsize (tuple) - Opcional: Tupla com largura e altara do gráfico a ser gerado.
    '''
    # Garantir que n_clusters seja uma lista
    if not isinstance(n_clusters, list):
        n_clusters = n_clusters.tolist()

    # Conferir se todas as listas são do mesmo tamanho
    if not (len(n_clusters) == len(sil_avgs)):
        raise ValueError("All input lists must have the same length.")
    
    # Gráfico da silhueta média por k
    plt.figure(figsize=(figsize[0], figsize[1]))
    plt.plot(n_clusters, sil_avgs, marker='o')
    plt.title("Average Silhouette Score by Number of Clusters")
    plt.xlabel("Number of Clusters (k)")
    plt.ylabel("Average Silhouette Score")
    plt.xticks(n_clusters)
    plt.grid(True)
    plt.show()

def silhouette_analysis_chart(k: int, sil_avg: float, sil_values: np.ndarray, labels: np.ndarray, figsize=(8, 5)):
    '''
    Gera um gráfico de análise de Silhueta para um único valor de k.

    Parâmetros:
        k (int): Número de clusters.
        sil_avg (float): Silhouette Score médio do modelo.
        sil_values (ndarray): Valores individuais do Silhouette Score de cada ponto.
        labels (ndarray): Rótulos dos clusters atribuídos a cada ponto.
        figsize (tuple) - Opcional: Tamanho do gráfico (largura, altura).
    '''
    fig, ax = plt.subplots(figsize=figsize)

    y_lower = 10
    for i in range(k):
        ith_cluster_sil = sil_values[labels == i]
        ith_cluster_sil.sort()
        size_cluster_i = ith_cluster_sil.shape[0]
        y_upper = y_lower + size_cluster_i

        color = cm.nipy_spectral(float(i) / k)
        ax.fill_betweenx(
            np.arange(y_lower, y_upper),
            0, ith_cluster_sil,
            facecolor=color, edgecolor=color, alpha=0.7
        )
        ax.text(-0.05, y_lower + 0.5 * size_cluster_i, str(i))
        y_lower = y_upper + 10  # espaçamento entre clusters

    ax.axvline(x=sil_avg, color="red", linestyle="--")
    ax.set_title(f"Silhouette Plot for k = {k} | Average Silhouette Score = {round(sil_avg,2)}")
    ax.set_xlabel("Silhouette Coefficient Values")
    ax.set_ylabel("Cluster")
    ax.set_yticks([])
    ax.set_xlim([-0.1, 1])

    plt.tight_layout()
    plt.show()

def silhouette_analysis_charts(n_clusters, sil_avgs: list, sil_values: list, labels_list: list, n_clusters_selection=[], figsize=(14, 5)):
    '''
    Gera um conjunto de gráficos de análise de Silhueta.

    Parâmetros:
        n_clusters (ndarray ou list): Lista ou array com o número de clusters testados.
        sil_avgs (list): Lista com o Silhouette Score médio para cada teste com k número de clusters.
        sil_values (list): Lista de arrays com o Silhouette Score de cada ponto para cada teste com k número de clusters.
        labels_list (list): Lista de arrays com o Label (cluster a qual cada ponto pertence) de cada ponto para cada teste com k número de clusters.
        n_clusters_selection (list) - Opcional: Lista com os k números de clusters que deseja-se que sejam exibidos - Valores precisam estar contidos em n_clusters.
        figsize (tuple) - Opcional: Tupla com largura e altara do gráfico a ser gerado.
    '''
    # Garantir que n_clusters seja uma lista
    if not isinstance(n_clusters, list):
        n_clusters = n_clusters.tolist()

    # Conferir se todas as listas são do mesmo tamanho
    if not (len(n_clusters) == len(sil_avgs) == len(sil_values) == len(labels_list)):
        raise ValueError("All input lists must have the same length.")

    # Seleção de clusters específicos
    if n_clusters_selection:
        # Filtra apenas os índices dos clusters desejados
        indexes = [i for i, k in enumerate(n_clusters) if k in n_clusters_selection]
        if not indexes:
            raise ValueError("No matching cluster numbers found in n_clusters_selection.")
        n_clusters = [n_clusters[i] for i in indexes]
        sil_avgs = [sil_avgs[i] for i in indexes]
        sil_values = [sil_values[i] for i in indexes]
        labels_list = [labels_list[i] for i in indexes]

    # Criação da grade
    n_plots = len(n_clusters)
    n_cols = 2
    n_rows = int(np.ceil(n_plots / n_cols))
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(figsize[0], n_rows * figsize[1]))
    axes = axes.flatten()

    # Geração dos gráficos
    for idx, k in enumerate(n_clusters):
        ax = axes[idx]
        sil_avg = sil_avgs[idx]
        sample_silhouette_values = sil_values[idx]
        labels = labels_list[idx]

        y_lower = 10
        for i in range(k):
            ith_cluster_sil = sample_silhouette_values[labels == i]
            ith_cluster_sil.sort()
            size_cluster_i = ith_cluster_sil.shape[0]
            y_upper = y_lower + size_cluster_i
            color = cm.nipy_spectral(float(i) / k)
            ax.fill_betweenx(
                np.arange(y_lower, y_upper),
                0, ith_cluster_sil,
                facecolor=color, edgecolor=color, alpha=0.7
            )
            ax.text(-0.05, y_lower + 0.5 * size_cluster_i, str(i))
            y_lower = y_upper + 10

        ax.axvline(x=sil_avg, color="red", linestyle="--")
        ax.set_title(f"Silhouette Plot for k = {k}")
        ax.set_xlabel("Silhouette Coefficient Values")
        ax.set_ylabel("Cluster")
        ax.set_yticks([])
        ax.set_xlim([-0.1, 1])

    # Remover eixos extras se sobrar espaço
    for j in range(idx + 1, len(axes)):
        fig.delaxes(axes[j])

    fig.suptitle("Silhouette Analysis for k Values", fontsize=14, fontweight="bold")
    plt.tight_layout(rect=[0, 0, 1, 0.97])
    plt.show()

def cluster_profile(df_customer_data, df_labels):

    df_profile = df_customer_data.copy()
    df_profile = df_profile.merge(df_labels[['customer_id', 'label']], on='customer_id', how='left')

    df_profile = df_profile.groupby('label').agg({'customer_id'              : 'count',
                                                  'avg_ticket'               : ['sum', 'mean'],
                                                  'net_value'                : ['sum', 'mean'],
                                                  'purchase_recency'         : 'mean',
                                                  'return_recency'           : 'mean',
                                                  'purchase_frequency'       : 'mean',
                                                  'return_frequency'         : 'mean',
                                                  'purchase_monetary'        : ['sum', 'mean'],
                                                  'return_monetary'          : ['sum', 'mean'],
                                                  'high_value_ratio'         : 'mean',
                                                  'product_diversity'        : 'mean',
                                                  'product_repurchase_rate'  : 'mean',
                                                  'domestic_rate'            : 'mean',
                                                  'discount_value_ratio'     : 'mean',
                                                  'post_value_ratio'         : 'mean',
                                                  'dotcom_value_ratio'       : 'mean',
                                                  'manual_value_ratio'       : 'mean'
                                                  })
    df_profile = df_profile.sort_values(by=('net_value', 'sum'), ascending=False)
    
    return df_profile

def cluster_profile_2(df_customer_data, df_labels):

    df_profile = df_customer_data.copy()
    df_profile = df_profile.merge(df_labels[['customer_id', 'label']], on='customer_id', how='left')

    df_profile = df_profile.groupby('label').agg({'customer_id'              : 'count',
                                                  'avg_ticket'               : ['sum', 'mean'],
                                                  'net_value'                : ['sum', 'mean'],
                                                  'purchase_recency'         : 'mean',
                                                  'return_recency'           : 'mean',
                                                  'purchase_frequency'       : 'mean',
                                                  'return_frequency'         : 'mean',
                                                  'purchase_monetary'        : ['sum', 'mean'],
                                                  'return_monetary'          : ['sum', 'mean'],
                                                  'high_value_ratio'         : 'mean',
                                                  'product_diversity'        : 'mean',
                                                  'product_repurchase_rate'  : 'mean',
                                                  'post_value_ratio'         : 'mean'
                                                  })
    df_profile = df_profile.sort_values(by=('net_value', 'sum'), ascending=False)
    
    return df_profile