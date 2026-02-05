class camera:
    def __init__(self,camera_quality):
        self.camera_quality=camera_quality
    def display_camera_details(self):
        print("camera_quality-",self.camera_quality) 
class musicplayer:
    def __init__(self,sound_quality):
        self.sound_quality=sound_quality
    def display_sound_details(self):
        print("sound_quality-",self.sound_quality) 
class smartphone(camera,musicplayer):
    def __init__(self,camera_quality,sound_quality,brand):
        camera.__init__(self,camera_quality)
        musicplayer.__init__(self,sound_quality) 
        self.brand=brand
    def display_smartphone_details(self):
        self.display_camera_details()
        self.display_sound_details()
        print("brnad-",self.brand) 
obj=smartphone("samsung","108 mp",'atmos') 
obj.display_smartphone_details()                