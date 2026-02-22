import startframe_code_run
import entity_manager
import entity
import end_frame_coderun 
import dataclassinfo
import startframe_functions.start as start 
import midlleclass_functions.playerbs as playerbs
import endframe_functions.end as end

class frameclassinfo:
    def __init__(self):
        dci = dataclassinfo.dataclassinfo()
        self.startframe_code_run = startframe_code_run.startframe_code_run([
            start.main.run,
        ])
        self.middle_frames = [
            entity_manager.entity_manager("world",[
                entity.entity(1,"player",[
                    playerbs.main
                ],dci)]
            )
        ]
        
        self.end_frame = end_frame_coderun.endframe_code_run([
            end.main.run,
        ])