import os
import zipfile
from typing import List, Optional

def compress_file(file_path: str) -> None:
    """
    Compress a single file using ZIP.

    Args:
        file_path (str): Path to the file to be compressed.
    """
    try:
        with open(file_path, 'rb') as file:
            zip_file = zipfile.ZipFile(f'{file_path}.zip', 'w')
            zip_file.write(file)
            zip_file.close()
        print(f"Compressed {file_path} successfully.")
    except FileNotFoundError:
        print(f"{file_path} not found. Please check the path and try again.")
    except zipfile.BadZipFile:
        print(f"Failed to compress {file_path}. ZIP file already exists.")
    except Exception as e:
        print(f"An error occurred: {e}")


def compress_folder(folder_path: str) -> None:
    """
    Compress a folder using ZIP.

    Args:
        folder_path (str): Path to the folder to be compressed.
    """
    try:
        with zipfile.ZipFile(f'{folder_path}.zip', 'w') as zip_file:
            for root, dirs, files in os.walk(folder_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    rel_path = os.path.relpath(file_path, folder_path)
                    zip_file.write(file_path, rel_path)
        print(f"Compressed {folder_path} successfully.")
    except FileNotFoundError:
        print(f"{folder_path} not found. Please check the path and try again.")
    except zipfile.BadZipFile:
        print(f"Failed to compress {folder_path}. ZIP file already exists.")
    except Exception as e:
        print(f"An error occurred: {e}")


def main() -> None:
    """
    Main entry point of the script.
    """
    if __name__ == "__main__":
        # Example usage
        files_to_compress = ['example.txt', 'subfolder/example2.txt']
        folder_path = 'my_folder'

        for file in files_to_compress:
            compress_file(file)

        compress_folder(folder_path)


if __name__ == "__main__":
    main()