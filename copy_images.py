import shutil
import os

workspace_dir = r"c:\Users\gorla\Desktop\W7S2T1\bus ticket booking application\Frontend\images"
os.makedirs(workspace_dir, exist_ok=True)

hero_src = r"C:\Users\gorla\.gemini\antigravity-ide\brain\1a7d6a29-1288-46f1-894f-9b8a52dc300b\hero_bus_banner_1784222823948.png"
thumb_src = r"C:\Users\gorla\.gemini\antigravity-ide\brain\1a7d6a29-1288-46f1-894f-9b8a52dc300b\bus_thumbnail_1784222839737.png"

shutil.copy(hero_src, os.path.join(workspace_dir, "hero_bus.png"))
shutil.copy(thumb_src, os.path.join(workspace_dir, "bus_thumb.png"))
print("Copied images successfully.")
