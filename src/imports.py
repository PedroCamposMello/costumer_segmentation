# Manipulação de dados
import re
import inflection
import numpy                as np
import pandas               as pd

# Visualização
import seaborn              as sns
import matplotlib.pyplot    as plt
import matplotlib.cm        as cm
import plotly.express       as px

from ydata_profiling        import ProfileReport

# Machine learning e estatística
from scipy.cluster.hierarchy    import linkage, fcluster

from pyclustertend              import hopkins

from sklearn.preprocessing      import MinMaxScaler
from sklearn.decomposition      import PCA
from sklearn.cluster            import HDBSCAN, SpectralClustering, KMeans
from sklearn.mixture            import GaussianMixture
from sklearn.metrics            import silhouette_samples, silhouette_score

# Outros utilitários
import warnings
warnings.filterwarnings('ignore')

from IPython.display    import Image