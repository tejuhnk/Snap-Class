# 🎓 SnapClass – AI-Powered Smart Attendance System

<p align="center">
  <img src="assets/snapclass-banner.png" width="100%" alt="SnapClass AI-Powered Smart Attendance System"/>
</p>

<p align="center">
  <strong>Automating Attendance. Empowering Education.</strong>
</p>

<p align="center">
  An intelligent classroom attendance management system powered by Face Recognition, Voice Recognition, and QR-Based Enrollment.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/Supabase-3ECF8E?logo=supabase&logoColor=white"/>
  <img src="https://img.shields.io/badge/AI-Machine%20Learning-purple"/>
  <img src="https://img.shields.io/badge/Status-Deployed-success"/>
</p>

---

## 📌 Overview

**SnapClass** is an AI-powered smart attendance management system designed to simplify and automate classroom attendance.

Traditional attendance methods often involve manual registers, time-consuming roll calls, and repetitive administrative work. SnapClass addresses these challenges through intelligent face and speaker recognition, along with QR-based student enrollment.

The platform provides separate dashboards for teachers and students, allowing attendance records, subject information, and classroom activities to be managed through a centralized system.

## ✨ Key Features

### 🤖 AI-Powered Attendance

- **Face Recognition:** Identifies registered students using facial embeddings and an SVM classifier.
- **Voice Recognition:** Recognizes registered speakers using voice embeddings and cosine similarity.
- **Automated Attendance:** Records attendance based on the recognition results.
- **QR-Based Enrollment:** Simplifies student enrollment through QR codes.

### 👨‍🏫 Teacher Dashboard

- Create and manage subjects.
- Manage enrolled students.
- Initiate attendance sessions.
- View attendance records.
- Monitor student attendance statistics.
- Access subject-wise attendance information.

### 👨‍🎓 Student Dashboard

- View enrolled subjects.
- Check attendance status.
- Monitor attendance history.
- Access subject-wise attendance information.

### 🗄️ Database Management

- Centralized database using Supabase.
- Store student, teacher, subject, and attendance information.
- Retrieve attendance records through database queries.

## 🧠 AI & Machine Learning Models

SnapClass combines multiple machine learning components to support automated attendance.

| Component | Technology | Purpose |
|---|---|---|
| Face Detection | Dlib | Detects faces in input images |
| Face Recognition | Dlib ResNet | Generates 128-dimensional facial embeddings |
| Face Classification | SVM | Identifies registered students |
| Speaker Recognition | Resemblyzer | Generates speaker embeddings |
| Audio Processing | Librosa | Processes and prepares audio input |
| Voice Matching | Cosine Similarity | Compares speaker embeddings |
| QR Generation | Segno | Generates QR codes for enrollment |

### Face Recognition Pipeline

1. Capture the student's image.
2. Detect the face using Dlib.
3. Generate a 128-dimensional facial embedding.
4. Pass the embedding to the trained SVM classifier.
5. Predict the corresponding student identity.
6. Process the recognition result for attendance recording.

### Voice Recognition Pipeline

1. Capture the student's voice input.
2. Process the audio using Librosa.
3. Generate a speaker embedding using Resemblyzer.
4. Compare the input embedding with registered speaker embeddings.
5. Calculate cosine similarity.
6. Use a configured similarity threshold of **0.65** for voice matching.

### Model Performance Reference

| Model / Component | Reported Information |
|---|---|
| Dlib Face Recognition ResNet | 99.38% reported on the Labeled Faces in the Wild (LFW) dataset |
| SVM Classifier | Used for student identity classification |
| Resemblyzer | Pretrained speaker embedding model |
| Cosine Similarity | Configured matching threshold: 0.65 |

**Note:** The 99.38% figure refers to Dlib's published LFW face-verification result. It is not a measured accuracy score for the complete SnapClass application. Application-level accuracy requires evaluation on a separate test dataset.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / UI | Streamlit |
| Database | Supabase |
| Database Queries | Supabase Python Client |
| Face Recognition | Dlib, scikit-learn |
| Voice Recognition | Resemblyzer |
| Audio Processing | Librosa |
| Image Processing | Pillow, NumPy |
| Data Processing | Pandas |
| QR Code Generation | Segno |
| Authentication | bcrypt |

