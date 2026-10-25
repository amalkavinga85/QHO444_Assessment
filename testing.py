import csv
import sys

# Path to the dataset (override by passing a path as the first argument)
FILE_PATH = sys.argv[1] if len(sys.argv) > 1 else "disneyland_reviews.csv"


def read_dataset(path):
    """Read the CSV file and return its data rows as a list of lists."""
    data = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)  # skip the header row
        for row in reader:
            data.append(row)
    return data


def main():
    try:
        reviews = read_dataset(FILE_PATH)
    except FileNotFoundError:
        print(f"Error: could not find '{FILE_PATH}'.")
        return
    except UnicodeDecodeError:
        print(f"Error: '{FILE_PATH}' could not be decoded as UTF-8.")
        return

    print(reviews)
    print("Finished reading the dataset.")
    print(f"The dataset contains {len(reviews)} rows (excluding the header).")


if __name__ == "__main__":
    main()