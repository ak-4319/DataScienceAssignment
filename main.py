from csv_reader import get_csv_filename,read_csv_file, display_preview
from data_prep import get_chart_columns
from pie_chart import create_pie_chart
from bar_chart import create_bar_chart
from box_plot import create_box_plot
from hist_chart import create_hist_plot
from line_plot import create_line_chart
from scatter_plot import create_scatter_plot

def select_chart_type():
    '''Prompt user to select chart type.'''
    print("Select the type of chart to create:")
    print("1. Pie Chart")
    print("2. Bar Chart")
    print("3. Box Plot")
    print("4. Histogram")
    print("5. Line Chart")
    print("6. Scatter Plot")
    while True:
        try:
            choice = int(input("\nSelect chart type (1, 2, 3, 4 , 5 or 6): "))
            if 1 <= choice <= 6:
                return choice
        except ValueError:
            print("Invalid input. Please enter 1, 2, 3, 4 ,5 or 6.")

def main():

    print("== CSV Data Visualization Tool ==")

    while True:
        file_name = get_csv_filename()
        rows = read_csv_file(file_name)

        if rows is None:
            print("Failed to read CSV file. Please try again.")
            continue

        header, rows = display_preview(rows)

        chart_type = select_chart_type()

        category_col, value_col = get_chart_columns(header,chart_type=chart_type)
        


        success = False
        if chart_type == 1:
            custom_title = input("Enter chart title (or press Enter to use default): ").strip()
            success = create_pie_chart(rows, category_col, value_col,file_name, custom_title or None)
            
        elif chart_type == 2:
            custom_title = input("Enter chart title (or press Enter to use default): ").strip()
            success = create_bar_chart(rows, category_col, value_col,file_name, custom_title or None)
        
        elif chart_type == 3:
            custom_title = input("Enter chart title (or press Enter to use default): ").strip()
            success = create_box_plot(rows, category_col, value_col, file_name, custom_title or None)

        elif chart_type == 4:
            custom_title = input("Enter chart title (or press Enter to use default): ").strip()
            success = create_hist_plot(rows, value_col, file_name, custom_title or None)

        elif chart_type == 5:
            custom_title = input("Enter chart title (or press Enter to use default): ").strip()
            success = create_line_chart(rows, category_col, value_col, file_name, custom_title or None)

        elif chart_type == 6:
            custom_title = input("Enter chart title (or press Enter to use default): ").strip()
            success = create_scatter_plot(rows, category_col, value_col, file_name, custom_title=None)

        if not success:
            print("Chart creation failed. Please try again.")
        
        print("\nThank you for using the CSV Data Visualization Tool!")

if __name__ == "__main__":
    main()