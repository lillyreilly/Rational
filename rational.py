#Lilly Reilly Pledge

"""The rational class is used to find the sums & prodcuts of
two rational varibles"""

#creating class & establishing input parameters
class Rational:
    def __init__(self,a,b):
        self.a = a
        self.b = b
        
# used to add two different rational variables
    def add(self,r):
        num1 = self.a * r.b
        num2 = self.b * r.a
        den= self.b * r.b
        frac = (num1 +  num2)/ den
        return frac
    
# used to divide two different rational variables 
    def divide(self,r):
        num = self.a * r.b
        den = self.b * r.a
        frac = num / den
        return frac
        
# used to multiply two different rational variables
    def multiply(self,r):
        num = self.a * r.a
        den = self.b * r.b
        frac = num / den
        return frac
    
# used to subtract two different rational variables
    def subtract(self,r):
        num1 = self.a * r.b
        num2 = self.b * r.a
        den= self.b * r.b
        frac = (num1 -  num2)/ den
        return frac
    
# used to determine the numerator and denomantor
# of a rational variable
    def __str__(self):
        return '<Rational:', self.a, self.b, '>'
    
#testing code     
if __name__ == "__main__":
    p1 = Rational(1,2)
    p2 = Rational(1,2)
    
    print(p1.add(p2))
    print(p1.divide(p2))
    print(p1.multiply(p2))
    print(p1.subtract(p2))
    print(p1.__str__())
    print(p2.__str__())