from __future__ import annotations
from dataclasses import dataclass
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
    
    def scale_comps(self, vect: Vect3D):
        return Vect3D(self.x*vect.x, self.y*vect.y, self.z*vect.z)
    
    def __repr__(self):
        return f"Vect3D: {self.components}"

    def normalise(self):
        return self * (1/self.magnitude)
    
    # Where should I put this? For each VectShape definition? - MOVED TO Vect3D
    # Involving only direction-based vectors - all pre-normalised
    # Incident ray is pointing away from point
    def reflect_in_normal(self, normal: Vect3D):
        return 2*normal*(self @ normal) - self
    

class Material:
    def __init__(self, k_d, k_s, n_s):
        self.k_d = k_d
        self.k_s = k_s
        self.n_s = n_s

class VectShape:    # Abstract class
    def __init__(self, material: Material, colour: ColourRGB):
        self.material = material
        self.colour = colour    # Diffuse colour of the object

    def calc_intersection_with_line(self, line: VectLine, material: Material):
        pass
    def calc_normal_to_point(self, point: Vect3D):
        pass

class VectLine:
    def __init__(self, posvect: Vect3D, dirvect: Vect3D):
        self.cposvect = posvect
        self.dirvect = dirvect

class VectSphere(VectShape):
    def __init__(self, centre: Vect3D, radius: float, material: Material, colour: ColourRGB):
        self.centre = centre
        self.radius = radius
        super().__init__(material, colour)
    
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
    def __init__(self, norm: Vect3D, dist: float, material: Material, colour: ColourRGB):
        self.norm = norm.normalise()    # Normal (unit) vector to the plane - normalised just to make sure!
        self.dist = dist    # Perpendicular distance from origin to plane
        super().__init__(material, colour)
    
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


class LightSource:
    def __init__(self, intensity: float, colour: ColourRGB, position: Vect3D):
        self.intensity = intensity
        self.colour = colour
        self.position = position

    def calc_intensity_isl(self, point: Vect3D):
        dist = (self.position - point).magnitude
        return self.colour * (self.intensity / (4 * math.pi * (dist ** 2)))


class ColourRGB:
    def __init__(self, colour_vect: Vect3D):
        self.colour_vect = colour_vect

    def __add__(self, colour: ColourRGB):
        return ColourRGB(self.colour_vect + colour.colour_vect)

    def __mul__(self, scalar):
        return ColourRGB(self.colour_vect * scalar)
    
    def __mul__(self, colour: ColourRGB):
        return ColourRGB(self.colour_vect.scale_comps(colour.colour_vect))
    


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
    
    # Where should I put this (no self?)? Need to add calc_points within this
    # Render class/method
    def calc_rays_through_points(points: list, cpos: Vect3D):   # Note that the camera pos is defined separate to the origin
        rays = []
        for point in points:
            ray = VectLine(cpos, (point-cpos))
            rays.append(ray)
        return rays
                
@dataclass
class RayCastData():
    distance: float
    object: VectShape
    intersection: Vect3D
    normal: Vect3D

class Scene:
    def __init__(self, screen: Screen, camerapos: Vect3D, vectobjects: list, lightsources: list, ambient_colour: ColourRGB):
        self.screen = screen
        self.camerapos = camerapos
        self.vectobjects = vectobjects
        self.lightsources = lightsources
        self.rays = screen.calc_rays_through_points(screen.calc_points(), camerapos)
        self.ambient_colour = ambient_colour    # Does this vary with distance?

    def find_closest_object(self, ray: VectLine):
        closest_ray_data = RayCastData(math.inf, None, None, None)
        for object in self.vectobjects:
            intersection = object.calc_intersection_with_line(ray)
            if intersection is not None:
                distance = (intersection - ray.cposvect).magnitude
                if distance < closest_ray_data.distance:
                    closest_ray_data = RayCastData(distance, object, intersection, object.calc_normal_to_point(intersection))
        return closest_ray_data


class Renderer:
    def illuminate_point(self, scene: Scene, object: VectShape, intersection: Vect3D, normal: Vect3D, camerapos: Vect3D):
        ambient_comp = object.colour * scene.ambient_colour
        diffuse_comp, specular_comp = 0, 0
        for lightsource in scene.lightsources:
            diffuse_comp += object.colour * (lightsource.calc_intensity_isl(intersection) * object.material.k_d * max(0, (normal @ (lightsource.position - intersection).normalise()))) # max to handle for when the lightsource does not illuminate the object (i.e. it passes through it)
            specular_comp += lightsource.colour * (lightsource.calc_intensity_isl(intersection) * object.material.k_s * max(0, ((lightsource.position - intersection).normalise().reflect_in_normal(normal) @ (camerapos - intersection).normalise())**object.material.n_s))
        # For now - change when shadows are introduced
        return ambient_comp + diffuse_comp + specular_comp
    
    def traceray(self, scene: Scene, ray: VectLine):     # For a single ray
        raycastdata = scene.find_closest_object(ray)
        if raycastdata.object is not None:
            colour = self.illuminate_point(scene, raycastdata.object, raycastdata.intersection, raycastdata.normal, scene.camerapos)
            # Need to use this colour value in graphical rendering
    # Rember to add an overall render function.




print("Testing")
cr1 = VectLine(Vect3D(5,5,2), Vect3D(0,1,1))
s1 = VectSphere(Vect3D(5,5,5), 4)
print(s1.calc_intersection_with_line(cr1))

screen1 = Screen(Vect3D(-1,1,0), Vect3D(1,-1,0), 0.002)
print(sum([len(l) for l in screen1.calc_points()]))