from __future__ import annotations
from dataclasses import dataclass
from abc import ABC, abstractmethod # Abstract Base Class
import math
from PIL import Image
import numpy as np

# Made colours slightly less harsh
RED = (1, 0.2, 0.2)
GREEN = (0.2, 1, 0.2)
BLUE = (0.2, 0.2, 1)


BOUNCES = 5

#type RGBTuple = tuple[int, int, int] # To make it clear what is returned by to_RGB() - REQUIRES Python 3.12+
#type VectTuple = tuple[float, float, float] # Tuple representation of a vector. - REQUIRES Python 3.12+

class Vect3D:
    def __init__(
            self, 
            x: float,
            y: float, 
            z: float
        ): # Change to just (x,y,z)?
        
        # Note that components can be floats
        self.x = x
        self.y = y
        self.z = z
        # Might make the parameters a component list
        self.components: tuple[float, float, float] = (self.x, self.y, self.z)
        self.magnitude: float = math.sqrt(self.x**2 + self.y**2 + self.z**2)   # Changed from method to attribute

    def __add__(self, vect: Vect3D) -> Vect3D:
        return Vect3D(self.x+vect.x, self.y+vect.y, self.z+vect.z)
    
    def __sub__(self, vect: Vect3D) -> Vect3D:
        return Vect3D(self.x-vect.x, self.y-vect.y, self.z-vect.z)
    
    def __matmul__(self, vect: Vect3D) -> float: # Dot product
        return float(self.x*vect.x + self.y*vect.y + self.z*vect.z)
    
    def __mul__(self, scalar: float) -> Vect3D:
        return Vect3D(self.x*scalar, self.y*scalar, self.z*scalar)
    
    # Raises a vector's components each to the power specified by scalar.
    def __pow__(self, scalar: float) -> Vect3D:
        return Vect3D(self.x ** scalar, self.y ** scalar, self.z ** scalar)
    
    def scale_comps(self, vect: Vect3D) -> Vect3D:
        return Vect3D(self.x*vect.x, self.y*vect.y, self.z*vect.z)
    
    def __repr__(self) -> str:
        return f"Vect3D: {self.components}"

    def normalise(self) -> Vect3D:
        return self * (1/self.magnitude)
    
    # Involving only direction-based vectors - all pre-normalised
    # Incident ray is pointing away from point
    def reflect_in_normal(self, normal: Vect3D) -> Vect3D:
        return (normal * (2 * (self @ normal))) - self
    


class Matr3D:
    def __init__(self, matrix: np.ndarray):
        # Represent as a 2D 3x3 array (using NumPy)
        self.m = matrix # Or should I convert to a numpy array here? (Abstraction)
    
    # List comprehensions for all of this!!!
    def __add__(self, matr: Matr3D) -> Matr3D:
        return Matr3D(np.array([
            [self.m[0][0]+matr.m[0][0], self.m[0][1]+matr.m[0][1], self.m[0][2]+matr.m[0][2]],
            [self.m[1][0]+matr.m[1][0], self.m[1][1]+matr.m[1][1], self.m[1][2]+matr.m[1][2]],
            [self.m[2][0]+matr.m[2][0], self.m[2][1]+matr.m[2][1], self.m[2][2]+matr.m[2][2]]
        ]))
    
    def __sub__(self, matr: Matr3D) -> Matr3D:
        return Matr3D(np.array([
            [self.m[0][0]-matr.m[0][0], self.m[0][1]-matr.m[0][1], self.m[0][2]-matr.m[0][2]],
            [self.m[1][0]-matr.m[1][0], self.m[1][1]-matr.m[1][1], self.m[1][2]-matr.m[1][2]],
            [self.m[2][0]-matr.m[2][0], self.m[2][1]-matr.m[2][1], self.m[2][2]-matr.m[2][2]]
        ]))

    def __matmul__(self, matr: Matr3D) -> Matr3D:   # For matrix composition
        return Matr3D(np.array([
            [self.m[0][0]*matr.m[0][0] + self.m[0][1]*matr.m[1][0] + self.m[0][2]*matr.m[2][0], 
             self.m[0][0]*matr.m[0][1] + self.m[0][1]*matr.m[1][1] + self.m[0][2]*matr.m[2][1], 
             self.m[0][0]*matr.m[0][2] + self.m[0][1]*matr.m[1][2] + self.m[0][2]*matr.m[2][2]],

            [self.m[1][0]*matr.m[0][0] + self.m[1][1]*matr.m[1][0] + self.m[1][2]*matr.m[2][0], 
             self.m[1][0]*matr.m[0][1] + self.m[1][1]*matr.m[1][1] + self.m[1][2]*matr.m[2][1], 
             self.m[1][0]*matr.m[0][2] + self.m[1][1]*matr.m[1][2] + self.m[1][2]*matr.m[2][2]],

            [self.m[2][0]*matr.m[0][0] + self.m[2][1]*matr.m[1][0] + self.m[2][2]*matr.m[2][0], 
             self.m[2][0]*matr.m[0][1] + self.m[2][1]*matr.m[1][1] + self.m[2][2]*matr.m[2][1], 
             self.m[2][0]*matr.m[0][2] + self.m[2][1]*matr.m[1][2] + self.m[2][2]*matr.m[2][2]]
        ]))

    def __mul__(self, vect: Vect3D) -> Vect3D:  # For applying a matrix onto a vector
        return Vect3D(
            self.m[0][0]*vect.x + self.m[0][1]*vect.y + self.m[0][2]*vect.z,
            self.m[1][0]*vect.x + self.m[1][1]*vect.y + self.m[1][2]*vect.z,
            self.m[2][0]*vect.x + self.m[2][1]*vect.y + self.m[2][2]*vect.z
        )
    
    def inverse(self) -> Matr3D:
        pass



