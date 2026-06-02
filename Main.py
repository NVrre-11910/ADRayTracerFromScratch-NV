from Renderer import Renderer
import TestScenes
import time

if __name__ == '__main__':
    start = time.perf_counter()

    Renderer.render(TestScenes.test_neon_gallery(1000, 500), "testneon_gallery-improved-rotation_no-pp.png")

    end = time.perf_counter()
    print(f"Rendering time: {end-start}s")