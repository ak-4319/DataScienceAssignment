import csv
import os

def get_csv_filename():
    '''Prompt user for CSV filename until a valid file is provided.'''
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    while True:
        filename = input("Enter the CSV file name(e.g., healthcare_dataset.csv): ").strip()
        
        # Create full path by joining script directory with filename
        full_path = os.path.join(script_dir, filename)
        
        if os.path.isfile(full_path):
            return full_path
        else:
            print(f"Error: The file {filename} does not exist in the script directory. Please try again.")
    
def read_csv_file(filename):
    '''Read the CSV file and return its contents as a list of rows.'''
    try:
        # Open the csv file
        with open(filename, mode='r') as file:
            reader = csv.reader(file)
            rows = list(reader)

            if not rows:
                print("Error: The CSV file is empty.")
                return None
            
            return rows          

    except Exception as e:
        print(f"Error: {e}")

def display_preview(rows):
    '''Display a preview of the CSV data.'''
    # Define variables outside the if block so they're always available
    header = rows[0]
    row_count = len(rows) - 1
    
    preview_choice = input("Do you want to see a preview of the data? (yes/no): ").strip().lower()
    
    if preview_choice == 'yes':
        print("Column Headers:", header)
        print("Row Count:", row_count)
        
        if row_count == 0:
            print("The CSV file is empty.")
        else:
            first_row = rows[1]
            print("First row of data:")
            print(first_row)
    
    print(f"Total: {row_count} rows, {len(header)} columns loaded.")

    return header