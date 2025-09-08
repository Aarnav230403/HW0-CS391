# Class that firstly reads the CSV file, secondly calculate results using Calculator.py, and finally  save the results to a new CSV file prefixed with `output_prefix`

import sys # To read filenames
import csv # To read input CSV and write output CSV
from Calculator import Calculator # To use our class created for operations


class CSVCalculatorHandler:

    def __init__(self):
        self.history = []
        self.calc = Calculator()

    def process_csvs(self, filenames, output_prefix="output"):
        """Writing output for each filename and rows to history in the correct order"""
        valid_operations = {"add", "subtract", "multiply", "divide", "exponentiate"}

        for i, infile in enumerate(filenames):
            outname = f"{output_prefix}_{i}.csv"

            with open(infile, "r", newline="") as fin, open(outname, "w", newline="") as fout:
                reader = csv.reader(fin, skipinitialspace=True)
                writer = csv.writer(fout)
                writer.writerow(["result", "error"])

                for row in reader:
                    #To keep the exact row that was read
                    original = ",".join(cell.strip() for cell in row)

                    result = None
                    code = 0  # 0 = No Error, 1 = Division by 0, 2 = Bad No. of Parameters, 3 = Unknown Operator, 4 = Unknown Error

                    # Ensuring we have atleast 2 operands and 1 operator
                    if len(row) < 3:
                        code = 2
                    else:
                        op = row[-1].strip().lower()
                        if op not in valid_operations:
                            code = 3
                        else:
                            # Converting numbers to floats
                            try:
                                nums = [float(x) for x in row[:-1]]
                            except Exception:
                                nums = []
                                code = 4

                            if code == 0:
                                if len(nums) < 2:
                                    code = 2
                                elif op in {"divide", "exponentiate"} and len(nums) != 2:
                                    code = 2
                                else:
                                    try:
                                        if op == "add":
                                            result = self.calc.add(*nums)
                                        elif op == "subtract":
                                            result = self.calc.subtract(*nums)
                                        elif op == "multiply":
                                            result = self.calc.multiply(*nums)
                                        elif op == "divide":
                                            result = self.calc.divide(nums[0], nums[1])
                                        elif op == "exponentiate":
                                            result = self.calc.exponentiate(nums[0], nums[1])
                                    except ZeroDivisionError:
                                        code = 1
                                    except Exception:
                                        code = 4

                    if code == 0 and result is not None:
                        writer.writerow([f"{result}", code])
                    else:
                        writer.writerow(["", code])

                    # Record history in the same order
                    self.save_to_history(infile, original, result, code)

    def process_csv(self, filenames, output_prefix="output"):
        self.process_csvs(filenames, output_prefix)

    def save_to_history(self, filename, operation, result, error_code):
        self.history.append((filename, operation, result, error_code))

    def history_export(self, export_filename):
        with open(export_filename, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["input_file", "operation", "result", "error"])
            for infile, op, res, code in self.history:
                w.writerow([infile, op, f"{res}" if (code == 0 and res is not None) else "", code])


def main():
    files = sys.argv[1:]
    if not files:
        print("Usage: python3 CSVCalculatorHandler.py <file1.csv> [file2.csv ...]")
        sys.exit(1)

    handler = CSVCalculatorHandler()
    handler.process_csvs(files, output_prefix="output")
    handler.history_export("history.txt")  # required name


if __name__ == "__main__":
    main()