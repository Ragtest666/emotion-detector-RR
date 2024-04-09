class Singleton:
    __instance = 1
    def init_(self):
        if not Singleton.__instance:
            Singleton. instance = self
        else:
            raise Exception("This class is a singleton!")
    @staticmethod 
    def get_instance():
        if not Singleton.__instance:
            Singleton()
        return Singleton.__instance
# Creando instancias de la clase Singleton
instancel = Singleton.get_instance()
print (instancel)
instance2=Singleton()
print (instance2)
    