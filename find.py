import os

def find_file(filename, root="D:/"):
    for dirpath, dirnames, filenames in os.walk(root):
        if filename in filenames:
            print(os.path.join(dirpath, filename))

find_file("model.pth", "D:/")  # 또는 "D:/"
find_file("vocab.json", "D:/")
find_file("speakers_xtts.pth", "D:/")
