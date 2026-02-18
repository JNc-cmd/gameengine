import entity
class entity_manager:
    def __init__(self, name:str, entitys:list[entity.entity]):
        self.entities = entitys
    def add_entity(self, entity:entity.entity):
        self.entities.append(entity)
    def remove_entity(self, entity:entity.entity):
        self.entities.remove(entity)
    def run_entitys(self):
        for entity in self.entities:
            entity.run_systems()
    