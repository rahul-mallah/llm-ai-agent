import os

def get_files_info(working_directory, directory="."):
    try:
        combined = os.path.abspath(os.path.join(working_directory, directory))

        if not combined.startswith(os.path.abspath(working_directory)):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(combined):
            return f'Error: "{directory}" is not a directory'
        
        directory_list = os.listdir(combined)
        text_arr = ["Result for current directory:"]

        for content in directory_list:
            content_path = os.path.join(combined,content)
            isDirectory = os.path.isdir(content_path)
            file_size = os.path.getsize(content_path)
            text_arr.append(f"- {content}: file_size={file_size} bytes, is_dir={isDirectory}")

        return "\n".join(text_arr)
    
    except Exception as e:
        return f"Error: {e}"	 
    
if __name__ == "__main__":
    output = get_files_info("calculator","../")
    print(output)
    