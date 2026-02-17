import global_varibles
class frameapi_famesection:
    def __init__(self, list):
        self.list = list
    def run(self):
        if self.list:
            self._list_looper(self.list)
    def _list_looper(self,list):
        for element in list:
            try:
                self.check_if_enabled_or_disabled(element) 
            except Exception as e:
                print("Error in frameapi_famesection._list_looper: " + str(e))  
                continue
            self.check_if_enabled_or_disabled(element)
    def check_if_enabled_or_disabled(self,element):
        if element.enableordisablescrpt == True:
            retunedelmentvalue = element.run()
            self.is_list_empty(retunedelmentvalue,self.list)
    def is_list_empty(self,retuned_element_value,list):
        if list:
            list[retuned_element_value[0]].enableordisablescrpt = retuned_element_value[1]
    def turn_on_or_off(self,listofpyhtonclass_index,bool_on_or_off:bool):
        for element in self.list:
            element.changeonorff(bool_on_or_off)