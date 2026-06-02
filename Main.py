from Renderer import Renderer
import TestScenes
import time

if __name__ == '__main__':
    start = time.perf_counter()

    Renderer.render(TestScenes.test_neon_gallery(2000, 1000), "testneon_gallery-highres-pp.png")

    end = time.perf_counter()
    print(f"Rendering time: {end-start}s")