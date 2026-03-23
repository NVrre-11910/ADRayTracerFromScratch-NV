from __future__ import annotations
import math

class Vect3D:
    def __init__(self, x,y,z): # Change to just (x,y,z)?
        # Note that components can be floats
        self.x = x
        self.y = y
        self.z = z
        # Might make the parameters a component list
        self.components = [self.x, self.y, self.z]
        self.magnitude = math.sqrt(self.x**2 + self.y**2 + self.z**2)   # Changed from method to attribute

    def __add__(self, vect: Vect3D):
        return Vect3D(self.x+vect.x, self.y+vect.y, self.z+vect.z)
    
    def __sub__(self, vect: Vect3D):
        return Vect3D(self.x-vect.x, self.y-vect.y, self.z-vect.z)
    
    def __matmul__(self, vect: Vect3D): # Dot product
        result = self.x*vect.x + self.y*vect.y + self.z*vect.z
        return result
    
    def __mul__(self, scalar):
        return Vect3D(self.x*scalar, self.y*scalar, self.z*scalar)
    
    def __repr__(self):
        return f"Vect3D: {self.components}"

    def normalise(self):
        return self * (1/self.magnitude)
    
    # Where should I put this? For each VectShape definition? - MOVED TO Vect3D
    # Involving only direction-based vectors - all pre-normalised
    # Incident ray is pointing away from point
    def calc_reflected_ray_from_point(self, incident: Vect3D, normal: Vect3D):
        return 2*normal*(incident @ normal) - incident
    

class VectShape:
    def calc_intersection_with_line(self, line: VectLine):
        pass
    def calc_normal_to_point(self, point: Vect3D):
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
        posvec = line.cposvect + line.dirvect * s   # Defined from origin
        return posvec

    def calc_normal_to_point(self, point: Vect3D):
        return (point-self.centre).normalise()  # Specifies purely the direction



class VectPlane(VectShape):
    def __init__(self, norm: Vect3D, dist: float):
        self.norm = norm.normalise()    # Normal (unit) vector to the plane - normalised just to make sure!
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
            # print(posvec)
            return posvec
    
    def calc_normal_to_point(self, point):
        return self.norm    # Purely direction


class Screen:   # Rectangular screen aligned to x and y axes
    def __init__(self, top_left: Vect3D, bottom_right: Vect3D, pixwidth: float):
        self.top_left = top_left
        self.bottom_right = bottom_right
        self.width = bottom_right.x - top_left.x
        self.height = top_left.y - bottom_right.y
        self.top_right = top_left + Vect3D(self.width,0,0)
        self.bottom_left = bottom_right - Vect3D(self.width,0,0)
        self.pixwidth = pixwidth
        self.width_px = int(self.width / pixwidth)
        self.height_px = int(self.height / pixwidth)
    
    def calc_points(self):
        # Central points of each pixel in the screen
        # List comprehension - become more familiar with this!
        points = [[self.bottom_left + Vect3D((column+0.5), (row+0.5), 0) * self.pixwidth 
                   for column in range(self.width_px)]
                     for row in range(self.height_px)]
        return points
    
    # Where should I put this (no self?)? Need to add cal_points within this
    # Render class/method
    def calc_rays_through_points(points: list, cpos: Vect3D):   # Note that the camera pos is defined separate to the origin
        rays = []
        for point in points:
            ray = VectLine(cpos, (point-cpos))
            rays.append(ray)
        return rays
                


print("Testing")
cr1 = VectLine(Vect3D(5,5,2), Vect3D(0,1,1))
s1 = VectSphere(Vect3D(5,5,5), 4)
print(s1.calc_intersection_with_line(cr1))

screen1 = Screen(Vect3D(-1,1,0), Vect3D(1,-1,0), 0.002)
print(sum([len(l) for l in screen1.calc_points()]))