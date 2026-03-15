from __future__ import annotations
import math

class Vect3D:
    def __init__(self, components):
        # Note that components can be floats
        self.x = components[0]
        self.y = components[1]
        self.z = components[2]
        # Might make the parameters a component list
        self.components = components
    
    def magnitude(self):
        result = math.sqrt(self.x**2 + self.y**2 + self.z**2)
        return result

    def __add__(self, vect: Vect3D):
        result = [self.x+vect.x, self.y+vect.y, self.z+vect.z]
        return Vect3D(result)
    
    def __sub__(self, vect: Vect3D):
        result = [self.x-vect.x, self.y-vect.y, self.z-vect.z]
        return Vect3D(result)
    
    def __matmul__(self, vect: Vect3D): # Dot product
        result = self.x*vect.x + self.y*vect.y + self.z*vect.z
        return result
    
    def __mul__(self, scalar):
        result = [self.x*scalar, self.y*scalar, self.z*scalar]
        return Vect3D(result)
    
    def __repr__(self):
        return f"Vect3D: {self.components}"
    

class VectShape:
    def calc_intersection_with_line(self, line: VectLine):
        pass

class VectLine(VectShape):
    def __init__(self, posvect: Vect3D, dirvect: Vect3D):
        self.cposvect = posvect
        self.dirvect = dirvect

class VectSphere(VectShape):
    def __init__(self, centre: Vect3D, radius: float):
        self.centre = centre
        self.radius = radius
    
    # Specific to each object - polymorphism
    def calc_intersection_with_line(self, line: VectLine):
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
                s = None    # Camera is in front of object
            elif s1 < 0:
                s = s2      # Camera is in the object
            else:
                s = s1      # Camera is behind the object

        # Calculating the actual point (vector) of intersection OR None
        if s is None:
            return None
        posvec = line.cposvect + line.dirvect * s
        return Vect3D(posvec.components)

class VectPlane(VectShape):
    def __init__(self, norm: Vect3D, dist: float):
        self.norm = norm    # Normal (unit) vector to the plane
        self.dist = dist    # Perpendicular distance from origin to plane
    
    def calc_intersection_with_line(self, line: VectLine):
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
            return Vect3D(posvec.components)


class Screen:   # Rectangular screen aligned to x and y axes
    def __init__(self, top_left: Vect3D, bottom_right: Vect3D, pixwidth: float):
        self.top_left = top_left
        self.bottom_right = bottom_right
        self.width = bottom_right.x - top_left.x
        self.height = top_left.y - bottom_right.y
        self.top_right = top_left + Vect3D([self.width,0,0])
        self.bottom_left = bottom_right - Vect3D([self.width,0,0])
        self.pixwidth = pixwidth
        self.width_px = int(self.width / pixwidth)
        self.height_px = int(self.height / pixwidth)
    
    def calc_points(self):
        # Central points of each pixel in the screen
        # List comprehension - become more familiar with this!
        points = [[self.bottom_left + Vect3D([(column+0.5), (row+0.5), 0]) * self.pixwidth 
                   for column in range(self.width_px)]
                     for row in range(self.height_px)]
        return points
                


print("Testing")
cr1 = VectLine(Vect3D([5,5,2]), Vect3D([0,1,1]))
s1 = VectSphere(Vect3D([5,5,5]), 4)
print(s1.calc_intersection_with_line(cr1))

screen1 = Screen(Vect3D([-1,1,0]), Vect3D([1,-1,0]), 0.002)
print(sum([len(l) for l in screen1.calc_points()]))