import matplotlib.pyplot as plt
from data_prep import extract_chart_data, generate_chart_title

def create_bar_chart(rows, category_col, value_col, filename, custom_title=None):
    '''Create and display a pie chart from the specified columns in the data.'''

    try:
        labels, values = extract_chart_data(rows, category_col, value_col)
        if not custom_title:
            custom_title = generate_chart_title(filename, "Bar Chart", category_col, value_col, rows[0])

        plt.figure(figsize=(8, 8))
        bars = plt.bar(labels, values, color='skyblue', edgecolor='black')
        plt.xlabel(rows[0][category_col], fontweight='bold')
        plt.ylabel(rows[0][value_col], fontweight='bold')
        plt.title(custom_title)
        plt.xticks(rotation=45, ha='right')

        for bar, value in zip(bars, values):
            plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + max(values)*0.01, str(value), 
                     ha='center', va='bottom', fontweight='bold')
        
        plt.tight_layout()
        plt.show()

        print("Bar chart created successfully.")
        return True
    
    except Exception as e:
        print(f"Error creating bar chart: {e}")
        return False
    
''' More advanced options like horizontal bars or custom colors can be added later as needed. '''