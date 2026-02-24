class startframe_code_run:
    def __init__(self, list_of_python_scripts_to_run:list,data):
        self.list_of_python_files_to_run = list_of_python_scripts_to_run
        self.data = data
    def run(self):
        for python_file in self.list_of_python_files_to_run:
            python_file(self.data)