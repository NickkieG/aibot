import os
schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "reads a specified files contents, returns text from said file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path":{
                    "type": "string",
                    "description": "The path it takes to get to the file needed",
                },

            },
                "required": ["file_path"],
        },
    },
}

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_abs, file_path))
        valid_target_path = os.path.commonpath([working_abs, target_path]) == working_abs
        MAX_CHARS = 10_000
        if not valid_target_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not regular file: "{file_path}"'
        with open(target_path, "r") as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += f'[...file "{file_path}" truncated at {MAX_CHARS} characters]'
            return content
    except Exception as e:
        return f"Error: {e}"
