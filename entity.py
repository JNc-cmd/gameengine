class entity:
    def __init__(self,id, name:str,systems:list,components:list):
        self.name = name
        self.components = components
        self.systems = systems
        self.id = id
    def run_systems(self):
        for system in self.systems:
            for component in self.components:
                if component.name == system.componet_type:
                    system.run(component)