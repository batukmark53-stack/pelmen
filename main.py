#class Oguretz:
   #def data(self, name, sex):
       #self.age = 7
       #print(name, "ovosh", self.age, sex)

#oguretz1 = Oguretz()
#oguretz1.data( "crack", "m")

#oguretz2 = Oguretz()
#oguretz2.data("hrus",  "w" )

#def data(name):
    #age= 6
    #print(name, "ovosh")

#a = data("dikiy ogurets")


#class Oguretz:
   #def __init__(self, name, sex):
       #self.age = 7
       #print(name, "ovosh", self.age, sex)

#oguretz1 = Oguretz("pomidor", "m")

#oguretz2 = Oguretz("perets", "w")

#class Oguretz:
    #def __init__(self, name, age):
        #self.a = name
        #self.b = age


#oguretz1 = Oguretz("ovosh", age=6)

#print(oguretz1.a)
#print(oguretz1.b)




class Car:

    def __init__(self, brand, model, year, color):
        self.brand = brand
        self.model = model
        self.year = year
        self.color = color


    def display_info(self):
        print(f"Інформація про автомобіль:")
        print(f"  Марка: {self.brand}")
        print(f"  Модель: {self.model}")
        print(f"  Рік випуску: {self.year}")
        print(f"  Колір: {self.color}")
        print("-" * 20)  # Adds a separator for better readability


car1 = Car("Toyota", "Corolla", 2022, "Сірий")
car2 = Car("Ford", "Mustang", 1969, "Червоний")
car3 = Car("Tesla", "Model 3", 2024, "Чорний")


car1.display_info()
car2.display_info()
car3.display_info()