class ColourRGB:
    # By default, assume we want sRGB colours (i.e. ones intuitive for us, where 0.5 means halfway between black and white).
    # These colours have to be inverse gamma-corrected to be converted to linear colours for mathematical manipulation.
    def __init__(self, colour: Vect3D | tuple[float, float, float], is_srgb: bool = True, gamma: float = 2.2):
        base_vect: Vect3D = colour if isinstance(colour, Vect3D) else Vect3D(*colour)
        
        if is_srgb:
            self.colour_vect = base_vect ** gamma
        else:
            self.colour_vect = base_vect


    def __add__(self, colour: ColourRGB) -> ColourRGB:
        return ColourRGB(self.colour_vect + colour.colour_vect, is_srgb=False) # Set is_srgb=False since we linearise the colour in the constructor.
    

    def __mul__(self, other: int | float | ColourRGB) -> ColourRGB:
        if isinstance(other, (int, float)):
            return ColourRGB(self.colour_vect * other, is_srgb=False) # Set is_srgb=False since we linearise the colour in the constructor.
    
        # By this point in the code, it must be a ColourRGB object.
        return ColourRGB(self.colour_vect.scale_comps(other.colour_vect), is_srgb=False)


    def to_RGB(self, gamma: float = 2.2) -> tuple[int, int, int]: # Added gamma correction for more accurate translation to display colours.
        # First, clamp linear components to the range [0, 1]
        r_linear = max(0.0, min(1.0, self.colour_vect.x))
        g_linear = max(0.0, min(1.0, self.colour_vect.y))
        b_linear = max(0.0, min(1.0, self.colour_vect.z))

        # Raise the linear RGB values to the power of 1 / gamma (gamma correction)
        # 2.2 is a standard value for gamma
        inv_gamma = 1.0 / gamma
        r_gamma = r_linear ** inv_gamma
        g_gamma = g_linear ** inv_gamma
        b_gamma = b_linear ** inv_gamma

        # Scale to 0-255 and convert to integer
        r = int(r_gamma * 255)
        g = int(g_gamma * 255)
        b = int(b_gamma * 255)

        return (r, g, b)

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
    k_r: float = 0.5  # Reflections



class VectShape(ABC):    # Abstract class
    @abstractmethod
    def __init__(self, material: Material, colour: ColourRGB):
        self.material = material
        self.colour = colour    # Diffuse colour of the object

    @abstractmethod
    def calc_intersection_with_line(self, line: VectLine) -> Vect3D | None:
        pass

    @abstractmethod
    def calc_normal_to_point(self, point: Vect3D):
        pass

