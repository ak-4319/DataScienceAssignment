import matplotlib.pyplot as plt
from data_prep import extract_chart_data, generate_chart_title

def create_pie_chart(rows, category_col, value_col, filename, custom_title=None):
    '''Create and display a pie chart from the specified columns in the data.'''

    try:
        labels, sizes = extract_chart_data(rows, category_col, value_col)
        if not custom_title:
            custom_title = generate_chart_title(filename, "Pie Chart", category_col, value_col, rows[0])

        plt.figure(figsize=(8, 8))
        plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
        plt.title(custom_title)
        plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
        plt.tight_layout()
        plt.show()

        print("Pie chart created successfully.")
        return True
    
    except Exception as e:
        print(f"Error creating pie chart: {e}")
        return False

''' More advanced options like exploding slices or custom colors can be added later as needed. '''