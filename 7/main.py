from ConfigManager import ConfigManager
obj = ConfigManager()
obj.set_value("name", "ali")
dic = obj.get_dic()
for i in dic:
    print(i.first, i.second)