@dataclass
class VectLine:
    point_vect: Vect3D
    dir_vect: Vect3D


class VectSphere(VectShape):
    def __init__(self, centre: Vect3D, radius: float, material: Material, colour: ColourRGB):
        self.centre = centre
        self.radius = radius
        super().__init__(material, colour)

    
    def calc_intersection_with_line(self, line: VectLine) -> Vect3D | None:
        vect_oc: Vect3D = line.point_vect - self.centre # The vector O->C is reused, so calculate it once.
        
        a: float = line.dir_vect @ line.dir_vect
        b: float = 2 * (line.dir_vect @ vect_oc)
        c: float = (vect_oc @ vect_oc) - self.radius**2
        
        discriminant = b**2 - 4 * a * c
        
        if discriminant < 0:
            return None
            
        sqrt_disc = math.sqrt(discriminant) # Avoid taking repeated square roots.
        
        # Check the smaller root (closest intersection) first
        s = (-b - sqrt_disc) / (2*a)
        if s < 0:
            # Fall back to the larger root (inside the object) if the closest intersection is behind the camera.
            s = (-b + sqrt_disc) / (2*a)
            if s < 0:
                return None # Object is entirely behind the camera
                
        return line.point_vect + line.dir_vect * s

    def calc_normal_to_point(self, point: Vect3D) -> Vect3D:
        return (point - self.centre).normalise()  # This way around is correct. We want a vector from the centre (A) to the point (B), so The vector A -> B is mathematically (B - A)


class VectPlane(VectShape):
    def __init__(self, normal: Vect3D, dist: float, material: Material, colour: ColourRGB):
        self.normal = normal.normalise()    # Normal (unit) vector to the plane - normalised just to make sure! Pointing away from the plane
        self.dist = dist    # Perpendicular distance from origin to plane
        super().__init__(material, colour)
    
        
    def calc_intersection_with_line(self, line: VectLine) -> Vect3D | None:
        denominator: float = line.dir_vect @ self.normal
    
        # If the denominator is zero (or very close to it), the ray is parallel to the plane.
        if abs(denominator) < 1e-6:
            return None
            
        numerator: float = self.dist - (line.point_vect @ self.normal)
        s: float = numerator / denominator
        
        if s < 0:
            return None
            
        return line.point_vect + (line.dir_vect * s)
    
    def calc_normal_to_point(self, point: Vect3D) -> Vect3D:
        return self.normal    # Same everywhere on the plane.



class Screen:   # Rectangular screen aligned to x and y axes
    def __init__(
            self, 
            width_px: int = 1000, 
            height_px: int = 1000, 
            width_v: float = 2.0, 
            height_v: float = 2.0, 
            centre: Vect3D = Vect3D(0, 0, 0)
        ):
        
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
        self.top_left = self.centre - Vect3D(width_v / 2, -height_v / 2, 0)

    
    def calc_points(self):
        # Central points of each pixel in the screen
        # List comprehension - become more familiar with this!
        # Top-left ------> then down

        return [
            [
                self.top_left + 
                Vect3D(
                 (column+0.5) * self.pix_width, 
                 -(row+0.5) * self.pix_height, 
                 0)
                
                for column in range(self.width_px)
            ]
            for row in range(self.height_px)
        ]
    

    def calc_rays_through_points(self, camera_pos: Vect3D) -> list[list[VectLine]]:   # Note that the camera pos is defined separate to the origin
        return [
            [
                VectLine(
                    point_vect=camera_pos, 
                    dir_vect=COBMATRIX * (point-camera_pos) # Adding change of basis here!
                ) 
                
                for point in row
            ]
            for row in self.calc_points()
        ]

# Defining change of basis (rotation) matrices - should I move them into the screen class?
THETA_LR: float = 15    # in degrees
THETA_UD: float = 25   # in degrees
T_LR: float = THETA_UD * math.pi / 180  # in radians
T_UD: float = THETA_LR * math.pi / 180  # in radians
LRMATRIX: Matr3D = Matr3D(np.array([[math.cos(T_LR), 0, math.sin(T_LR)],
                                    [0, 1, 0],    
                                    [-math.sin(T_LR), 0, math.cos(T_LR)]]))
