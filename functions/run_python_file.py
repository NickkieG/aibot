import os
import subprocess
schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "runs the python file inside working_directory, and returns the text, errors, and an exit code.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "path to the python file, relative to the working_directory"
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "optional list of command-line arguments to pass to the script"
                },
            },
            "required": ["file_path"],
        },
    },
}
def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None)-> str:
    try:
        working_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_abs, file_path))
        valid_target_path = os.path.commonpath([working_abs, target_path]) == working_abs
        if not valid_target_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_path]
        if args:
            command.extend(args)
        completed_process = subprocess.run(command, cwd=working_abs, capture_output=True, text=True,timeout=30 )
        output= ""
        if completed_process.returncode > 0:
            output += f"process exited with code {completed_process.returncode}"
        if not completed_process.stdout and not completed_process.stderr:
            output += f"no output produced"
        else:
            output += f"STDOUT: {completed_process.stdout} STDERR: {completed_process.stderr}"
        return output
    except Exception as e:
        return f"Error: executing python file: {e}"
