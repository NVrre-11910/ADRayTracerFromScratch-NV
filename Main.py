from Modules.Renderer import Renderer
import TestScenes
import time

if __name__ == '__main__':  # guard required on Windows to prevent recursive worker processes spawning
    start = time.perf_counter()

    Renderer.render(TestScenes.test_rgb_studio(1000, 1000), "Rendered_imgs/testRGBstudio-pp.png")   # Change as desired

    end = time.perf_counter()
    print(f"Rendering time: {end-start}s")