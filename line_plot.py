import matplotlib.pyplot as plt
from data_prep import extract_chart_data, generate_chart_title

def create_line_chart(rows, x_col, y_col, filename, custom_title=None):

    '''Create and display a line chart from the specified columns in the data.'''

    try:
        x_values, y_values = extract_chart_data(rows, x_col, y_col)
        if not custom_title:
            custom_title = generate_chart_title(filename, "Line Chart", x_col, y_col, rows[0])

        plt.figure(figsize=(10, 6))
        plt.plot(x_values, y_values, marker='o', linestyle='-', color='blue')
        plt.title(custom_title)
        plt.xlabel(x_col)
        plt.ylabel(y_col)
        plt.grid(True)
        plt.tight_layout()
        plt.show()

        print("Line chart created successfully.")
        return True

    except Exception as e:
        print(f"Error creating line chart: {e}")
        return False
