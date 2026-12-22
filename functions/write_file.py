import os
schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "writes contents to a given file. overwrite any content already in file within the working directory ",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "the path to the file within working_directory",
                },
                "content": {
                    "type": "string",
                    "description": "the text wanted added to the file_path",
                    },
                },

                "required": ["file_path", "content"],
            },
        },
    }
def write_file(working_directory: str, file_path: str, content: str)-> str:
    try:
        working_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_abs, file_path))
        valid_target_path = os.path.commonpath([working_abs, target_path]) == working_abs
        if not valid_target_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        parent_dir = os.path.dirname(target_path)
        os.makedirs(parent_dir, exist_ok=True)
        with open(target_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'
