import os
from re import error

from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        workingDirAbs = os.path.abspath(working_directory)
        # print(f"workingDirAbs : {workingDirAbs}")
        targetDir = os.path.normpath(
            os.path.join(workingDirAbs, directory)
        )  # print(f"targetDir : {targetDir}")

        if not os.path.isdir(targetDir):
            return error(f'Error: "{directory}" is not a directory')

        validTargetDir = os.path.commonpath([workingDirAbs, targetDir]) == workingDirAbs
        # print(f"validTargetDir : {validTargetDir}")

        if directory == ".":
            print("Result for current directory:")
        else:
            print(f"Result for '{directory}' directory:")

        if not validTargetDir:
            return f'\tError: Cannot list "{directory}" as it is outside the permitted working directory'
    except Exception as e:
        return f"\tError: {e}"

    listdir(targetDir)


def listdir(path):
    validContents = os.listdir(path)

    for cont in validContents:
        try:
            print(
                f"\t- {cont}: file_size={os.path.getsize(os.path.join(path, cont))} bytes, is_dir={os.path.isdir(os.path.join(path, cont))}"
            )
        except Exception as e:
            return f"\tError: {e}"

    print("\n")


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
