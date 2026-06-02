# 2.) Vector Shapes implementation: Material; VectLine, VectSphere, VectPlane - using inheritance
from __future__ import annotations
from dataclasses import dataclass
from abc import ABC, abstractmethod
import math

from Modules.CoreClasses import Vect3D, ColourRGB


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