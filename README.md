# ADRayTracerFromScratch
Building a ray tracer from first principles in Python (using OOP principles - Inheritance, Encapsulation).

![Rendered image from ray tracer](Rendered_imgs/testneon_gallery-highres-pp.png)

**Implemented so far (still more to come):**
- Core classes from scratch - Vect3D, Matr3D, ColourRGB (with gamma correction), LightSource
- VectShapes - VectLine, VectSphere, VectPlane - each of which has its own material
- Camera - with adjustable position, zoom and orientation (i.e. can handle rotations, changes in fov, camera movement) through a virtual screen
- Lighting/Illumination: True Lambertian reflections for diffuse reflections, Phong illumination for specular reflection, Shadows, Inverse Square Law for light intensity
- Recursive ray-tracing for reflections
- Parallelised processing for ray tracing and rendering - added optimisations for batch processing and memory efficiency to reduce scheduling overhead and memory usage (for pickling)

[*Looking to add further optimisations to hopefully achieve real-time ray-tracing*]

![Another ray-tracer rendered image](Rendered_imgs/testRGBstudio-pp.png)

## Directory structure
The project is structured as a series of self-contained modules:
```
Main.py
│
├── TestScenes.py         — Example scenes to test functionality of ray-tracer (e.g. test_neon_gallery)
│
├── Modules
│   └── ViewHelpers.py    — Camera and Screen classes — fov, generating rays through screen from camera
│   └── CoreClasses.py    — Vect3D, Matr3D, ColourRGB, LightSources
│   └── VectShapes.py     — Basic Vector Shape implementations (VectPlane, VectLine, etc.)
│   └── Scene.py          — Scene class — Vectobjects, Screen, Camera, LightSources
│   └── Renderer.py       — illuminate_point, trace_ray, render (parallelised)
│
├── Rendered_imgs         — Contains example rendered images from various points throughout development
└── 
```

## Packages/Dependencies
Install dependencies:
```bash
pip install numpy Pillow
```
Python 3.7+ required.

## Usage
Open terminal in root directory and run:
```bash
python run main.py
```

\
***Full step-by-step blog coming soon!***
