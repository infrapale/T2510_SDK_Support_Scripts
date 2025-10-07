import shutil
import os
import sys
from filecmp import cmp

# Example usage
#   source_directory = "/path/to/source"
#   destination_directory = "/path/to/destination"
#   copy_only_changes(source_directory, destination_directory)
def copy_only_changes(src, dest):
    if not os.path.exists(dest):
        os.makedirs(dest)

    for root, dirs, files in os.walk(src):
        # Create corresponding directories in destination
        relative_path = os.path.relpath(root, src)
        dest_dir = os.path.join(dest, relative_path)
        if not os.path.exists(dest_dir):
            os.makedirs(dest_dir)

        # Copy files that are new or modified
        for file in files:
            src_file = os.path.join(root, file)
            dest_file = os.path.join(dest_dir, file)

            if not os.path.exists(dest_file) or not cmp(src_file, dest_file, shallow=False):
                shutil.copy2(src_file, dest_file)
                print(f"Copied: {src_file} to {dest_file}")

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

    copy_only_changes(sys.argv[1], sys.argv[2])

if __name__ == "__main__":
    main()


