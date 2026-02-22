import end_frame_coderun
class end_frame:
    def __init__(self, imported_python_code_to_run:end_frame_coderun):
        self.list_of_python_files_to_run = imported_python_code_to_run
    def run(self):
        if self.list_of_python_files_to_run:
            self.list_of_python_files_to_run.run()
    