# 4.) Scene - a 3D VectShape world with lighting and viewing helpers
import math
from dataclasses import dataclass

from Modules.ViewHelpers import Screen, Camera
from Modules.VectShapes import VectShape, VectLine
from Modules.CoreClasses import Vect3D, ColourRGB, LightSource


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
            camera: Camera, 
            vect_objects: list[VectShape], 
            light_sources: list[LightSource], 
            ambient_colour: ColourRGB
        ):
        
        self.screen = screen
        self.camera = camera
        self.vect_objects = vect_objects
        self.light_sources = light_sources
        # self.rays = screen.generate_rays(camera)  # No longer making this part of the scene class - rays are generated and rendered in the renderer class!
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