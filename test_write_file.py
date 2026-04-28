from functions.write_file import write_file


def test_write_file():
    first = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    if first is not None:
        print(first)

    second = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    if second is not None:
        print(second)

    third = write_file("calculator", "/tmp/temp.txt", "this hsould not be allowed")
    if third is not None:
        print(third)


test_write_file()
