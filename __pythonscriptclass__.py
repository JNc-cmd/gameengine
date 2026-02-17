class pythonscriptclass:
    def __init__(self, enableordisablescrpt: bool, script):
        self.enableordisablescrpt = enableordisablescrpt
        self.script = script
    def run(self):
        return self.script()
        
            
        