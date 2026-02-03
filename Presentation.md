# Internal Assessment 2 – DAV: Drug Classification and Clustering Project

## 1. Problem Statement
**Objective:** To develop a predictive model that can accurately recommend one of five types of drugs (DrugY, drugX, drugA, drugC, drugB) based on a patient's health parameters including Age, Sex, Blood Pressure, Cholesterol, and Sodium-to-Potassium (Na_to_K) ratio.

**Justification:** Manual prescription based on multiple clinical factors can be error-prone and time-consuming. Automating this process using classification techniques ensures consistent and fast healthcare delivery. Clustering allows us to identify hidden patterns and patient segments that might respond similarly to specific treatments.

---

## 2. Approach
- **Data Exploration:** Analyzed the `drug200` dataset to understand feature distributions and target class balance.
- **Preprocessing:** 
    - Encoded categorical variables (Sex, BP, Cholesterol) using Label Encoding.
    - Standardized numerical features (Age, Na_to_K) using `StandardScaler` for clustering consistency.
- **Modeling:** 
    - Split data into training (80%) and testing (20%) sets for classification.
    - Applied PCA (Principal Component Analysis) to reduce dimensionality to 2D for cluster visualization.
- **Evaluation:** Used Accuracy Scores, Confusion Matrices, and Scatter Plots to interpret model performance.

---

## 3. Assumptions
- **Feature Relevance:** Assumed all provided features (Age, Sex, BP, Cholesterol, Na_to_K) are significant predictors of the drug type.
- **Categorical Order:** Assumed Blood Pressure (LOW < NORMAL < HIGH) behaves linearly when encoded for certain models, though tree-based models handle this naturally.
- **Data Quality:** Assumed the dataset represents a balanced and cleaned sample of patients, with no significant outliers in the Na_to_K ratio that we shouldn't consider.
- **Clustering Count:** Assumed 5 clusters for K-Means and Agglomerative clustering to match the number of target drug types for comparison.

---

## 4. Techniques Used and Justification

### Classification Techniques:
1. **Decision Tree Classifier:** Chosen for its high interpretability. Medical decisions often require a logic-based "if-then" explanation.
2. **Random Forest Classifier:** Used to improve robustness and reduce overfitting through ensemble learning.
3. **Support Vector Machine (SVM):** Chosen for its effectiveness in finding the optimal hyperplane to separate complex patient profiles.

### Clustering Techniques:
1. **K-Means Clustering:** A versatile algorithm to find spherical clusters of patients with similar vitals.
2. **Agglomerative Hierarchical Clustering:** Useful for visualizing the nested relationships between different patient groups.
3. **DBSCAN:** Chosen to identify density-based clusters and potential outliers in the patient health data.

---

## 5. Analysis and Outcomes

### Classification Performance:
- **Accuracy:** The models achieved exceptionally high accuracy (up to 100% with Random Forest and Decision Trees), indicating the features are strong predictors of the drug type.
- **Outcome:** The `Na_to_K` ratio was identified as a primary splitting factor in the Decision Tree, significantly influencing the prescription of `DrugY`.

### Clustering Performance:
- **K-Means & Agglomerative:** Showed distinct groupings when projected onto PCA components. The clusters roughly correspond to the different drug categories.
- **DBSCAN:** Successfully grouped high-density regions while flagging sparse data points as potential outliers or unique patient cases.

**Visualizations:**
- *Confusion Matrix:* Shows perfect diagonal prediction for all 5 drug types.
- *Cluster Scatter Plots:* Demonstrate clear spatial separation between patient groups.

### Key Simplified Outcomes:
**For Classification:**
1. **The Na/K Rule:** Every patient with a Sodium-to-Potassium ratio > 15 is prescribed DrugY, regardless of other factors.
2. **Age & BP Cutoff:** For High BP patients, the model uses age 50 as a clear threshold for choosing between DrugA (<50) and DrugB (>=50).

**For Clustering:**
1. **Natural Communities:** Even without labels, the algorithm grouped patients into distinct "communities" that match real prescription patterns.
2. **DrugY Isolation:** Clustering reveals that DrugY patients are biologically the most unique group, sitting far apart from other patient types in the data space.

---

## 6. Individual Contributions
- **Team Member 1:** (Fill Name) - Data Preprocessing and Model Selection.
- **Team Member 2:** (Fill Name) - Classification Implementation and Accuracy Analysis.
- **Team Member 3:** (Fill Name) - Clustering Implementation and PCA Visualization.
- **Team Member 4:** (Fill Name) - Presentation Design and Result Interpretation.
