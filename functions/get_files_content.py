from config import *
import os

def get_file_content(working_directory, file_path):
    try:
        combined = os.path.abspath(os.path.join(working_directory, file_path))

        if not combined.startswith(os.path.abspath(working_directory)):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(combined):
            f'Error: File not found or is not a regular file: "{file_path}"'
        
        file_content_string = ""
        
        with open(combined, "r") as f:
            file_content_string = f.read(MAX_CHARS)
        
        return file_content_string
        
    except Exception as e:
        return f"Error: {e}"
    
if __name__ == "__main__":
    output = get_file_content("calculator","lorem.txt")
    print(output)