import os
import shutil

folder_to_track=input(f"enter your folder name")
if not os.path.exists(folder_to_track):
    print("folder not exist")
else:
    for file_name in os.listdir(folder_to_track):
        file_path = os.path.join(folder_to_track, file_name)
        print(file_name)
        file_exit = os.path.splitext(file_name)[1].lower()
        print(f'{file_name} --> {file_exit}')
        if file_exit in ['.txt', '.docx', '.doc']:
            folder_name='documents'
        elif file_exit in ['.jpg', '.jpeg', '.png']:
            folder_name='images'
        elif file_exit in ['.mp4', '.mp3']:
            folder_name='videos'
        else:
            folder_name='others'

        folder_path = os.path.join(folder_to_track, folder_name)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)


        new_path = os.path.join(folder_path, file_name)
        shutil.move(file_path,new_path)
