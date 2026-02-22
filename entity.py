class entity:
    def __init__(self,id, name:str,systems:list,components):
        self.name = name
        self.components = components
        self.systems = []
        print((type(systems)))
        for system in systems:
            self.systems.append(system(self.components))
        
        self.id = id
    def run_systems(self):
        for system in self.systems:
            system.run()