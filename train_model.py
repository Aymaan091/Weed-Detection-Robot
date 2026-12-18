from ultralytics import YOLO
import torch

def main():

    print("CUDA Available:", torch.cuda.is_available())
    print("GPU Name:", torch.cuda.get_device_name(0) if torch.cuda.is_available() else "No GPU")

    model = YOLO("yolov8n.pt")

    model.train(
        data="data.yaml",   
        epochs=50,
        imgsz=640,
        batch=16,
        device=0,           
        name="weed_model"
    )

if __name__ == "__main__":
    main()