import os

def list_directory_contents(dir_path='.'):
    """Prints all entries in the directory given by dir_path."""
    try:
        entries = os.listdir(dir_path)           # get list of file/dir names
    except FileNotFoundError:
        print(f"Error: The directory '{dir_path}' does not exist.")
        return
    except NotADirectoryError:
        print(f"Error: '{dir_path}' is not a directory.")
        return
    except PermissionError:
        print(f"Error: Permission denied to access '{dir_path}'.")
        return

    print(f"Contents of directory '{dir_path}':")
    for entry in entries:
        print(entry)

if __name__ == '__main__':
    # you can pass a path. By default it uses current directory
    list_directory_contents('/videos to edit')
