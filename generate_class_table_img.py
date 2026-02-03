import matplotlib.pyplot as plt

def create_class_comparison_table():
    # Data for the classification comparison
    table_data = [
        ["Mechanism", "Splits data based on\nLogic Rules", "Collection of multiple\nDecision Trees", "Finds the best\nboundary (Hyperplane)"],
        ["Interpretability", "Very High\n(Flowchart style)", "Low\n(Black box ensemble)", "Moderate\n(Mathematical boundary)"],
        ["Main Strength", "Simple to explain and\nunderstand", "Highest accuracy and\nprevents overfitting", "Excellent for complex\nseparations"],
        ["Medical Use", "Great for clear\nclinical guidelines", "Best for robust\nreal-world diagnosis", "Good for high-dim\nclinical data"]
    ]
    
    headers = ["Feature", "Decision Tree", "Random Forest", "SVM"]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.axis('off')
    
    table = ax.table(cellText=table_data, colLabels=headers, loc='center', cellLoc='center')
    
    table.auto_set_font_size(False)
    table.set_fontsize(11)
    table.scale(1.2, 4)

    # Styling: Color the header
    for i in range(len(headers)):
        table[(0, i)].set_facecolor("#2e7d32") # Green theme for classification
        table[(0, i)].set_text_props(color='w', weight='bold')

    plt.title("Classification Techniques: Side-by-Side Comparison", fontsize=14, weight='bold', pad=30)
    
    plt.savefig('classification_comparison_table.png', bbox_inches='tight', dpi=300)
    print("Classification comparison table saved as 'classification_comparison_table.png'")

if __name__ == "__main__":
    create_class_comparison_table()
