import entity
class entity_manager:
    def __init__(self, name:str, entitys:list[entity.entity]):
        self.name = name
        self.entities = entitys
    def run_entitys(self):
        if self.entities:
            for entity in self.entities:
                entity.run_systems()
    