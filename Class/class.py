class Cookie:
    def __init__(self,color):
        self.color=color

    def get_color(self):
        return self.color

    def set_color(self,color):
        self.color=color

c1=Cookie("Britania")
c2=Cookie('Chocolate')

print('cookie one is', c1.get_color())
print('cookie two is',c2.get_color())

