class endframe_code_run:
    def __init__(self, list_of_python_scripts_to_run:list, pdb):
        self.list_of_python_files_to_run = list_of_python_scripts_to_run
        self.pdb = pdb
    def run(self):
        for python_file in self.list_of_python_files_to_run:
            python_file(self.pdb)