from functions.get_files_info import get_files_info


def runTests():
    print("\n\n")
    first = get_files_info("calculator", ".")
    if first is not None:
        print(first)
        print("\n")

    second = get_files_info("calculator", "pkg")
    if second is not None:
        print(second)
        print("\n")

    third = get_files_info("calculator", "/bin")
    if third is not None:
        print(third)
        print("\n")

    fourth = get_files_info("calculator", "../")
    if fourth is not None:
        print(fourth)
        print("\n")


runTests()
