from pathlib import Path
import shutil
from ultralytics import YOLO

def load_detector():
    root = Path(__file__).resolve().parent
    folder = root / "best_openvino_model"
    folder.mkdir(exist_ok=True)
    for name in ("best.xml", "best.bin"):
        shutil.copyfile(root / name, folder / name)
    return YOLO(str(folder), task="detect")
