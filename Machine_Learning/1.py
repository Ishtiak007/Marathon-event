# ===== Supervised Q1: Breast Cancer Data Analysis using PCA =====

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# Display all columns
pd.set_option('display.max_columns', None)

# 1. Load the dataset
cancer_data = load_breast_cancer()

features = pd.DataFrame(
    cancer_data.data,
    columns=cancer_data.feature_names
)

labels = pd.Series(cancer_data.target, name='target')

# 2. Explore the dataset
print("Dataset Size:", features.shape)
print("\nFirst Five Records:")
print(features.head())

print("\nDataset Information:")
features.info()

print("\nStatistical Summary:")
print(features.describe())

# 3. Check missing values and duplicate records
print("\nMissing Values:", features.isnull().values.sum())
print("Repeated Rows:", features.duplicated().sum())

# Combine features and target
cancer_df = features.join(labels)

# Remove incomplete and repeated records
cancer_df.dropna(inplace=True)
cancer_df.drop_duplicates(inplace=True)

# Separate input and output columns
X_clean = cancer_df.drop('target', axis=1)
y_clean = cancer_df['target']

print("\nDataset After Cleaning:", X_clean.shape)

# 4. Apply feature scaling
standardizer = StandardScaler()
scaled_features = standardizer.fit_transform(X_clean)

# 5. Reduce dimensions using PCA
pca_model = PCA(n_components=2)
reduced_data = pca_model.fit_transform(scaled_features)

variance = pca_model.explained_variance_ratio_

print("\nIndividual Explained Variance:", variance)
print("Combined Explained Variance:", variance.sum())

# 6. Visualize PCA results
fig, ax = plt.subplots(figsize=(7, 5))

points = ax.scatter(
    reduced_data[:, 0],
    reduced_data[:, 1],
    c=y_clean,
    cmap='coolwarm',
    alpha=0.7,
    edgecolors='black'
)

ax.set_xlabel("Principal Component 1")
ax.set_ylabel("Principal Component 2")
ax.set_title("Breast Cancer Dataset - 2D PCA")

ax.legend(
    handles=points.legend_elements()[0],
    labels=['Malignant (0)', 'Benign (1)']
)

ax.grid(alpha=0.3)
plt.show()
