# game engine

how to have systems
```
class system:
    def __init__(self, name:str):
        self.name = name
        self.needed_componets = []
        #list of indxes for needed componets
    def run(self,got_componets):
        #do some thing with these componets
        return got_componets
```
how to have components
```
import dataclasses
@dataclasses.dataclass
class componet:
    name:str
    data:object
```
    

