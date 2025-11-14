*** Smart Threat Surveillance System ***

An intelligent, real-time surveillance solution that detects firearms through CCTV/webcam feeds using deep learning and computer vision. Upon detection, the system captures the frame and triggers a security alert via audio notification.

1. Objective

To develop an AI-powered surveillance system capable of detecting threats (specifically weapons) in real time and alerting responsible authorities or individuals, enhancing public safety and reducing response time in critical situations.

---

2. Features

-  Real-time firearm detection using YOLOv8
-  Webcam/CCTV feed integration
-  Automatic alert sound on detection (beep or siren)
-  Save frames of detected threats with timestamps
-  Custom dataset training capability
-  Compatible with Windows OS

---

3.  System Architecture
	
System Architecture (Text-Based)


	[ Webcam Input ]
	        ↓
	[ YOLOv8 Gun Detection Model ]
        	↓
	[ Object Detection Output ]
        	↓
	[ Weapon Detected? ]
       		↓ Yes 	                           ↓ No
	[ Save Frame ]                      [ Continue Surveillance ]
        	↓
	[ Play Alert Sound (Beep) ]
       	 	↓
	[ Display Live Feed with Detections ]
        	↓
	[ Wait for 'Q' Key Press to Quit ]

---

4. Project Structure


SmartThreatSurveillanceSystem/
├── datasets/
│   └── gun/
│       ├── train/
│       ├── valid/
│       └── test/
├── gun_detections/          # Saved images when weapon is detected
├── alert.wav                # Custom alert sound
├── train_model.py           # For training custom YOLOv8 model
├── main.py   	             # Main script for live detection
├── data.yaml                # Dataset configuration for YOLO
└── README.md


---

5. Requirements

- Python 3.8+
- OpenCV
- Ultralytics YOLOv8
- PyTorch
- Pygame (for alert sound)

>  Recommended: Create a virtual environment


python -m venv venv
venv\Scripts\activate  # For Windows

---

6. Installation

pip install ultralytics opencv-python pygame

---

7. Dataset Preparation

- Dataset link: https://universe.roboflow.com/mice-yitxj/weapon-detection-o2hpa/dataset/4
- Download it and unzip it.
- Organize your dataset in the following structure:

datasets/gun/
├── train/
│   ├── images/
│   └── labels/
├── valid/
│   ├── images/
│   └── labels/
├── test/
│   ├── images/
│   └── labels/

- Example `data.yaml`:

train: ../train/images
val: ../valid/images
test: ../test/images

nc: 1
names: ['weapon']

---

8. Training the Model


yolo task=detect mode=train model=yolov8n.pt data=datasets/gun/data.yaml epochs=50 imgsz=640

or create train_model.py file. 
- Example 'train_model.py'

	from ultralytics import YOLO

	model = YOLO('yolov8n.pt')  

	model.train(
	    data='datasets/gun/data.yaml',
	    epochs=50,
	    imgsz=640
	)


The trained weights will be saved in the `runs/detect/train/weights/` directory.

---

9. Running the Surveillance System

i. Replace `MODEL_PATH` in `surveillance.py` with the path to your trained weights:


MODEL_PATH = "runs/detect/train/weights/best.pt"


ii. Place `alert.wav` in the root directory (or update its path in the script).

iii. Run the script:

python main.py

---

10. Future Enhancements

-  Integrate SMS/Email API alerts
-  Detect multiple threat objects
-  Cloud-based alert system
-  Add person re-identification or face recognition

---

11. Contributors

- Group 09
	- Sojeeb Roy Partho 	- sojeeb.partho.251@northsouth.edu
	- Samia Nusrat		- samia.nusrat.251@northsouth.edu
	- Nafiz Anwar Sadi	- nafiz.sadi.251@northsouth.edu

- Course:
	CSE583 – Digital Image Processing

- Supervisor:
	- Shafin Rahman		-shafin.rahman@northsouth.edu

--12. 📃 License

This project is licensed under the MIT License. Feel free to use, modify, and distribute with credits.

---
