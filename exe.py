from abc import ABC ,abstractmethod
import math
# exe1
class Book:
    def __init__(self,title,author,content):
        self.title=title
        self.author=author
        self.content=content
    
       
class Saved_to_list:
    def __init__(self):     
        self.book_list=[]
    def add_to_list(self,book):
        self.book_list.append(book)
 
book1=Book("a","b","c")

seve_book=Saved_to_list()

seve_book.add_to_list(book1)
# exe2
class Student:
    def __init__(self,name,grades):
        self.name=name
        self.grades=grades
    def calculate_avarge(self):
        return sum(self.grades) / len(self.grades)

class Calculate_avarge:
    def __init__(self):
        pass
    @staticmethod
    def calculate_avarge(grades):
        return sum(grades) / len(grades)
        
s=Student("a",[1,2,3,4])
calculate_avarge=Calculate_avarge
# print(calculate_avarge.calculate_avarge(s.grades))

# exe3

class Ordar:
    def __init__(self,items:list[str],tottel_price:float):
        self.items=items
        self.total_price=tottel_price
class Printer:
    def __init__(self):
        pass
    # def __str__():
    def print_invoice(self,order:Ordar):
        i=1
        for item in order.items:
            print(f'item {i} = {item} :',end=" ")
            i+=1
        print(f'totel price {order.total_price}')
        
order=Ordar(["a","b","c"],100)
printer=Printer()
order_print=(printer.print_invoice(order))

# open\closed principle

# exe1
class Shape:
    def __init__(self):
        pass
    def area():
        pass

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    def area():
        area=math.pi * (self.radius ** 2)
        return area

class Square(Shape):
    def __init__(self,side_length):
        self.side_length=side_length
    def area(self):
        area=self.side_length*self.side_length
        return(area)

class Rectangle(Shape):
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def area(self):
        area=self.length*self.width
        return(area)
# exe2
class Payment:
    def __init__(self):
        pass
    def pay(self,amount):
        print(f"pay amount of a {amount}")
    


class CreditCardPayment(Payment):
    def pay(self, amount):
        return super().pay(amount)

class PayPalPayment(Payment):
    def pay(self, amount):
        return super().pay(amount)
        
class CryptoPayment(Payment):
    def pay(self, amount):
        return super().pay(amount)

pay=CreditCardPayment()
pay1=pay.pay(100)

# exe3

class Notifier:
    def __init__(self):
        pass
    def send(self,message=None):
        print(message)

class EmailNotifier(Notifier):
    def send(self, message=None):
        return super().send(message)

class SMSNotifier(Notifier):
    def send(self, message=None):
        return super().send(message)

class PushNotifier(Notifier):
    def __init__(self):
        super().__init__()
    def send(self, message=None):
        return super().send(message)
# exe4
class BirdUnit:
    def __init__(self):
        pass
    def fly():
        print("i can fly")
class Drone(BirdUnit):
    def __init__(self):
        super().__init__()
    def fly():
        print("i cen fly")
class Tank(BirdUnit):
    def __init__(self):
        pass
    def fly():
        print("i cant fly")
    #בגלל שזה יורש פונקציה שהוא לא יכול לממש ואז דורס אותה
class GroundUnit:
    def __init__(self):
        pass
    def cent_fly(self):
        print("i cent fly")
class FlyngUnit:
    def __init__(self):
        pass
    def fly(self):
        print ("i can fly")
class Drone(FlyngUnit):
    def fly(self):
        return super().fly()
class Tank(GroundUnit):
    def cent_fly(self):
        return super().cent_fly()
# exe5
class Soldier(ABC):
    @abstractmethod
    def shoot():
        pass
    
    def navigate():
        
        pass
    def callAirSupport():
        
        pass
    
class Infantry(Soldier):
    def __init__(self):
        pass
    def shoot():
        pass
    def navigate():
        pass
class ForwardObserver(Soldier):
    def __init__(self):
        pass
    def shoot():
        pass
    def callAirSupport():
        pass
class Pilot(Soldier):
    def __init__(self):
        pass
    def callAirSupport():
        pass
#כי זה abstractmethod וזה ממש רק חלק מהפונקציות 
class Shooter:
    def __init__(self):
        pass
    def shoot():
        pass
class Navigator:
    def __init__(self):
        pass
    def navigate():
        pass
class AirSupportCaller:
    def __init__(self):
        pass
    def callAirSupport():
        pass
class Infantry(Shooter,Navigator):
    def __init__(self):
        pass
    def shoot():
        pass
    def navigate():
        pass
class ForwardObserver(Shooter,AirSupportCaller):
    def __init__(self):
        pass
    def shoot():
        pass
    def callAirSupport():
        pass
class Pilot(AirSupportCaller):
    def __init__(self):
        pass
    def callAirSupport():
        pass