import os
import subprocess

from google.genai import types


def run_python_file(working_directory, arg_file_path, args=None):
    try:
        # File validation
        workingDirAbs = os.path.abspath(working_directory)
        file_path = os.path.normpath(os.path.join(workingDirAbs, arg_file_path))

        # Validate the path is in the permitted directory
        validTargetDir = os.path.commonpath([workingDirAbs, file_path]) == workingDirAbs
        if not validTargetDir:
            return f'\tError: Cannot execute "{arg_file_path}" as it is outside the permitted working directory'

        # Validate it's a file
        if not os.path.isfile(file_path):
            return f'\tError: "{arg_file_path}" does not exist or is not a regular file'

        # File should end with .py
        if not file_path.endswith(".py"):
            return f'\tError: "{arg_file_path}" is not a Python file'

        # Build the subprocess command
        absolute_file_path = os.path.abspath(file_path)
        command = ["python", absolute_file_path]

        # Add arguments to command list
        if args is not None:
            command.extend(args)

        cmpProcess = subprocess.run(
            command,
            stderr=subprocess.PIPE,
            stdout=subprocess.PIPE,
            text=True,
            timeout=30,
        )

        returnStr = ""
        # print("\n\n\tBefore cmpProcess : ")
        # print(cmpProcess)
        # print("\n")
        if cmpProcess.returncode != 0:
            returnStr += "Process exited with code " + str(cmpProcess.returncode) + "\n"

        if len(cmpProcess.stdout) > 0:
            returnStr += "STDOUT: \n" + cmpProcess.stdout + "\n"

        if len(cmpProcess.stderr) > 0:
            returnStr += "STDERR: \n" + cmpProcess.stderr + "\n"

        if len(cmpProcess.stderr) <= 0 and len(cmpProcess.stdout) <= 0:
            returnStr += "No output produced"

        return returnStr

    except Exception as e:
        return f"\tError: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Will run a python file if it's within the working directory's children",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "arg_file_path": types.Schema(
                type=types.Type.STRING,
                description="Path for the python file to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of string arguments to pass to the Python file.",
            ),
        },
        required=["arg_file_path"],
    ),
)
