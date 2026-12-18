# Weed Detection Robot

A camera feeds a YOLOv8n detector running on a Raspberry Pi 5. The motor demo pauses a single motor whenever either weed class appears. Each new detection extends the pause by five seconds.

## Laptop training

Place YOLO images and labels under dataset/images/{train,val} and dataset/labels/{train,val}. Class 0 is grass-weeds and class 1 is ridderzuring. The dataset is excluded. Install the dependencies with `python -m pip install -r requirements.txt` and run **python train_model.py** from this directory. The training script targets CUDA device 0 with 640 px inputs and batches of 16.

| Epoch | Precision | Recall | mAP50 | mAP50–95 |
|---|---|---|---|---|
| 50 | 74.74% | 67.22% | 72.55% | 36.35% |

These are final validation metrics from [the laptop training log](results.csv). The exported Pi model was not separately benchmarked here. The laptop checkpoint and ONNX export are best.pt and best.onnx.

## Raspberry Pi inference

Use a Python environment with OpenVINO support and a desktop session. Install the requirements above and system Tkinter. Keep best.xml and best.bin together. The loader copies them into an OpenVINO model directory on startup.

- **python gui_openvino.py** opens the Tkinter interface.
- **python test_model.py** runs camera inference without GPIO. It processes alternate frames at 416 px with a confidence threshold of 0.50. Press q to exit.
- **python weed_motor_demo.py** controls physical hardware and requires gpiozero. Verify motor driver wiring first with power disconnected. Secure the robot with wheels raised before testing. BCM 27 and 26 select direction and BCM 18 supplies 70% PWM. The motor starts automatically when detections are absent. Keep a physical power cutoff available.

## Team project

This repository collects Aymaan Khan’s training and Raspberry Pi project files. See also the [related team implementation](https://github.com/Ayank777/Weed_detection_DL).
