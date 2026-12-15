# Gene Expression Analysis
# Basic analysis using PCA, clustering and heatmap

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from scipy.cluster.hierarchy import linkage, dendrogram

# Load the dataset
df = pd.read_csv('data_set_ALL_AML_train.csv')
print("Shape:", df.shape)
print(df.head(3))

# Separate gene info and expression data
gene_info = df[['Gene Description', 'Gene Accession Number']].copy()
expr_df = df.drop(columns=['Gene Description', 'Gene Accession Number'])

# Separate call columns and numeric data
call_cols = [col for col in expr_df.columns if 'call' in col]
calls = expr_df[call_cols]

numeric_df = expr_df.drop(columns=call_cols).apply(pd.to_numeric, errors='coerce')
numeric_df = numeric_df.fillna(0)

# Transpose so rows = samples, columns = genes
X = numeric_df.T
print("Samples x Genes:", X.shape)

# Standardize the data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

plt.figure(figsize=(8, 6))
plt.scatter(X_pca[:, 0], X_pca[:, 1], alpha=0.8)
plt.xlabel('PC1')
plt.ylabel('PC2')
plt.title('PCA of Gene Expression Data')
plt.show()

print("Explained variance ratio:", pca.explained_variance_ratio_)

# Top 50 most variable genes
top_genes = X.std().sort_values(ascending=False).head(50).index
X_top = X[top_genes]

# Hierarchical clustering
Z = linkage(X_top, method='ward')

plt.figure(figsize=(10, 5))
dendrogram(Z)
plt.title("Hierarchical Clustering of Samples")
plt.show()

# Heatmap
plt.figure(figsize=(12, 8))
sns.heatmap(X_top, cmap='coolwarm')
plt.title("Top 50 Gene Expression Heatmap")
plt.show()
