from __future__ import annotations
from dataclasses import dataclass
from abc import ABC, abstractmethod # Abstract Base Class
import math
from PIL import Image
import numpy as np

RED = (1, 0, 0)
GREEN = (0, 1, 0)
BLUE = (0, 0, 1)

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
        result = float(self.x*vect.x + self.y*vect.y + self.z*vect.z)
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
        return (normal * (2 * (self @ normal))) - self
    


DEBUGpixcount = 1
class ColourRGB:
    def __init__(self, colour: Vect3D | tuple[float, float, float]):
        if isinstance(colour, Vect3D):
            self.colour_vect = colour
        else:
            self.colour_vect = Vect3D(*colour)

    def __add__(self, colour: ColourRGB):
        return ColourRGB(self.colour_vect + colour.colour_vect)
    
    # def __iadd__(self, colour: ColourRGB):
    #     self = ColourRGB(self.colour_vect + colour.colour_vect)
    #     return self

    # def __mul__(self, scalar: float | int): # Ideally we want to get rid of int
    #     return ColourRGB(self.colour_vect * scalar)

    # def __mul__(self, colour: ColourRGB):   # Can't overload the same magic operator in a single class!!!!!
    #     return ColourRGB(self.colour_vect.scale_comps(colour.colour_vect))
    # Fix - lumped into a single method
    def __mul__(self, other: int | float | ColourRGB):
        if isinstance(other, (int, float)):
            return ColourRGB(self.colour_vect * other)
        elif isinstance(other, ColourRGB):
            return ColourRGB(self.colour_vect.scale_comps(other.colour_vect))
        else:   # Redundant code - just for type hints
            return ColourRGB(self.colour_vect)


    def to_RGB(self):   #Basic
        #self.colour_vect = self.colour_vect.normalise() # Added normalisation - may not be the best as it is done relative to each pixels
        #self = self * 10000 # As comps are quite small
        r = int(max(0,min(1, self.colour_vect.x)) * 255)
        g = int(max(0,min(1,self.colour_vect.y)) * 255)
        b = int(max(0,min(1,self.colour_vect.z)) * 255)
        # a = 255
        # global DEBUGpixcount
        # print(DEBUGpixcount)
        # DEBUGpixcount += 1
        # print(r,g,b)
        return (r,g,b)

    def to_RGBA(self):
        r,g,b = self.to_RGB()
        return (r,g,b,255)

    def __repr__(self):
        return f"({self.colour_vect.x}, {self.colour_vect.y}, {self.colour_vect.z})"


class LightSource:
    def __init__(self, intensity: float, colour: ColourRGB, position: Vect3D):
        self.intensity = intensity
        self.colour = colour
        self.position = position

    def calc_intensity_isl(self, point: Vect3D) -> ColourRGB:
        dist = (self.position - point).magnitude
        return self.colour * float(self.intensity / (4 * math.pi * dist ** 2))


@dataclass
class Material:
    k_d: float
    k_s: float
    n_s: int


class VectShape(ABC):    # Abstract class
    @abstractmethod
    def __init__(self, material: Material, colour: ColourRGB):
        self.material = material
        self.colour = colour    # Diffuse colour of the object

    @abstractmethod
    def calc_intersection_with_line(self, line: VectLine):
        pass

    @abstractmethod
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
        a = line.dirvect @ line.dirvect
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
        return (point - self.centre).normalise()  # This way around is correct. We want a vector from the centre (A) to the point (B), so The vector A -> B is mathematically (B - A)


class VectPlane(VectShape):
    def __init__(self, norm: Vect3D, dist: float, material: Material, colour: ColourRGB):
        self.norm = norm.normalise()    # Normal (unit) vector to the plane - normalised just to make sure! Pointing away from the plane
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



class Screen:   # Rectangular screen aligned to x and y axes
    def __init__(self, width_px: int = 1000, height_px: int = 1000, width_v: float = 2.0, height_v: float = 2.0, centre: Vect3D = Vect3D(0, 0, 0)):
        # Width and height of screen in pixels.
        self.width_px = width_px
        self.height_px = height_px

        # Width and height of screen in coordinate space.
        self.width_v = width_v
        self.height_v = height_v

        # Coordinates of screen centre.
        self.centre = centre

        # Calculate width and height of each pixel.
        self.pix_width = width_v / width_px
        self.pix_height = height_v / height_px

        # Calculate position of bottom-left corner:
        self.bottom_left = self.centre - Vect3D(width_v / 2, height_v / 2, 0)

    
    def calc_points(self):
        # Central points of each pixel in the screen
        # List comprehension - become more familiar with this!
        # Bottom-left -------> then up

        points = [[self.bottom_left + Vect3D((column+0.5) * self.pix_width, (row+0.5) * self.pix_height, 0)
                   for column in range(self.width_px)]
                     for row in range(self.height_px)]
        return points
    
    # Where should I put this (no self?)? Need to add calc_points within this
    # Render class/method
    @staticmethod
    def calc_rays_through_points(points: list[list[Vect3D]], cpos: Vect3D) -> list[list[VectLine]]:   # Note that the camera pos is defined separate to the origin
        rays = [[(VectLine(cpos, (point-cpos))) for point in row] for row in points]
        return rays

@dataclass
class RayCastData:
    distance: float
    object: VectShape
    intersection: Vect3D
    normal: Vect3D

