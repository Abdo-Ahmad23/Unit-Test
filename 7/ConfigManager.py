def isFind(dic, key):
    for i in dic:
        if i.first == key:
            return True
        else:
            return False
class ConfigManager:
    def __init__(self):
        self.settings = {}

    def set_value(self, key, value):
        self.settings.append({key, value})

    def get_dic(self):
        return self.settings

    def add_or_update(self, key, value):
        if(isFind(self.settings, key)):
            for i in self.settings:
                if i.first == key:
                    i.second = value
        else:
            self.set_value(key, value)
