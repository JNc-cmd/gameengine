import frameclassinfo as frameclassinfo
import _start_frame
import _middle_frame
import _end_frame
#trying out dop insted of oop (for the game engine, but it is not working out so well, so i am going to switch back to oop, 
# but i will keep the dop code here for reference)
#left the peratheses on top because what the ai wrote was actualy funny so there you go
class game:
    def __init__(self,pgd,images):
        self.frameclassinfo = frameclassinfo.frameclassinfo(pgd,images)
        self.start_frame = _start_frame.start_frame(self.frameclassinfo.startframe_code_run)
        self.middle_frame = _middle_frame.middle_frame(self.frameclassinfo.middle_frames)
        self.end_frame = _end_frame.end_frame(self.frameclassinfo.end_frame)
    def run(self):
        self.start_frame.run()
        self.middle_frame.run()
        self.end_frame.run()
        