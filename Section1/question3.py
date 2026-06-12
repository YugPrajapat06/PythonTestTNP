# Q3. Create a Hybrid Inheritance program: (3 Marks)
# • Father: property(), business()
# • Son(Father): study()
# • Daughter(Father): dance()
# • GrandChild(Son, Daughter): gaming()
# Create object of GrandChild and call ALL methods.

class Father:
    def property(self):
        print("Father has property")
    def business(self):
        print("Father has business")
    
class Son(Father):
    def study(self):
        print("Son is studying")
    
class Daughter(Father):
    def dance(self):
        print("Daughter is Dancing")
        
class GrandChild(Son, Daughter):
    def gamming(self):
        print("Grand Child play games")
        
        
grandChild = GrandChild()
grandChild.property()
grandChild.business()
grandChild.study()
grandChild.dance()
grandChild.gamming()