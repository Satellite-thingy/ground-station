import comm_module as comm # unfinished for now, replace with actual file name later when available.

import json,time,os

class Scheduler:
    def __init__(self):
        pass
    def get_comms_info(self,info):
        '''
        Retrieves communication info with the satellite such as time of next passage in a json file format.
        '''   
        self.save_comms_data(info)

    def give_comms_info(self):
        '''
        Gives the comm module information in the format of a json file. Examples of information: path of the new, compressed image that is located in storage.
        '''
        info = "".dumps()
        comm.upload(info)
    def save_comms_data(self,data,new=False):
        '''
        Saves the new comms data inside the comms folder. (new) parameter means save it to an incremented path.
        '''
        path = "Info/comms_info.json"
        if new:
            path = get_incremented_file_path(path)
        with open(path,'a') as f:
            f.write(data)

def get_incremented_file_path(path):
    '''
    Handles copies of same paths by giving a new path where it is incremented by one for every path. 
    This assumes that the paths follow the format (path1, path2, path3, ..)
    '''
    x = 0
    paths = os.listdir(os.path.dirname(path))
    for path in paths:
        if path[:-1] == path:
            x+=1
    return path + str(x)
    

scheduler = Scheduler()