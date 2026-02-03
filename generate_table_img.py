import matplotlib.pyplot as plt

def create_comparison_table():
    # Data for the table cells (rows x columns)
    # The first item in each row is the "Feature" name
    table_data = [
        ["Mechanism", "Centroid-based\n(Distance)", "Hierarchical\n(Tree-based)", "Density-based\n(Connected points)"],
        ["Main Strength", "Fast & Simple", "Finds nested groups", "Finds irregular shapes"],
        ["Outliers", "Sensitive to noise", "Moderate handling", "Excellent handling"],
        ["Requirement", "Needs 'K' clusters", "No 'K' needed", "Needs distance setting"]
    ]
    
    headers = ["Feature", "K-Means", "Agglomerative", "DBSCAN"]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.axis('off')
    
    table = ax.table(cellText=table_data, colLabels=headers, loc='center', cellLoc='center')
    
    table.auto_set_font_size(False)
    table.set_fontsize(11)
    table.scale(1.2, 4) # Make it tall enough to fit multi-line text

    # Color the header
    for i in range(len(headers)):
        table[(0, i)].set_facecolor("#40466e")
        table[(0, i)].set_text_props(color='w', weight='bold')

    plt.title("Clustering Techniques: Side-by-Side Comparison", fontsize=14, weight='bold', pad=30)
    
    plt.savefig('clustering_comparison_table.png', bbox_inches='tight', dpi=300)
    print("Clustering comparison table saved as 'clustering_comparison_table.png'")

if __name__ == "__main__":
    create_comparison_table()
