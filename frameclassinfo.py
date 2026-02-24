import startframe_code_run
import entity_manager
import entity
import end_frame_coderun 
import dataclassinfo
import startframe_functions.start as start 
import midlleclass_functions.playerbs as playerbs
import midlleclass_functions.image as image
import midlleclass_functions.camera as camera
import midlleclass_functions.velocity as velocity
import endframe_functions.end as end

class frameclassinfo:
    def __init__(self,pgd,images):
        dci = dataclassinfo.dataclassinfo(pgd,images)
        self.startframe_code_run = startframe_code_run.startframe_code_run([
            start.main.run,
        ],pgd)
        self.middle_frames = [
            entity_manager.entity_manager("world",[
                entity.entity(0,"backround",{
                    
                },dci),
                entity.entity(1,"player",[
                    playerbs.main,
                    velocity.main,
                    image.main,
                    camera.main
                ],dci),
        ])
        ]
        
        self.end_frame = end_frame_coderun.endframe_code_run([
            end.main.run,
        ],pgd)