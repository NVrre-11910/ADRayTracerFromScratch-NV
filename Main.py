from Renderer import Renderer
import TestScenes
import time

start = time.time()
Renderer.render(TestScenes.test_neon_gallery(200, 100), "testneon_gallery-improved-rotation.png")

end = time.time()
print(f"Rendering time: {end-start}s")