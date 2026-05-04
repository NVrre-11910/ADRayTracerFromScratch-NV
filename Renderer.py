# 5.) Renderer - renders the scene into an image
import numpy as np
from PIL import Image

from Scene import Scene
from VectShapes import VectShape, VectLine
from CoreClasses import Vect3D, ColourRGB


BOUNCES = 5 # For Renderer.trace_ray - recursive ray tracing


class Renderer: # Should I remove the class definition?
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
                camera_pos=scene.camera.position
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