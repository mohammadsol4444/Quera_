class Foo:

    def __init__(self,x=0):
        self._x = x
        
    @property
    def x(self):
        return self._x
    
    @x.setter
    def x(self,value):
        if (value >= 0):
            value = str(value)
            l = len(value)
            self._x = value[l-2:l]
            self._x = int(self._x)
        elif (value < 0):
            self._x = -1
            
p=Foo()
