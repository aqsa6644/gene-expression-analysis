# Gene Expression Analysis 🧬

This is a beginner bioinformatics project where I analyzed the ALL/AML leukemia gene expression dataset using Python.

### 📊 Dataset
ALL/AML Leukemia gene expression dataset from Golub et al. (1999), containing 7,129 genes and 38 samples. The "call" columns were dropped during cleaning. To run the script, download data_set_ALL_AML_train.csv (Golub et al., 1999 leukemia dataset) and place it in the same folder as gene_expression_analysis.py

### 🛠️ Tools Used
- Python
- Pandas, NumPy
- Scikit-learn
- Matplotlib, Seaborn
- SciPy

### What I Did
1. Loaded the ALL/AML gene expression dataset, removed the "call" columns, converted values to numbers, and filled missing values with 0.
2. Transposed the data so rows are samples and columns are genes.
3. Standardized the data for PCA.
4. Used PCA to reduce the data to 2 dimensions and plotted it.
5. Selected the top 50 most variable genes.
6. Used hierarchical clustering on raw expression values and made a dendrogram.
7. Made a heatmap using raw values to see the gene expression patterns.

### Results
- Explained variance ratio: PC1 = 14.99%, PC2 = 11.98%
- Together, the first two principal components explain about 27% of the variance, meaning a 2D plot captures part of the structure of the gene expression data.
- The dendrogram shows the samples grouping into several branches, though I have not yet checked whether these match the ALL/AML classes.

![PCA Plot](pca_plot.png)

![Dendrogram](dendrogram.png)

![Heatmap](heatmap.png)

### Note
Missing values were filled with 0 for simplicity as a first step; a better approach would be checking missing values before imputation. Raw values were used for clustering and the heatmap for simplicity; log-transforming or standardizing before clustering would be a better approach.

### How to Run
`pip install -r requirements.txt`
`python gene_expression_analysis.py`

### What I Learned
- How to handle real biological gene expression data.
- How PCA helps reduce large datasets.
- How clustering and heatmaps show patterns in gene data.

### Next Steps
- Color the PCA plot and add a class color bar using the ALL/AML labels to check whether the groups separate.
- Log-transform the data before clustering.
- Try a simple classifier (e.g., logistic regression) to predict ALL vs AML.
