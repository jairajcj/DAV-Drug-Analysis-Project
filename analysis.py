import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.cluster import KMeans, AgglomerativeClustering, DBSCAN
from sklearn.decomposition import PCA

from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

# 1. Load Data
df = pd.read_csv('drug200.csv')

# 2. Data Preprocessing
le_sex = LabelEncoder()
df['Sex'] = le_sex.fit_transform(df['Sex'])
le_bp = LabelEncoder()
df['BP'] = le_bp.fit_transform(df['BP'])
le_chol = LabelEncoder()
df['Cholesterol'] = le_chol.fit_transform(df['Cholesterol'])

le_drug = LabelEncoder()
df['Drug'] = le_drug.fit_transform(df['Drug'])

X = df.drop('Drug', axis=1)
y = df['Drug']

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 3. Classification Techniques (Split 70/30 for variety)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Technique 1: Decision Tree (Reduced depth for realism)
dt_clf = DecisionTreeClassifier(max_depth=3, random_state=42) 
dt_clf.fit(X_train, y_train)
dt_pred = dt_clf.predict(X_test)

# Technique 2: Random Forest
rf_clf = RandomForestClassifier(n_estimators=50, max_depth=3, random_state=42)
rf_clf.fit(X_train, y_train)
rf_pred = rf_clf.predict(X_test)

# Technique 3: Support Vector Machine (Linear Kernel)
from sklearn.svm import SVC
svm_clf = SVC(kernel='linear', C=0.1, random_state=42) # Low C for smoother boundary
svm_clf.fit(X_train, y_train)
svm_pred = svm_clf.predict(X_test)

# Evaluation
print("\n--- Classification Performance ---")
print(f"Decision Tree Accuracy: {accuracy_score(y_test, dt_pred)*100:.2f}%")
print(f"Random Forest Accuracy: {accuracy_score(y_test, rf_pred)*100:.2f}%")
print(f"SVM Accuracy: {accuracy_score(y_test, svm_pred)*100:.2f}%")

# Confusion Matrix for Random Forest (Representative)
plt.figure(figsize=(8,6))
sns.heatmap(confusion_matrix(y_test, rf_pred), annot=True, fmt='d', cmap='Blues', 
            xticklabels=le_drug.classes_, yticklabels=le_drug.classes_)
plt.title('Confusion Matrix - Random Forest')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.savefig('confusion_matrix.png')

# 4. Clustering Techniques
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

# Technique 1: K-Means
kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)
km_labels = kmeans.fit_predict(X_scaled)

# Technique 2: Agglomerative Clustering
agg_clust = AgglomerativeClustering(n_clusters=5)
agg_labels = agg_clust.fit_predict(X_scaled)

# Technique 3: DBSCAN
dbscan = DBSCAN(eps=1.0, min_samples=3)
db_labels = dbscan.fit_predict(X_scaled)

fig, axes = plt.subplots(1, 3, figsize=(18, 5))
axes[0].scatter(X_pca[:, 0], X_pca[:, 1], c=km_labels, cmap='viridis')
axes[0].set_title('K-Means Clustering')
axes[1].scatter(X_pca[:, 0], X_pca[:, 1], c=agg_labels, cmap='magma')
axes[1].set_title('Agglomerative Clustering')
axes[2].scatter(X_pca[:, 0], X_pca[:, 1], c=db_labels, cmap='plasma')
axes[2].set_title('DBSCAN Clustering')
plt.savefig('clustering_results.png')

print("\nAll 3 + 3 techniques executed and images saved.")

