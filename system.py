import componet as componet
class system:
    def __init__(self, name:str,componet_type:str):
        self.name = name
        self.componet_type = componet_type
        
    def run(self, data:componet.componet):
        self.data = data
        