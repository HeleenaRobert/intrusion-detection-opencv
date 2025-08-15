# 🛡️ Intrusion Detection using OpenCV

![Banner](assets/banner.png)

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-blueviolet?logo=opencv)](https://opencv.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Made with Love](https://img.shields.io/badge/Made%20with-%E2%9D%A4-lightpink)
[![By HeleenaRobert](https://img.shields.io/badge/By-HeleenaRobert-purple?logo=github)](https://github.com/HeleenaRobert)

A **motion-based intrusion detection system** that processes video footage to identify suspicious movement using **background subtraction, contour filtering, and erosion**.

The result is saved in two video outputs:

1. **Alert-only feed** with detected intrusions highlighted.  
2. **Quad-view diagnostic feed** showing all processing stages.

---

## ✨ Features

- KNN-based background subtraction for robust motion detection.
- Erosion + contour filtering for reduced noise.
- Foreground mask generation with bounding box overlays.
- Quad-frame visualization for debugging and analysis.
- Dual output videos for security alerts and diagnostics.

---

## 📂 Folder Structure

```Structure
intrusion-detection-opencv/
│
├── assets/                      # Banner, example outputs
│   ├── banner.png                
│   ├── quad_sample.png
│   └── alert.gif                
│
├── input/                       # Input videos 
│   └── intruder.mp4         
│
├── output/                      # Output videos (alerts & quad view)
│   ├── video_alert.mp4
│   └── video_quad.mp4    
│ 
├── utils/                       # Core logic scripts
│   └── intrusion_utils.py      
│ 
├── intrusion_main.py            # Main script 
│ 
├── LICENSE
├── requirements.txt             # Python dependencies
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

```bash
# Clone repository
git clone https://github.com/HeleenaRobert/intrusion-detection-opencv.git
cd intrusion-detection-opencv

# Create virtual environment (optional)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

## 🚀 Usage

### Run Intrusion Detection

```bash
python intrusion_main.py
```

- **Input video**: Place inside `input/` folder.
- **Outputs**: Generated in `output/` folder:
  - `video_alert.mp4` → Alert-only feed.
  - `video_quad.mp4` → Quad-view with processing stages.

---

## 📊 Output Examples

### Alert View

 ![Alert Video](assets/alert.gif)

### Quad View (Processing Pipeline)

 ![Quad View](assets/quad_sample.png)

---

## 👩‍💻 Author

  [**Heleena Robert**](https://github.com/HeleenaRobert)

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