## 🏗️ System Architecture

```text
                 ┌──────────────────────┐
                 │      SnapClass       │
                 │   Streamlit App      │
                 └──────────┬───────────┘
                            │
                 ┌──────────▼───────────┐
                 │   Authentication     │
                 │  Teacher / Student   │
                 └──────────┬───────────┘
                            │
              ┌─────────────┴─────────────┐
              │                           │
     ┌────────▼────────┐         ┌────────▼────────┐
     │ Face Recognition│         │ Voice Recognition│
     │                 │         │                  │
     │ Dlib Embeddings │         │ Resemblyzer      │
     │ SVM Classifier  │         │ Cosine Similarity│
     └────────┬────────┘         └────────┬─────────┘
              │                           │
              └─────────────┬─────────────┘
                            │
                 ┌──────────▼───────────┐
                 │ Attendance Processing│
                 └──────────┬───────────┘
                            │
                 ┌──────────▼───────────┐
                 │   Supabase Database  │
                 │                      │
                 │ Students             │
                 │ Teachers             │
                 │ Subjects             │
                 │ Attendance Records   │
                 └──────────┬───────────┘
                            │
                 ┌──────────▼───────────┐
                 │   Dashboard & Reports│
                 └──────────────────────┘
```

## 📂 Project Structure

```text
Snap-Class/
│
├── .streamlit/
│   └── config.toml
│
├── .vscode/
│   └── settings.json
│
├── assets/
│   └── snapclass-banner.png
│
├── src/
│   ├── components/
│   │   ├── dialog_auto_enroll.py
│   │   ├── dialog_*.py
│   │   ├── header.py
│   │   └── subject_card.py
│   │
│   ├── database/
│   │   ├── config.py
│   │   └── db.py
│   │
│   ├── pipelines/
│   │   ├── face_pipeline.py
│   │   └── voice_pipeline.py
│   │
│   ├── screens/
│   │   ├── home_screen.py
│   │   ├── student_screen.py
│   │   └── teacher_screen.py
│   │
│   ├── pages/
│   ├── ui/
│   │   └── base_layout.py
│   │
│   └── utils/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

Follow these steps to run SnapClass locally.

### 1. Clone the Repository

```bash
git clone https://github.com/tejuhnk/Snap-Class.git
```

```bash
cd Snap-Class
```

### 2. Create a Virtual Environment

```bash
python -m venv venv311
```

Activate the environment:

**Windows:**
```bash
venv311\Scripts\activate
```

**macOS / Linux:**
```bash
source venv311/bin/activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Python 3.11 is recommended for the project's dependency compatibility.

### 4. Configure Supabase

SnapClass uses Supabase for database operations.

1. Create a Supabase project.
2. Configure the required database tables and relationships.
3. Obtain your Supabase project URL and API key.
4. Configure the credentials using the variable names expected by `src/database/config.py`.
5. Keep credentials private and never commit secret keys to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

## 🚀 Deployment

SnapClass is deployed using **Streamlit Community Cloud**.

Deployment configuration:

| Setting | Value |
|---|---|
| Repository | `tejuhnk/Snap-Class` |
| Branch | `main` |
| Main File | `app.py` |
| Python Version | 3.11 |

### Deployment Steps

1. Push the project to GitHub.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/).
3. Connect your GitHub repository.
4. Select the `main` branch.
5. Set `app.py` as the main application file.
6. Configure the required secrets.
7. Deploy the application.

## 🔮 Future Improvements

- Improve face and speaker recognition using larger and more diverse datasets.
- Add advanced attendance analytics and visual reports.
- Introduce real-time attendance monitoring.
- Improve recognition reliability under varying environmental conditions.
- Add export options for attendance reports.
- Enhance the user experience across teacher and student dashboards.

## 👨‍💻 Author

**Tejas Kulkarni**

- GitHub: [@tejuhnk](https://github.com/tejuhnk)
- Project Repository: [SnapClass](https://github.com/tejuhnk/Snap-Class)

---

<p align="center">
  <strong>SnapClass – Making Classroom Attendance Smarter.</strong>
</p>