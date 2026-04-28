from functions.run_python_file import run_python_file


def test_run_python_file():
    first = run_python_file("calculator", "main.py")
    if first is not None:
        print(first)

    second = run_python_file("calculator", "main.py", ["3 + 5"])
    if second is not None:
        print(second)

    third = run_python_file("calculator", "tests.py")
    if third is not None:
        print(third)

    fourth = run_python_file("calculator", "../main.py")
    if fourth is not None:
        print(fourth)

    fifth = run_python_file("calculator", "nonexistent.py")
    if fifth is not None:
        print(fifth)

    sixth = run_python_file("calculator", "lorem.txt")
    if sixth is not None:
        print(sixth)


test_run_python_file()
