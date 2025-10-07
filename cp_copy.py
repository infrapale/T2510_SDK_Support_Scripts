import shutil
import os

import sys

def copy_folder_from_circuitpython(src_folder, dst_folder):
    """
    Copies the selected folder from a CircuitPython device to a given folder on the hard disk.

    Args:
        src_folder (str): Path to the folder on the CircuitPython device (e.g., 'E:/my_folder').
        dst_folder (str): Path to the destination folder on the hard disk (e.g., 'C:/Users/Me/Documents/my_folder_copy').
    """
    if not os.path.exists(src_folder):
        raise FileNotFoundError(f"Source folder '{src_folder}' does not exist.")
     (src_folder, dst_folder)

# Example usage:
# copy_folder_from_circuitpython('E:/my_folder', 'C:/Users/Me/Documents/my_folder_copy')


def main():
    # Check if arguments are provided
    if len(sys.argv) < 3:
        print("Usage: python cpy_copy.py <source> <target>")
        sys.exit(1)

    # Print all arguments
    print("Arguments passed:", sys.argv[1:])  # Exclude script name

    # Example: Access specific arguments
    #first_arg = sys.argv[1]
    #print("First argument:", first_arg)

    copy_folder_from_circuitpython(sys.argv[1], sys.argv[2])

if __name__ == "__main__":
    main()


