# Drug Classification and Clustering Project

This project implements classification and clustering analysis on the Drug200 dataset as part of DAV Internal Assessment 2.

## Project Structure
- `drug200.csv`: The dataset used for analysis.
- `analysis.py`: Main Python script containing the implementation of all models and visualizations.
- `Presentation.md`: Summary presentation of the project (5 slides sections).
- `confusion_matrix.png`: Evaluation of classification performance.
- `clustering_results.png`: Visual comparison of 3 clustering techniques.

## How to Run
1. Install dependencies:
   ```bash
   pip install pandas numpy scikit-learn matplotlib seaborn
   ```
2. Run the analysis:
   ```bash
   python analysis.py
   ```

## Techniques Used
### Classification
- Decision Tree
- Random Forest
- Support Vector Machine (SVM)

### Clustering
- K-Means
- Agglomerative Hierarchical Clustering
- DBSCAN