UDMATRIX: Matr3D = Matr3D(np.array([[1, 0, 0],
                                    [0, math.cos(T_UD), math.sin(T_UD)],
                                    [0, -math.sin(T_UD), math.cos(T_UD)]]))
COBMATRIX: Matr3D = LRMATRIX @ UDMATRIX # Final composed matrix


@dataclass
class IntersectionData:
    distance: float
    object: VectShape
    intersection: Vect3D
    normal: Vect3D

class Scene:
    def __init__(
            self, 
            screen: Screen, 
            camera_pos: Vect3D, 
            vect_objects: list[VectShape], 
            light_sources: list[LightSource], 
            ambient_colour: ColourRGB
        ):
        
        self.screen = screen
        self.camera_pos = camera_pos
        self.vect_objects = vect_objects
        self.light_sources = light_sources
        self.rays = screen.calc_rays_through_points(camera_pos)
        self.ambient_colour = ambient_colour

    
    def find_closest_object(self, ray: VectLine) -> IntersectionData | None:
        # Package the data in a tuple, and only construct the object at the end if an intersection is found.
        closest_hit: tuple[float, VectShape, Vect3D] | None = None 
        closest_distance: float = math.inf

        for obj in self.vect_objects:
            intersection: Vect3D | None = obj.calc_intersection_with_line(ray)
            
            if intersection is not None:
                distance: float = (intersection - ray.point_vect).magnitude
                
                if distance < closest_distance:
                    closest_distance = distance
                    # Save the data, but do NOT calculate the normal yet
                    closest_hit = (distance, obj, intersection)
        
        # If this ray hits no objects, return None
        if closest_hit is None:
            return None
            
        # Unpack the data for the closest intersecting object
        dist, obj, hit_point = closest_hit
        
        # Only calculate the normal once, for the closest object, to avoid unnecessary calculation.
        return IntersectionData(
            distance=dist,
            object=obj,
            intersection=hit_point,
            normal=obj.calc_normal_to_point(hit_point)
        )


class Renderer:
    @staticmethod
    def illuminate_point(
            scene: Scene, 
            object: VectShape, 
            intersection: Vect3D, 
            normal: Vect3D, 
            camera_pos: Vect3D
        ) -> ColourRGB:

        SHADOWS = True  # Can easily turn on and off shadows as needed
        ambient_comp: ColourRGB = object.colour * scene.ambient_colour
        diffuse_comp: ColourRGB = ColourRGB((0,0,0)) # Initially set both to black
        specular_comp: ColourRGB = ColourRGB((0,0,0))
        for light_source in scene.light_sources:
            # Defining intermediary variables to make it easier to follow
            intensity: ColourRGB = light_source.calc_intensity_isl(intersection)
            k_d: float = object.material.k_d
            k_s: float = object.material.k_s
            n_s: int = object.material.n_s
            l_hat: Vect3D = (light_source.position - intersection).normalise()   # Incident light ray (normalised)
            r_hat: Vect3D = l_hat.reflect_in_normal(normal) # Reflected light ray
            v_hat: Vect3D = (camera_pos - intersection).normalise()  # Vector from camera to intersection point
            dist_to_light = (light_source.position - intersection).magnitude

            diffuse: ColourRGB = (object.colour * intensity) * (
                k_d * max(0.0, 
                        normal @ l_hat
                    )
                )
            specular: ColourRGB = (light_source.colour * intensity) * (
                k_s * max(0.0, 
                        (r_hat @ v_hat)
                    )**n_s
                )

            # Calculating shadows
            light_ray: VectLine = VectLine(point_vect=(intersection + (normal * 0.001)),  # Small offset to ensure ray doesn't intersect with itself
                                           dir_vect=l_hat)
            intersection_data = scene.find_closest_object(light_ray)

            if intersection_data is None or intersection_data.distance >= dist_to_light or SHADOWS == False:   # Adds diffuse and specular components only if light source directly shines on point
                diffuse_comp += diffuse
                specular_comp += specular

        return ambient_comp + diffuse_comp + specular_comp

    @staticmethod
    def trace_ray(scene: Scene, ray: VectLine, bounces_left: int = 0) -> ColourRGB:     # For a single ray
        intersection_data = scene.find_closest_object(ray)
        if intersection_data is None:
            return scene.ambient_colour # If ray does not intersect with an object

        direct_illumination: ColourRGB = Renderer.illuminate_point(
                scene=scene, 
                object=intersection_data.object, 
                intersection=intersection_data.intersection, 
                normal=intersection_data.normal, 
                camera_pos=scene.camera_pos
            )
        
        if bounces_left == 0:
            return direct_illumination
        else:
            reflected_ray: VectLine = VectLine(
                point_vect=intersection_data.intersection + (intersection_data.normal*0.001),
                dir_vect=(intersection_data.intersection * -1).reflect_in_normal(intersection_data.normal)
            )
            
            reflected_colour: ColourRGB = Renderer.trace_ray(scene, reflected_ray, bounces_left - 1)
            k_r: float = intersection_data.object.material.k_r
            return direct_illumination*(1-k_r) + reflected_colour*k_r

    @staticmethod
    def render(scene: Scene, filename: str) -> None:
        colours: list[list[tuple[int, int, int]]] = [
            [
                Renderer.trace_ray(scene, point, BOUNCES).to_RGB() 
                for point in rayrow
            ] 
            for rayrow in scene.rays
        ]
        
        # Convert list to NumPy array and convert to image using Pillow. np.flipud is used as a temporary workaround to flip this bottom-left -> top-right matrix to being top-left -> bottom-right matrix instead. - FIXED THIS
        coloursarray = np.asarray(colours, dtype=np.uint8)

        output = Image.fromarray(coloursarray)
        output.save(filename)



