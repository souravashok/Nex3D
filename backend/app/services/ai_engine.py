import asyncio
import shutil
import os
from gradio_client import Client, handle_file

async def generate_3d_model(image_path: str) -> str:
    try:
        client = Client("tencent/Hunyuan3D-2")
        result = await asyncio.to_thread(
            client.predict,
            caption="", 
            image=handle_file(image_path),
            steps=30, 
            guidance_scale=5.5,
            seed=1234,
            octree_resolution="256",
            check_box_rembg=True,
            api_name="/shape_generation"
        )
        
        def find_glb(data):
            if isinstance(data, str) and data.endswith('.glb'): return data
            if isinstance(data, dict):
                for k in ['value', 'path', 'file', 'url']:
                    v = data.get(k)
                    if isinstance(v, str) and v.endswith('.glb'): return v
            if isinstance(data, (list, tuple)):
                for item in data:
                    res = find_glb(item)
                    if res: return res
            return None
            
        output_filepath = find_glb(result)
        if not output_filepath: return ""

        filename = os.path.basename(output_filepath)
        final_path = os.path.join("outputs", filename)
        if os.path.exists(output_filepath):
            shutil.copy(output_filepath, final_path)
        
        return f"http://localhost:8000/outputs/{filename}"
    except Exception as e:
        print(f"Error: {e}")
        return ""