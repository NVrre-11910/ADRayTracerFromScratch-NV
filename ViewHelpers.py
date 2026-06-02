# 3.) Viewing helper classes: Camera, Screen
import math
import numpy as np

from VectShapes import VectLine
from CoreClasses import Vect3D, Matr3D


class Camera:
    def __init__(self, position: Vect3D, look_at: Vect3D, fov_scale: float = 1.0):
        self.position = position
        
        self.forward = (look_at - position).normalise()
        
        world_up  = Vect3D(0, 1, 0) # Assume this is the universal "up" vector in the world (regardless of camera position or orientation)
        self.right = self.forward.cross(world_up).normalise()
        
        self.up = self.right.cross(self.forward).normalise()
        
        self.fov_scale = fov_scale
        
    def get_ray_direction(self, u: float, v: float) -> Vect3D:
        # The u-v coordinates are normalised to each lie in the range [-1, 1]
        # We use them to get the direction of the line to the point on the virtual screen
        direction = self.forward + (self.right * (u * self.fov_scale)) + (self.up * (v * self.fov_scale))
        return direction.normalise()
    
    
class Screen:
    def __init__(self, width_px: int = 1000, height_px: int = 1000):
        self.width_px = width_px
        self.height_px = height_px
        
        self.aspect_ratio = width_px / height_px
    
    # Changed this from generating full rays 2D list to a single ray row - this is no longer being stored in the scene class, and is rather going to be used temporarily as part of the renderer parallel processing function
    def generate_ray_row(self, camera: Camera, rowindex: int) -> list[VectLine]:
        ray_row: list[VectLine] = []
        for col in range(self.width_px):
            u: float = ((col + 0.5)*(2/self.width_px)-1) * self.aspect_ratio
            v: float = -(rowindex + 0.5)*(2/self.height_px)+1
            ray_dir: Vect3D = camera.get_ray_direction(u, v)
            ray = VectLine(camera.position, ray_dir)
            ray_row.append(ray)
        return ray_row