import os
import shutil

source_folder = "source_images"
destination_folder = "moved_images"

if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

if os.path.exists(source_folder):
    for file in os.listdir(source_folder):

        # Accept both jpg and jpeg
        if file.lower().endswith((".jpg", ".jpeg")):

            source_path = os.path.join(source_folder, file)
            destination_path = os.path.join(destination_folder, file)

            shutil.move(source_path, destination_path)
            print(file, "moved successfully")

    print("All image files moved successfully.")

else:
    print("Source folder does not exist.")