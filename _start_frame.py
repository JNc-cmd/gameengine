import startframe_code_run
class start_frame:
    def __init__(self, imported_python_code_to_run:startframe_code_run):
        self.list_of_python_files_to_run = imported_python_code_to_run
    def run(self):
        if self.list_of_python_files_to_run:
            self.list_of_python_files_to_run.run()
    