def test1(width_px: int, height_px: int) -> Scene:
    screen1 = Screen(
        width_px=width_px,
        height_px=height_px
    )

    camera_pos = Vect3D(0,0,-0.2)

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
            normal=Vect3D(-0.8,1,0),
            dist=-5,
            material=Material(
                k_d=0.4,
                k_s=0.6,
                n_s=3
            ),
            colour=ColourRGB((0.2,0.75,0.8))
        )
    ]

    light_sources: list[LightSource] = [
        LightSource(
            intensity=500.0, 
            colour=ColourRGB(GREEN), 
            position=Vect3D(0,5,1)
        ),
    ]

    return Scene(
        screen=screen1,
        camera_pos=camera_pos,
        vect_objects=objects, 
        light_sources=light_sources, 
        ambient_colour=ColourRGB((0.1,0.1,0.1)),
    )


def test_rgb_studio(width_px: int, height_px: int) -> Scene:
    screen = Screen(width_px=width_px, height_px=height_px)
    camera_pos = Vect3D(0, 0, -2)

    objects = [
        VectPlane(normal=Vect3D(0, 1, 0), dist=-1, material=Material(k_d=0.9, k_s=0.1, n_s=5), colour=ColourRGB((1.0, 1.0, 1.0))),
        VectSphere(centre=Vect3D(0, 0, 4), radius=1.5, material=Material(k_d=0.8, k_s=0.5, n_s=30), colour=ColourRGB((1.0, 1.0, 1.0))),
    ]

    light_sources = [
        LightSource(intensity=400.0, colour=ColourRGB((1.0, 0.1, 0.1)), position=Vect3D(-4, 3, 1)),
        LightSource(intensity=400.0, colour=ColourRGB((0.1, 1.0, 0.1)), position=Vect3D(4, 3, 1)),
        LightSource(intensity=300.0, colour=ColourRGB((0.1, 0.1, 1.0)), position=Vect3D(0, -0.5, 0)),
    ]

    return Scene(screen, camera_pos, objects, light_sources, ColourRGB((0.02, 0.02, 0.02)))


