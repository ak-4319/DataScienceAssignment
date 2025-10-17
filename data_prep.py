def validate_columns(header, category_col, value_col):
    '''Ensures valid column indices are selected for the chart.'''

    # For histogram, category_col can be None
    if category_col is not None:
        if category_col < 0 or category_col >= len(header):
            raise ValueError(f"Category column index {category_col} is out of range for header with {len(header)} columns.")

    if value_col < 0 or value_col >= len(header):
        raise ValueError(f"Value column index {value_col} is out of range for header with {len(header)} columns.")
    
    if category_col is not None and category_col == value_col:
        raise ValueError("Category column and Value column cannot be the same.")
    
    return True

def extract_chart_data(rows, category_col, value_col):
    '''Extracts and validates data for charting from specified columns.'''

    header = rows[0]
    validate_columns(header, category_col, value_col)

    categories = []
    values = []
    skipped_rows = []

    for i, row in enumerate(rows[1:], 1):
        if len(row) <= max(category_col, value_col):
            skipped_rows.append((i, row))
            continue

        category = row[category_col].strip() if row[category_col].strip() else f"Empty_{i}"
        value_str = row[value_col].strip()

        try:
            value = float(value_str)
            categories.append(category)
            values.append(value)
        except (ValueError, TypeError):
            skipped_rows.append((i, row))
            continue

        if skipped_rows:
            print(f"Warning: Skipped {len(skipped_rows)} rows with invalid data:")
            for row_index, row_data in skipped_rows:
                print(f" - Row {row_index}: {row_data}")
        
        if not categories:
            raise ValueError("No valid data found for the specified columns.")
        
    return categories, values

def get_chart_columns(header, chart_type):
    """Prompt user to select category and value columns for charting."""

    while True:
        print("\nAvailable columns:")
        for idx, col_name in enumerate(header):
            print(f"{idx}: {col_name}")

        try:
            if chart_type == 4:
                # Histogram → only needs value column
                value_col = int(input("Enter the index of the Value column: ").strip())
                validate_columns(header, None, value_col)
                category_col = None
            else:
                # Other chart types → need both category and value columns
                category_col = int(input("Enter the index of the Category column: ").strip())
                value_col = int(input("Enter the index of the Value column: ").strip())
                validate_columns(header, category_col, value_col)

            return category_col, value_col

        except ValueError as ve:
            print(f"Invalid input: {ve}. Please try again.")
        except Exception as e:
            print(f"An error occurred: {e}. Please try again.")



def generate_chart_title(filename, chart_type, category_col, value_col, header):
    '''Generate a chart title based on selected columns and chart type.'''

    category_name = header[category_col]
    value_name = header[value_col]
    title = f"{chart_type} of {value_name} by {category_name} from {filename}"
    return title