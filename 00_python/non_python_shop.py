class Chai:
    def __init__(self,sweetness,milk_level):
        self.sweetness = sweetness
        self.milk_level = milk_level

    def sip(self):
        print("sippingchai")

    def add_sugar(self,amount):  
        print("added the sugar")

m_chai = Chai(sweetness=3,milk_level=2)
m_chai.add_sugar(3)