from functions.get_file_content import get_file_content


def test_get_file_content():
    first = get_file_content("calculator", "main.py")
    if first is not None:
        print(first)

    second = get_file_content("calculator", "pkg/calculator.py")
    if second is not None:
        print(second)

    third = get_file_content("calculator", "/bin/cat")
    if third is not None:
        print(third)

    fourth = get_file_content("calculator", "pkg/does_not_exist.py")
    if fourth is not None:
        print(fourth)

    # fifth = get_file_content("calculator", "lorem.txt")
    # if fifth is not None:
    #     print(fifth)


test_get_file_content()
