import os
import shutil

def organize_files(folder_path):
    videos_folder = os.path.join(folder_path, 'videos')
    photos_folder = os.path.join(folder_path, 'photos')

    os.makedirs(videos_folder, exist_ok=True)
    os.makedirs(photos_folder, exist_ok=True)

    video_extensions = {'.mp4', '.avi', '.mov', '.mkv'}
    photo_extensions = {'.jpg', '.jpeg', '.png', '.gif'}

    files = os.listdir(folder_path)

    for file in files:
        file_name, file_extension = os.path.splitext(file)
        file_extension = file_extension.lower()

        if file_extension in video_extensions:
            old_path = os.path.join(folder_path, file)
            new_path = os.path.join(videos_folder, file)
            shutil.move(old_path, new_path)
            print(f"Moved video '{file}' to '{videos_folder}'")
        elif file_extension in photo_extensions:
            old_path = os.path.join(folder_path, file)
            new_path = os.path.join(photos_folder, file)
            shutil.move(old_path, new_path)
            print(f"Moved photo '{file}' to '{photos_folder}'")

if __name__ == "__main__":
    folder_path = 'path/to/your/folder'  
    organize_files(folder_path)
