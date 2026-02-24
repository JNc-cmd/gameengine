class entity:
    def __init__(self,id, name:str,systems:list,components):
        self.name = name
        self.components = components
        self.systems = systems
        self.id = id
    def run_systems(self):
        self.systems_new = []
        for system in self.systems:
            self.systems_new.append(system(self.components))
        for system in self.systems_new:
            system.run()