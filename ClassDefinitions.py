from __future__ import annotations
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

    def __add__(self, vect: Vect3D):    # Don't know why we can't define vect type to be Vect3D within the Vect3D class definition
        result = [self.x+vect.x, self.y+vect.y, self.z+vect.z]
        return Vect3D(result, f"sum of {self.lable} and {vect.lable}")
    
    def __sub__(self, vect: Vect3D):
        result = [self.x-vect.x, self.y-vect.y, self.z-vect.z]
        return Vect3D(result, f"difference of {self.lable} and {vect.lable}")
    
    def __matmul__(self, vect: Vect3D): # Dot product
        result = self.x*vect.x + self.y*vect.y + self.z*vect.z
        return result
    
    def __mul__(self, scalar):
        result = [self.x*scalar, self.y*scalar, self.z*scalar]
        return Vect3D(result, f"{self.lable} multiplied by scalar {scalar}")
    
    def __str__(self):
        return f"Vect3D: {self.components} - {self.lable}"
    

class vect_shape:
    def calc_intersection_with_line(self, line: vectline):
        pass

class vectline(vect_shape):
    # For each parameter, parameter name: datatype!
    def __init__(self, posvect: Vect3D, dirvect: Vect3D, lable=None):
        self.cposvect = posvect
        self.dirvect = dirvect
        self.lable = lable

class vectsphere(vect_shape):
    def __init__(self, centre: Vect3D, radius: float, lable=None):
        self.centre = centre
        self.radius = radius
        self.lable = lable
    
    # Where do I put this?
    # Specific to each object
    def calc_intersection_with_line(self, line: vectline):
        # Quadratic formula to find scalar,s, of the exact point(s) of intersection
        a = line.dirvect @ (line.dirvect)
        b = 2*(line.dirvect @ (line.cposvect - self.centre))
        c = (line.cposvect - self.centre) @ (line.cposvect - self.centre) - self.radius**2
        s = None    # The scalar value
        # First we have to calculate the discriminant to deduce the number of solutions
        discriminant = b**2 - 4*a*c
        if discriminant < 0:    # No solutions
            s = None   # Null value
        elif discriminant == 0: # One solution
            s = (-b - math.sqrt(discriminant)) / (2*a)
            if s < 0:
                s = None
        # Redundant code as we can perform the same operation for both 1 and 2 solutions, because we ultimately need to return only 1 value of s, which is the lower value (for now)
        elif discriminant > 0:
            s1 = (-b - math.sqrt(discriminant)) / (2*a)
            s2 = (-b + math.sqrt(discriminant)) / (2*a)
            # Handling negative s values
            if s2 < 0:
                s = None
            elif s1 < 0:
                s = s2
            else:
                s = s1

        # Calculating the actual point (vector) of intersection OR None
        if s is None:
            return None
        posvec = line.cposvect + line.dirvect * s
        return Vect3D(posvec.components, f"Intersection of {line.lable} and {self.lable}")

class vectplane(vect_shape):
    def __init__(self, norm: Vect3D, dist: float, lable=None):
        self.norm = norm
        self.dist = dist
        self.lable = lable
    
    def calc_intersection_with_line(self, line: vectline):
        denominator = line.dirvect @ self.norm
        numerator = self.dist - line.cposvect @ self.norm
        if denominator == 0:
            if numerator == 0:
                return line.cposvect
            else:
                return None
        else:
            s = numerator / denominator
            posvec = line.cposvect + line.dirvect * s
            print(posvec)
            return Vect3D(posvec.components, f"Intersection of {line.lable} and {self.lable}")



cr1 = vectline(Vect3D([5,5,2]), Vect3D([0,1,1]), "CameraRayOne")
s1 = vectsphere(Vect3D([5,5,5]), 4, "SphereOne")
print(s1.calc_intersection_with_line(cr1))