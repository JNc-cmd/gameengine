import os

class files_images:
    def __init__(self, foldertolookthrough,):
        self.foldertolookthrough = foldertolookthrough
        os.chdir(gameengine_path := os.path.dirname(os.path.abspath(__file__)))
        self.files = []
        for root, dirs, files in os.walk(self.foldertolookthrough):
            self.files.extend(files)
        self._check_files()

    def _check_files(self):
        for index, file in enumerate(self.files):
            if file.lower().endswith(".png"):
                print(f"index {index}, {file} is png")
            else:
                raise ValueError(f"index {index}, {file} is not png, only pngs allowed")
        
