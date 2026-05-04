# 1.) Core Classes implementations: Vect3D, Matr3D, ColourRGB, LightSource
from __future__ import annotations
import math
import numpy as np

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
    
    def cross(self, vect: Vect3D):  # Cross product
        return Vect3D(self.y*vect.z - self.z*vect.y,
                      self.z*vect.x - self.x*vect.z,
                      self.x*vect.y - self.y*vect.x)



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