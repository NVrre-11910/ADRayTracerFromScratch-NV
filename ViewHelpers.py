# 3.) Viewing helper classes: Camera, Screen
import math
import numpy as np

from VectShapes import VectLine
from CoreClasses import Vect3D, Matr3D


# class Screen:   # Rectangular screen aligned to x and y axes
#     def __init__(
#             self, 
#             width_px: int = 1000, 
#             height_px: int = 1000, 
#             width_v: float = 2.0, 
#             height_v: float = 2.0, 
#             centre: Vect3D = Vect3D(0, 0, 0)
#         ):
        
#         # Width and height of screen in pixels.
#         self.width_px = width_px
#         self.height_px = height_px

#         # Width and height of screen in coordinate space.
#         self.width_v = width_v
#         self.height_v = height_v

#         # Coordinates of screen centre.
#         self.centre = centre

#         # Calculate width and height of each pixel.
#         self.pix_width = width_v / width_px
#         self.pix_height = height_v / height_px

#         # Calculate position of bottom-left corner:
#         self.top_left = self.centre - Vect3D(width_v / 2, -height_v / 2, 0)

    
#     def calc_points(self):
#         # Central points of each pixel in the screen
#         # List comprehension - become more familiar with this!
#         # Top-left ------> then down

#         return [
#             [
#                 self.top_left + 
#                 Vect3D(
#                  (column+0.5) * self.pix_width, 
#                  -(row+0.5) * self.pix_height, 
#                  0)
                
#                 for column in range(self.width_px)
#             ]
#             for row in range(self.height_px)
#         ]
    

#     def calc_rays_through_points(self, camera_pos: Vect3D) -> list[list[VectLine]]:   # Note that the camera pos is defined separate to the origin
#         return [
#             [
#                 VectLine(
#                     point_vect=camera_pos, 
#                     dir_vect=COBMATRIX * (point-camera_pos) # Adding change of basis here!
#                 ) 
                
#                 for point in row
#             ]
#             for row in self.calc_points()
#         ]

### NOT BEING USED ANYMORE :(
# Defining change of basis (rotation) matrices - should I move them into the screen class? Or create a new camera (data)class?
# Or do I move this into the render class? Probably not as this is characteristic of a camera?
# THETA_LR: float = -5    # in degrees
# THETA_UD: float = -30   # in degrees
# T_LR: float = THETA_LR * math.pi / 180  # in radians
# T_UD: float = THETA_UD * math.pi / 180  # in radians
# LRMATRIX: Matr3D = Matr3D(np.array([[math.cos(T_LR), 0, math.sin(T_LR)],
#                                     [0, 1, 0],    
#                                     [-math.sin(T_LR), 0, math.cos(T_LR)]]))
# UDMATRIX: Matr3D = Matr3D(np.array([[1, 0, 0],
#                                     [0, math.cos(T_UD), math.sin(T_UD)],
#                                     [0, -math.sin(T_UD), math.cos(T_UD)]]))
# COBMATRIX: Matr3D = LRMATRIX @ UDMATRIX # Final composed matrix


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
        
    def generate_rays(self, camera: Camera) -> list[list[VectLine]]:
        rays: list[list[VectLine]] = []
        for row in range(self.height_px):
            ray_row: list[VectLine] = []
            for col in range(self.width_px):
                u: float = ((col + 0.5)*(2/self.width_px)-1) * self.aspect_ratio
                v: float = -(row + 0.5)*(2/self.height_px)+1
                ray_dir: Vect3D = camera.get_ray_direction(u, v)
                ray = VectLine(camera.position, ray_dir)
                ray_row.append(ray)
            rays.append(ray_row)
        return rays