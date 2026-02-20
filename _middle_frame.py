import entity_manager
class middle_frame:
    def __init__(self, entity_managers:list[entity_manager.entity_manager]):
        self.entity_managers = entity_managers
    def run(self):
        for entity_manager in self.entity_managers:
            entity_manager.run_entitys()
    