class Scene:
    def __init__(self, screen: Screen, camerapos: Vect3D, vectobjects: list[VectShape], lightsources: list[LightSource], ambient_colour: ColourRGB):
        self.screen = screen
        self.camerapos = camerapos
        self.vectobjects = vectobjects
        self.lightsources = lightsources
        self.rays = screen.calc_rays_through_points(screen.calc_points(), camerapos)
        self.ambient_colour = ambient_colour    # Does this vary with distance?

    def find_closest_object(self, ray: VectLine):
        closest_ray_data = RayCastData(math.inf, None, None, None)
        for obj in self.vectobjects:
            intersection = obj.calc_intersection_with_line(ray)
            if intersection is not None:
                distance = (intersection - ray.cposvect).magnitude
                if distance < closest_ray_data.distance:
                    closest_ray_data = RayCastData(distance, obj, intersection, obj.calc_normal_to_point(intersection))
        return closest_ray_data


class Renderer:
    @staticmethod
    def illuminate_point(scene: Scene, object: VectShape, intersection: Vect3D, normal: Vect3D, camerapos: Vect3D):
        ambient_comp = object.colour * scene.ambient_colour
        diffuse_comp = ColourRGB((0,0,0)) # Initially set both to black
        specular_comp = ColourRGB((0,0,0))
        for lightsource in scene.lightsources:
            # Defining intermediary variables to make it easier to follow
            intensity = lightsource.calc_intensity_isl(intersection)
            k_d = object.material.k_d
            k_s = object.material.k_s
            n_s = object.material.n_s
            l_hat = (lightsource.position - intersection).normalise()   # Incident light ray (normalised)
            r_hat = l_hat.reflect_in_normal(normal) # Reflected light ray
            v_hat = (camerapos - intersection).normalise()  # Vector from camera to intersection point
            # diffuse_comp += (object.colour * lightsource.calc_intensity_isl(intersection) * 
            #                                  (object.material.k_d * 
            #                                  max(0, (normal @ (lightsource.position - intersection).normalise())))) # max to handle for when the lightsource does not illuminate the object (i.e. it's behind it)
            
            # specular_comp += (lightsource.colour * lightsource.calc_intensity_isl(intersection) * 
            #                                        (object.material.k_s * 
            #                                        max(0, ((lightsource.position - intersection).normalise().reflect_in_normal(normal) @ 
            #                                                (camerapos - intersection).normalise())**object.material.n_s)))
            diffuse_comp = diffuse_comp + (object.colour * intensity) * (k_d * max(0.0, (normal @ l_hat)))
            specular_comp = specular_comp + (lightsource.colour * intensity) * (k_s * max(0.0, (r_hat @ v_hat))**n_s)
        # For now - change when shadows are introduced
        # print(f"{diffuse_comp=}")
        # print(f"{specular_comp=}")
        # print(f"Overall lighting:{ambient_comp + diffuse_comp + specular_comp}")
        return ambient_comp + diffuse_comp + specular_comp
    
    @staticmethod
    def traceray(scene: Scene, ray: VectLine):     # For a single ray
        raycastdata = scene.find_closest_object(ray)
        if raycastdata.object is not None:
            colour = Renderer.illuminate_point(scene, raycastdata.object, raycastdata.intersection, raycastdata.normal, scene.camerapos)
            return colour
        return scene.ambient_colour # If ray does not intersect with an object

    @staticmethod
    def render(scene: Scene, filename: str):
        colours = [[Renderer.traceray(scene, point).to_RGB() for point in rayrow] for rayrow in scene.rays]
        # Convert list to NumPy array and convert to image using Pillow. np.flipud is used as a temporary workaround to flip this bottom-left -> top-right matrix to being top-left -> bottom-right matrix instead.
        coloursarray = np.flipud(np.asarray(colours, dtype=np.uint8))

        output = Image.fromarray(coloursarray)
        output.save(filename)






# print("Testing")
# cr1 = VectLine(Vect3D(5,5,2), Vect3D(0,1,1))
# s1 = VectSphere(Vect3D(5,5,5), 4)
# print(s1.calc_intersection_with_line(cr1))

# screen1 = Screen(Vect3D(-1,1,0), Vect3D(1,-1,0), 0.002)
# print(sum([len(l) for l in screen1.calc_points()]))

outputFilename = "test.png"
screen1 = Screen(
    width_px=200,
    height_px=200
) # Default values for the rest are suitable for now.

cameraPos = Vect3D(0,0,-0.5)

objects: list[VectShape] = [
    VectSphere(
        centre=Vect3D(0,0,3), 
        radius=2, 
        material=Material(
            k_d=0.5,
            k_s=0.4,
            n_s=3
            ), 
        colour=ColourRGB(RED)
    ),
    VectPlane(
        norm=Vect3D(-1,1,0),
        dist=5,
        material=Material(
            k_d=0.4,
            k_s=0.6,
            n_s=3
        ),
        colour=ColourRGB((0.2,0.75,0.8))
    )
]

lightSources: list[LightSource] = [
    LightSource(
        intensity=500.0, 
        colour=ColourRGB(GREEN), 
        position=Vect3D(0,5,1)
    ),
]

scene1 = Scene(
    screen=screen1,
    camerapos=cameraPos,
    vectobjects=objects, 
    lightsources=lightSources, 
    ambient_colour=ColourRGB((0.1,0.1,0.1)),
)

Renderer.render(scene1, outputFilename)

# # DEBUGGING
# lightsource1 = LightSource(1.0, ColourRGB(Vect3D(0,1,0)), Vect3D(0,5,3))
# print(lightsource1.calc_intensity_isl(Vect3D(0,0,3)))