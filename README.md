# Gene Expression Analysis 🧬

This is a beginner bioinformatics project where I analyzed gene expression data using Python.

### 🛠️ Tools Used
- Python
- Pandas, NumPy
- Scikit-learn
- Matplotlib, Seaborn
- SciPy

### What I Did
1. Loaded the AML gene expression dataset and cleaned the data.
2. Transposed it so rows are samples and columns are genes.
3. Standardized the data.
4. Used PCA to reduce the data to 2 dimensions and plotted it.
5. Selected the top 50 most variable genes.
6. Used hierarchical clustering to group the samples and made a dendrogram.
7. Made a heatmap to see the gene expression patterns.

### Results
- Explained variance ratio: PC1 = 14.99%, PC2 = 11.98%

![PCA Plot](pca_plot.png)

![Dendrogram](dendrogram.png)

![Heatmap](heatmap.png)

### What I Learned
- How to handle real biological gene expression data.
- How PCA helps reduce large datasets.
- How clustering and heatmaps show patterns in gene data.
