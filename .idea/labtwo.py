
from dataclasses import dataclass
from functools import wraps
from time import perf_counter
import tracemalloc
import gc


# Timing Decorator
def timing(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        start = perf_counter()

        result = func(*args, **kwargs)

        end = perf_counter()

        print(f"\nExecution Time: {end - start:.6f} seconds")

        return result

    return wrapper


# Dataclass
@dataclass
class Student:
    student_id: str
    name: str
    subjects: dict[str, float]
    study_date: str
    total_hours: float
    average_hours: float
    status: str


# Sample Student Records
students = [
    Student("S101", "Rahul",
            {"Python": 3.0, "Java": 2.0},
            "10-12-2026", 5.0, 2.5,
            "Moderate Study Schedule"),

    Student("S102", "Priya",
            {"Python": 5.0, "Java": 5.0},
            "10-12-2026", 10.0, 5.0,
            "Good Study Schedule"),

    Student("S103", "Arun",
            {"Python": 2.0, "Java": 1.0},
            "10-12-2026", 3.0, 1.5,
            "Increase Study Hours")
]


# Function to process student records
@timing
def process_records(students):

    total_hours = sum(student.total_hours for student in students)

    average_hours = total_hours / len(students)

    print("Total Students:", len(students))
    print("Total Study Hours:", total_hours)
    print("Average Study Hours:", round(average_hours, 2))


# Generator to read file line by line
def read_file_generator(filename):

    with open(filename, "r") as file:

        for line in file:
            yield line


# Create a sample large file
def create_large_file(filename):

    with open(filename, "w") as file:

        for i in range(100000):
            file.write(f"Student Record {i + 1}\n")


# Measure memory using readlines()
def measure_readlines(filename):

    gc.collect()
    tracemalloc.start()

    with open(filename, "r") as file:
        lines = file.readlines()

    current, peak = tracemalloc.get_traced_memory()

    tracemalloc.stop()

    print("Readlines Memory Usage:",
          round(peak / 1024, 2), "KB")

    return len(lines)


# Measure memory using generator
def measure_generator(filename):

    gc.collect()
    tracemalloc.start()

    count = sum(1 for line in read_file_generator(filename))

    current, peak = tracemalloc.get_traced_memory()

    tracemalloc.stop()

    print("Generator Memory Usage:",
          round(peak / 1024, 2), "KB")

    return count


# Main Function
def main():

    print("----- STUDENT RECORD PROCESSING -----")

    process_records(students)

    filename = "student_records.txt"

    print("\n----- CREATING LARGE FILE -----")

    create_large_file(filename)

    print("Large file created successfully.")

    print("\n----- MEMORY COMPARISON -----")

    read_count = measure_readlines(filename)

    generator_count = measure_generator(filename)

    print("\nReadlines Records:", read_count)
    print("Generator Records:", generator_count)

    if read_count == generator_count:
        print("\nBoth methods produced the same output.")

    print("\nMemory comparison completed.")


if __name__ == "__main__":
    main()
