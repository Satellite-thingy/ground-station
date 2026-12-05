import comm_module as comm # unfinished for now, replace with actual file name later when available.
import satellite_module as satmod # same as comm module comments
import compression as comp
import json,time,os,threading,schedule
from datetime import datetime

class Scheduler:
    def __init__(self):
        print("Initializing scheduler")
        threading.Thread(target=self.check_date,daemon=True).start()
    def get_comms_info(self,info):
        '''
        Retrieves communication info with the satellite such as time of next passage in a json file format.
        '''
        self.save_comms_data(info)

    def send_info_comms(self,info):
        '''
        Gives the comm module information in the format of a json file. Examples of information: path of the new, compressed image that is located in storage.
        '''
        info = json.dumps(info)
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

    def send_info_satmod(self,info):
        info = info.dumps()
        satmod.upload(info)

    def ping(self):
        '''Returns True if this script is active'''
        return 1
    
    def check_health(self):
        '''
        Pings every module to see if they are active and returns a string that displays which one of them are active/inactive
        '''
        comms_check = comm.ping()
        sat_check = satmod.ping()
        comp_check = comp.ping()
        return f"Comms module status: {comms_check}, Satellite module status: {sat_check}, Compression active status: {comp_check}"
    
    def check_date(self):
        schedule.every(1).minutes(self.check_dates)

    def check_dates(self):
        with open('comms_info.json','r') as f:
            s = f.read()
            data = json.loads(s)
        for dt in data:
            result = around_current_date(dt['date'],10)
            if result[0]:
                print(f" {dt['name']} is passing over {dt['location']} in {result[1]} minutes")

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

def around_current_date(date,difference):
    ''' Return true if the date specified is in the difference in minutes'''
    diff = date - datetime.now()
    return (0 <= diff < difference,diff) #TODO fix for current timezone and make date and datetime compatible

scheduler = Scheduler()