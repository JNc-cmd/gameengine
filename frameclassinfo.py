import startframe_code_run
import entity_manager
import entity
import end_frame_coderun 
import dataclassinfo
class frameclassinfo:
    def __init__(self):
        dci = dataclassinfo.dataclassinfo()
        self.startframe_code_run = startframe_code_run.startframe_code_run([
            
        ])
        self.middle_frames = [
            entity_manager.entity_manager("world",[
                entity.entity(1,"player",[
                    
                ],dci)]
            )
        ]
        
        self.end_frame = end_frame_coderun.endframe_code_run([
            
        ])