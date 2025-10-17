import matplotlib.pyplot as plt
from data_prep import extract_chart_data, generate_chart_title

def create_hist_plot(rows, value_col, filename, custom_title=None):
    '''Create and display a Histogram from the specified columns in the data.'''

    try:
        # Clear any existing plots from memory
        plt.close('all')  # Close all existing figures
        plt.clf()         # Clear the current figure

        # Extract only the values for histogram (no categories needed)
        header = rows[0]
        values = []
        skipped_rows = []

        for i, row in enumerate(rows[1:], 1):
            if len(row) <= value_col:
                skipped_rows.append((i, row))
                continue

            value_str = row[value_col].strip()
            try:
                value = float(value_str)
                values.append(value)
            except (ValueError, TypeError):
                skipped_rows.append((i, row))
                continue

        if skipped_rows:
            print(f"Warning: Skipped {len(skipped_rows)} rows with invalid data")

        if not values:
            raise ValueError("No valid numerical data found for the specified column.")

        if not custom_title:
            custom_title = f"Histogram of {header[value_col]} from {filename}"

        # Create histogram
        plt.figure(figsize=(12, 8))
        plt.hist(values, bins=20, edgecolor='black', alpha=0.7)
        plt.xlabel(rows[0][value_col], fontweight='bold')
        plt.ylabel('Frequency', fontweight='bold')
        plt.title(custom_title)
        plt.xticks(rotation=45)  # Rotate labels if they're long

        plt.tight_layout()
        plt.show()

        print("Histogram created successfully.")
        return True

    except Exception as e:
        print(f"Error creating histogram: {e}")
        return False

''' More advanced options like horizontal bars or custom colors can be added later as needed. '''
