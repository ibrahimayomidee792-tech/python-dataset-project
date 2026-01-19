import os

class DataSet:
    def __init__(self, numeric_file, category_file, threshold=50):
        self.numeric_file = numeric_file
        self.category_file = category_file
        self.threshold = threshold
        self.data = []
        self.categories = set()

        self.total = 0
        self.average = 0
        self.minimum = None
        self.maximum = None

    # -----------------------------
    # File Handling & Error Handling
    # -----------------------------
    def load_data(self):
        # Load numeric data
        try:
            if not os.path.exists(self.numeric_file):
                raise FileNotFoundError("Numeric data file not found.")

            with open(self.numeric_file, 'r') as file:
                content = file.read().strip()
                if not content:
                    raise ValueError("Numeric data file is empty.")

                for value in content.replace(',', '\n').split():
                    try:
                        self.data.append(float(value))
                    except ValueError:
                        print(f"Invalid value skipped: {value}")

            if not self.data:
                raise ValueError("No valid numeric data found.")

        except Exception as e:
            print("Error loading numeric data:", e)
            return False

        # Load categorical data
        try:
            if not os.path.exists(self.category_file):
                raise FileNotFoundError("Category file not found.")

            with open(self.category_file, 'r') as file:
                for line in file:
                    line = line.strip()
                    if line:
                        self.categories.add(line)

        except Exception as e:
            print("Error loading category data:", e)
            return False

        return True

    # -----------------------------
    # Functions & Calculations
    # -----------------------------
    def calculate_total(self, data):
        total = 0
        for value in data:
            total += value
        return total

    def calculate_average(self, data):
        count = 0
        total = 0
        for value in data:
            total += value
            count += 1
        return total / count if count != 0 else 0

    def calculate_minimum(self, data):
        minimum = data[0]
        for value in data:
            if value < minimum:
                minimum = value
        return minimum

    def calculate_maximum(self, data):
        maximum = data[0]
        for value in data:
            if value > maximum:
                maximum = value
        return maximum

    def calculate_statistics(self):
        self.total = self.calculate_total(self.data)
        self.average = self.calculate_average(self.data)
        self.minimum = self.calculate_minimum(self.data)
        self.maximum = self.calculate_maximum(self.data)

    # -----------------------------
    # Conditional Statements
    # -----------------------------
    def performance_message(self):
        if self.average > self.threshold:
            return "High Performance"
        else:
            return "Needs Improvement"

    # -----------------------------
    # Display Results
    # -----------------------------
    def display_results(self):
        print("\n--- Dataset Analysis Results ---")
        print(f"Total: {self.total}")
        print(f"Average: {self.average}")
        print(f"Minimum: {self.minimum}")
        print(f"Maximum: {self.maximum}")
        print(f"Performance: {self.performance_message()}")
        print(f"Unique Categories: {len(self.categories)}")

    # -----------------------------
    # Save Results to File
    # -----------------------------
    def save_report(self, filename="report.txt"):
        with open(filename, 'w') as file:
            file.write("Dataset Analysis Report\n")
            file.write("-----------------------\n")
            file.write(f"Total: {self.total}\n")
            file.write(f"Average: {self.average}\n")
            file.write(f"Minimum: {self.minimum}\n")
            file.write(f"Maximum: {self.maximum}\n")
            file.write(f"Performance: {self.performance_message()}\n")
            file.write(f"Unique Categories: {len(self.categories)}\n")

        print(f"\nReport saved to '{filename}'")

# -----------------------------
# Main Program Execution
# -----------------------------
dataset = DataSet("data.csv", "categories.txt", threshold=50)

if dataset.load_data():
    dataset.calculate_statistics()
    dataset.display_results()
    dataset.save_report()
