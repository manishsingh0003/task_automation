import os
import shutil

def move_jpg_files(source_folder, destination_folder):
    # Create destination folder if it doesn't exist
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)

    # Loop through source folder
    for file in os.listdir(source_folder):
        if file.lower().endswith(".jpg"):
            src_path = os.path.join(source_folder, file)
            dst_path = os.path.join(destination_folder, file)
            shutil.move(src_path, dst_path)
            print(f"Moved: {file}")

    print("✅ All JPG files moved successfully!")

# Example usage
if __name__ == "__main__":
    move_jpg_files("source_folder", "destination_folder")
