import matplotlib.pyplot as plt
import numpy as np
from data_prep import extract_chart_data, generate_chart_title

def create_box_plot(rows, category_col, value_col, filename, custom_title=None):
    '''Create and display a Box Plot from the specified columns in the data.'''

    try:
        # Clear any existing plots from memory
        plt.close('all')  # Close all existing figures
        plt.clf()         # Clear the current figure
        
        labels, values = extract_chart_data(rows, category_col, value_col)
        if not custom_title:
            custom_title = generate_chart_title(filename, "Box Plot", category_col, value_col, rows[0])

        # Create box plot with each unique category as separate box
        plt.figure(figsize=(12, 8))
        
        # Group the values by category
        category_groups = {}
        for i, label in enumerate(labels):
            if label not in category_groups:
                category_groups[label] = []
            category_groups[label].append(values[i])
        
        # Prepare data for box plot - list of arrays, one for each category
        box_labels = sorted(category_groups.keys())  # stable, readable order
        box_data = [category_groups[k] for k in box_labels if len(category_groups[k]) > 0]

        if not box_data:
            raise ValueError("No valid data found to plot.")
        
        # Create the box plot using per-category datasets
        bp = plt.boxplot(
            box_data,
            labels=box_labels,
            vert=True,
            patch_artist=True,
            showfliers=True,
            whis=1.5
        )

        # Simple styling
        for patch in bp['boxes']:
            patch.set(facecolor="#ADD8E6", alpha=0.6)
        for whisker in bp['whiskers']:
            whisker.set(color="#444")
        for cap in bp['caps']:
            cap.set(color="#444")
        for median in bp['medians']:
            median.set(color="#d62728", linewidth=2)

        plt.xlabel(rows[0][category_col], fontweight='bold')
        plt.ylabel(rows[0][value_col], fontweight='bold')
        plt.title(custom_title)
        plt.xticks(rotation=45)  # Rotate labels if they're long
        plt.grid(axis='y', alpha=0.3)

        plt.tight_layout()
        plt.show()

        print("Box plot created successfully.")
        return True

    except Exception as e:
        print(f"Error creating box plot: {e}")
        return False

''' More advanced options like horizontal bars or custom colors can be added later as needed. '''

