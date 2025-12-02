from fastapi import FastAPI, UploadFile, File, Form
import shutil
from image_tools.processor import remove_background

app = FastAPI(title="Image Tools API")


@app.post("/remove-bg")
async def api_remove_bg(file: UploadFile = File(...)):
    input_path = "tmp_in.png"
    output_path = "tmp_out.png"

    with open(input_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    remove_background(input_path, output_path)

    return {"status": "success", "output": output_path}
