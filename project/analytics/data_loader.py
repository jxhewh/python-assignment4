import csv


class DataLoader:
    def __init__(self, filepath):
        self.filepath = filepath
        self.students = []

    def load(self):
        try:
            with open(self.filepath, newline='', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                self.students = [row for row in reader]
            print(f"Loaded {len(self.students)} students from {self.filepath}")
        except FileNotFoundError:
            raise FileNotFoundError(f"CSV file not found: {self.filepath}")
        except Exception as e:
            raise RuntimeError(f"Error loading CSV: {e}")

    def preview(self, n=3):
        print(f"\n--- Preview (first {n} rows) ---")
        for student in self.students[:n]:
            print(dict(list(student.items())[:6]))
        print()
