import math
class Vect3D:
    def __init__(self, components, lable=None):
        # Note that components can be floats
        self.x = components[0]
        self.y = components[1]
        self.z = components[2]
        # Might make the parameters a component list
        self.components = components
        self.lable = lable
    
    def magnitude(self):
        result = math.sqrt(self.x**2 + self.y**2 + self.z**2)
        return result

    def add(self, vect):    # Don't know why we can't define vect type to be Vect3D within the Vect3D class definition
        result = [self.x+vect.x, self.y+vect.y, self.z+vect.z]
        return Vect3D(result, f"sum of {self.lable} and {vect.lable}")
    
    def subtract(self, vect):
        result = [self.x-vect.x, self.y-vect.y, self.z-vect.z]
        return Vect3D(result, f"difference of {self.lable} and {vect.lable}")
    
    def dotproduct(self, vect):
        result = self.x*vect.x + self.y*vect.y + self.z*vect.z
        return result
    
    def scalar_multiply(self, scalar):
        result = [self.x*scalar, self.y*scalar, self.z*scalar]
        return Vect3D(result, f"{self.lable} multiplied by scalar {scalar}")
    
    def display(self):
        print(f"Vect3D: {self.components} - {self.lable}")
    

class vectline:
    # For each parameter, parameter name: datatype!
    def __init__(self, posvect: Vect3D, dirvect: Vect3D, lable=None):
        self.cposvect = posvect
        self.dirvect = dirvect
        self.lable = lable

class vectsphere:
    def __init__(self, centre: Vect3D, radius: float, lable=None):
        self.centre = centre
        self.radius = radius
        self.lable = lable


# Where do I put this?
def calc_intersection(line: vectline, sphere: vectsphere):
    # Quadratic formula to find scalar,s, of the exact point(s) of intersection
    a = line.dirvect.dotproduct(line.dirvect)
    b = 2*(line.dirvect.dotproduct(line.cposvect.subtract(sphere.centre)))
    c = (line.cposvect.subtract(sphere.centre)).dotproduct(line.cposvect.subtract(sphere.centre)) - sphere.radius**2
    s = None    # The scalar value
    # First we have to calculate the discriminant to deduce the number of solutions
    discriminant = b**2 - 4*a*c
    if discriminant < 0:    # No solutions
        return -10000.0   # Null value
    elif discriminant == 0: # One solution
        s = (-b - math.sqrt(discriminant)) / (2*a)
    # Redundant code as we can perform the same operation for both 1 and 2 solutions, because we ultimately need to return only 1 value of s, which is the lower value (for now)
    elif discriminant > 0:
        s1 = (-b - math.sqrt(discriminant)) / (2*a)
        s2 = (-b + math.sqrt(discriminant)) / (2*a)
        s = s1   # The lower value of s

    # Calculating the actual point (vector) of intersection
    posvec = line.cposvect.add(line.dirvect.scalar_multiply(s))
    return Vect3D(posvec.components, f"Intersection of {line.lable} and {sphere.lable}")


vect1 = Vect3D([1,63,824], "vect1")
vect2 = Vect3D([3,4,5], "vect2")
vect1.display()
vect2.display()
print(vect1.dotproduct(vect2))

cr1 = vectline(Vect3D([0,5,5]), Vect3D([1,0,0]), "CameraRayOne")
s1 = vectsphere(Vect3D([5,5,5]), 4, "SphereOne")
calc_intersection(cr1, s1).display()