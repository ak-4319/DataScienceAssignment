import matplotlib.pyplot as plt
from data_prep import extract_chart_data, generate_chart_title

def create_scatter_plot(rows, category_col, value_col, file_name, custom_title=None):
    '''Create and display a scatter plot from the specified columns in the data.'''

    try:
        x_values, y_values = extract_chart_data(rows, category_col, value_col)

        if not custom_title:
            custom_title = generate_chart_title(file_name, "Scatter Plot", category_col, value_col, rows[0])

        plt.figure(figsize=(10, 6))
        plt.scatter(x_values, y_values, color='green', edgecolors='black')
        plt.title(custom_title)
        plt.xlabel(category_col)
        plt.ylabel(value_col)
        plt.grid(True)
        plt.tight_layout()
        plt.show()

        print("Scatter plot created successfully.")
        return True

    except Exception as e:
        print(f"Error creating scatter plot: {e}")
        return False
