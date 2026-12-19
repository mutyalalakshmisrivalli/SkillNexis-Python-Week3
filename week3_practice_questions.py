import json

# 1. Read a file and count total lines.
def count_lines(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return sum(1 for _ in file)


# 2. Merge the contents of two text files into a third file.
def merge_files(first_file, second_file, output_file):
    with open(output_file, "w", encoding="utf-8") as output:
        for filename in (first_file, second_file):
            with open(filename, "r", encoding="utf-8") as source:
                output.write(source.read())
                output.write("\n")


# 3. Use Pandas to load and analyze a CSV file.
def analyze_csv(filename):
    try:
        import pandas as pd
    except ImportError:
        print("Pandas is not installed. Run: pip install pandas")
        return
    data = pd.read_csv(filename)
    print("\nCSV Data:")
    print(data)
    print("\nSummary:")
    print(data.describe(include="all"))


# 4. Use Matplotlib to plot a line graph.
def plot_line_graph():
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Matplotlib is not installed. Run: pip install matplotlib")
        return
    days = [1, 2, 3, 4, 5]
    scores = [60, 65, 70, 72, 80]
    plt.plot(days, scores, marker="o")
    plt.title("Weekly Progress")
    plt.xlabel("Day")
    plt.ylabel("Score")
    plt.grid(True)
    plt.show()


# 5. Create a JSON file and read data from it.
def create_and_read_json():
    student = {"name": "Srivalli", "course": "AI & DS", "week": 3}
    with open("week3_student.json", "w", encoding="utf-8") as file:
        json.dump(student, file, indent=4)
    with open("week3_student.json", "r", encoding="utf-8") as file:
        print("\nJSON Data:")
        print(json.dumps(json.load(file), indent=4))


def main():
    print("--- WEEK 3 PRACTICE QUESTIONS ---")
    try:
        print("1. Total lines in sample_text.txt:", count_lines("sample_text.txt"))
        merge_files("sample_text.txt", "second_text.txt", "merged_text.txt")
        print("2. Files merged into merged_text.txt")
    except FileNotFoundError as error:
        print("Text file not found:", error.filename)

    analyze_csv("sample_students.csv")
    plot_line_graph()
    create_and_read_json()


if __name__ == "__main__":
    main()