def test_eclipse(width_px: int, height_px: int) -> Scene:
    screen = Screen(width_px=width_px, height_px=height_px)
    camera_pos = Vect3D(0, 0, -2)

    objects = [
        VectSphere(centre=Vect3D(0, 0, 6), radius=2.5, material=Material(k_d=0.8, k_s=0.1, n_s=2), colour=ColourRGB((0.2, 0.2, 0.2))),
        VectSphere(centre=Vect3D(-1.5, 0.5, 2.5), radius=0.4, material=Material(k_d=0.9, k_s=0.1, n_s=2), colour=ColourRGB((0.8, 0.5, 0.3))),
    ]

    light_sources = [
        LightSource(intensity=5000.0, colour=ColourRGB((1.0, 0.95, 0.8)), position=Vect3D(2, 2, 15)),
        LightSource(intensity=50.0, colour=ColourRGB((0.4, 0.6, 1.0)), position=Vect3D(-2, -2, -2)),
    ]

    return Scene(screen, camera_pos, objects, light_sources, ColourRGB((0.0, 0.0, 0.0)))


def test_hallway(width_px: int, height_px: int) -> Scene:
    screen = Screen(width_px=width_px, height_px=height_px)
    camera_pos = Vect3D(0, 0, 0)

    objects = [
        VectPlane(normal=Vect3D(0, 1, 0), dist=-1, material=Material(k_d=0.7, k_s=0.5, n_s=10), colour=ColourRGB((0.4, 0.4, 0.4))),
        VectPlane(normal=Vect3D(1, 0, -0.5).normalise(), dist=-2, material=Material(k_d=0.8, k_s=0.0, n_s=1), colour=ColourRGB((0.8, 0.2, 0.2))),
        VectPlane(normal=Vect3D(-1, 0, -0.5).normalise(), dist=-2, material=Material(k_d=0.8, k_s=0.0, n_s=1), colour=ColourRGB((0.2, 0.5, 0.8))),
        VectSphere(centre=Vect3D(0, 0.5, 4), radius=1, material=Material(k_d=0.5, k_s=0.9, n_s=60), colour=ColourRGB((1.0, 0.8, 0.1))),
    ]

    light_sources = [
        LightSource(intensity=400.0, colour=ColourRGB((1.0, 0.9, 0.8)), position=Vect3D(0, 0.5, 2)),
    ]

    return Scene(screen, camera_pos, objects, light_sources, ColourRGB((0.05, 0.05, 0.05)))


def test_neon_gallery(width_px: int, height_px: int) -> Scene:
    screen = Screen(width_px=width_px, height_px=height_px, width_v=4.0, height_v=2.0)
    camera_pos = Vect3D(0, 0, -2)

    objects = [
        VectPlane(normal=Vect3D(0, 1, 0), dist=-1, material=Material(k_d=0.6, k_s=0.8, n_s=40), colour=ColourRGB((0.9, 0.9, 0.9))), # Reflective floor
        VectSphere(centre=Vect3D(-1.8, 0.0, 4.0), radius=0.85, material=Material(k_d=0.75, k_s=0.5, n_s=20), colour=ColourRGB((1.0, 0.6, 0.3))),    # Left sphere — large, matte-ish
        VectSphere(centre=Vect3D(0.2, 0.0, 3.2), radius=0.42, material=Material(k_d=0.5, k_s=0.95, n_s=90), colour=ColourRGB((0.4, 0.1, 0.9))), # Centre sphere — small, very glossy
        VectSphere(centre=Vect3D(2.3, 0.2, 5.5), radius=1.2, material=Material(k_d=0.75, k_s=0.55, n_s=25), colour=ColourRGB((0.2, 1.0, 0.35))), # Right sphere — largest, further back
    ]

    light_sources = [
        LightSource(intensity=650.0, colour=ColourRGB((1.0, 0.1, 0.75)), position=Vect3D(-5, 4, 1)),    # Magenta — upper left
        LightSource(intensity=650.0, colour=ColourRGB((0.1, 0.9, 1.0)), position=Vect3D(5, 4, 1)),  # Cyan — upper right
        LightSource(intensity=500.0, colour=ColourRGB((1.0, 0.72, 0.08)), position=Vect3D(0, 4, 0)),    # Amber — directly above, slightly forward
    ]

    return Scene(screen, camera_pos, objects, light_sources, ColourRGB((0.02, 0.02, 0.02)))


Renderer.render(test_neon_gallery(2000, 1000), "testneon_gallery-shadowshighres-withCOB.png")