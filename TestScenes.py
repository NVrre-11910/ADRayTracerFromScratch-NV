# 6.) Test Scenes - (AI-generated) test scenes to demonstrate capability of ray-tracer
from Modules.Scene import Scene
from Modules.ViewHelpers import Screen, Camera
from Modules.VectShapes import Material, VectShape, VectSphere, VectPlane
from Modules.CoreClasses import Vect3D, ColourRGB, LightSource


# Made colours slightly less harsh
RED = (1, 0.2, 0.2)
GREEN = (0.2, 1, 0.2)
BLUE = (0.2, 0.2, 1)


def test1(width_px: int, height_px: int) -> Scene:
    screen1 = Screen(
        width_px=width_px,
        height_px=height_px
    )

    camera: Camera = Camera(position=Vect3D(0, 0, -2), look_at=Vect3D(1.8, -1.0, 3.5), fov_scale=0.5)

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
        camera_pos=camera,
        vect_objects=objects, 
        light_sources=light_sources, 
        ambient_colour=ColourRGB((0.1,0.1,0.1)),
    )


def test_rgb_studio(width_px: int, height_px: int) -> Scene:
    screen = Screen(width_px=width_px, height_px=height_px)
    camera: Camera = Camera(position=Vect3D(0, 0, -2), look_at=Vect3D(0, 0.3, 5), fov_scale=0.75)

    objects = [
        VectPlane(normal=Vect3D(0, 1, 0), dist=-1, material=Material(k_d=0.9, k_s=0.1, n_s=5), colour=ColourRGB((1.0, 1.0, 1.0))),
        VectSphere(centre=Vect3D(0, 0, 4), radius=1.5, material=Material(k_d=0.8, k_s=0.5, n_s=30), colour=ColourRGB((1.0, 1.0, 1.0))),
    ]

    light_sources = [
        LightSource(intensity=400.0, colour=ColourRGB((1.0, 0.1, 0.1)), position=Vect3D(-4, 3, 1)),
        LightSource(intensity=400.0, colour=ColourRGB((0.1, 1.0, 0.1)), position=Vect3D(4, 3, 1)),
        LightSource(intensity=300.0, colour=ColourRGB((0.1, 0.1, 1.0)), position=Vect3D(0, -0.5, 0)),
    ]

    return Scene(screen, camera, objects, light_sources, ColourRGB((0.02, 0.02, 0.02)))


def test_eclipse(width_px: int, height_px: int) -> Scene:
    screen = Screen(width_px=width_px, height_px=height_px)
    camera: Camera = Camera(position=Vect3D(0, 0, -2), look_at=Vect3D(1.8, -1.0, 3.5), fov_scale=0.5)

    objects = [
        VectSphere(centre=Vect3D(0, 0, 6), radius=2.5, material=Material(k_d=0.8, k_s=0.1, n_s=2), colour=ColourRGB((0.2, 0.2, 0.2))),
        VectSphere(centre=Vect3D(-1.5, 0.5, 2.5), radius=0.4, material=Material(k_d=0.9, k_s=0.1, n_s=2), colour=ColourRGB((0.8, 0.5, 0.3))),
    ]

    light_sources = [
        LightSource(intensity=5000.0, colour=ColourRGB((1.0, 0.95, 0.8)), position=Vect3D(2, 2, 15)),
        LightSource(intensity=50.0, colour=ColourRGB((0.4, 0.6, 1.0)), position=Vect3D(-2, -2, -2)),
    ]

    return Scene(screen, camera, objects, light_sources, ColourRGB((0.0, 0.0, 0.0)))


def test_hallway(width_px: int, height_px: int) -> Scene:
    screen = Screen(width_px=width_px, height_px=height_px)
    camera: Camera = Camera(position=Vect3D(0, 0, -2), look_at=Vect3D(1.8, -1.0, 3.5), fov_scale=0.5)

    objects = [
        VectPlane(normal=Vect3D(0, 1, 0), dist=-1, material=Material(k_d=0.7, k_s=0.5, n_s=10), colour=ColourRGB((0.4, 0.4, 0.4))),
        VectPlane(normal=Vect3D(1, 0, -0.5).normalise(), dist=-2, material=Material(k_d=0.8, k_s=0.0, n_s=1), colour=ColourRGB((0.8, 0.2, 0.2))),
        VectPlane(normal=Vect3D(-1, 0, -0.5).normalise(), dist=-2, material=Material(k_d=0.8, k_s=0.0, n_s=1), colour=ColourRGB((0.2, 0.5, 0.8))),
        VectSphere(centre=Vect3D(0, 0.5, 4), radius=1, material=Material(k_d=0.5, k_s=0.9, n_s=60), colour=ColourRGB((1.0, 0.8, 0.1))),
    ]

    light_sources = [
        LightSource(intensity=400.0, colour=ColourRGB((1.0, 0.9, 0.8)), position=Vect3D(0, 0.5, 2)),
    ]

    return Scene(screen, camera, objects, light_sources, ColourRGB((0.05, 0.05, 0.05)))


def test_neon_gallery(width_px: int, height_px: int) -> Scene:
    screen = Screen(width_px=width_px, height_px=height_px)
    camera: Camera = Camera(position=Vect3D(0, 0, -2), look_at=Vect3D(1.8, -1.0, 3.5), fov_scale=0.5)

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

    return Scene(screen, camera, objects, light_sources, ColourRGB((0.02, 0.02, 0.02)))