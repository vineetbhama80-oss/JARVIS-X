import os

def search_and_open(filename):
    for root, dirs, files in os.walk("C:\\"):
        for file in files:
            if filename.lower() in file.lower():
                path = os.path.join(root, file)
                os.startfile(path)
                return True
    return False