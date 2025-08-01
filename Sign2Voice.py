import streamlit as st
import cv2
import requests
import numpy as np
from ultralytics import YOLO
import google.generativeai as genai
from pathlib import Path
from dotenv import load_dotenv
import os
# ------------------ Session State ------------------ #
if "current_text" not in st.session_state:
    st.session_state.current_text = ""
if "detected_letters" not in st.session_state:
    st.session_state.detected_letters = []
if "camera_running" not in st.session_state:
    st.session_state.camera_running = False
if "last_letter" not in st.session_state:
    st.session_state.last_letter = ""

# ------------------ Configuration ------------------ #
BASE_DIR = Path(__file__).parent.resolve()
YOLO_MODEL_PATH = Path('D:/ASL prj/final_project/final_project/best(2).pt')
LOGO1 = Path("D:/ASL prj/final_project/final_project/30cdf6d3-7864-4039-91b9-873ff6e3ac4c.jfif")
LOGO2 = Path("D:/ASL prj/final_project/final_project/R.png")
AUDIO_PATH = "D:/ASL prj/final_project/final_project/Audio/output.mp3"
load_dotenv()
gemini_api_key = os.getenv("secret_gemini_api_key")
ELEVENLABS_API_KEY = os.getenv("SEC_ELEVENLABS_API_KEY")
ELEVENLABS_VOICE_ID = "yj30vwTGJxSHezdAGsv9"
# ------------------ Load YOLO Model ----------------- #
model = YOLO(YOLO_MODEL_PATH)
# ------------------ Gemini Function ------------------ # 
def gemini_ai_response(prompt_text: str, api_key: str, text: str) -> str:
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-1.5-flash-latest')
        response = model.generate_content(prompt_text + ': ' + text)
        return response.text
    except Exception as e:
        return f"Something went wrong with Gemini API: {e}"

# ------------------ Eleven Labs Function ------------------ #
def generate_voice(text):
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{ELEVENLABS_VOICE_ID}"
    headers = {"xi-api-key": ELEVENLABS_API_KEY, "Content-Type": "application/json"}
    payload = {"text": text, "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}}
    response = requests.post(url, headers=headers, json=payload)

    with open(AUDIO_PATH, "wb") as f:
        f.write(response.content)

    if os.path.exists(AUDIO_PATH):
        with open(AUDIO_PATH, "rb") as audio_file:
            st.audio(audio_file.read(), format="audio/mp3")
    else:
        st.error("Error: Audio file not found.")

# ------------------ Draw Bounding Boxes ------------------ #
def draw_boxes(frame, results):
    for box in results.boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        cls_id = int(box.cls[0])
        label = model.names[cls_id]
        conf = float(box.conf[0])

        if conf > 0.7:
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, f'{label} {conf:.2f}', (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
    return frame

# ------------------ Streamlit UI ------------------ #
st.set_page_config(layout="wide")
col1, col2, col3 = st.columns([1, 3, 1])
with col1:
    st.image(LOGO1, width=150)
with col2:
    st.markdown("<h1 style='text-align: center;'> Sign Language Translator</h1>", unsafe_allow_html=True)
with col3:
    st.image(LOGO2, width=150)
st.markdown("---")

video_col, output_col = st.columns([2, 1])
FRAME_WINDOW = video_col.empty()

# ------------------ Control Buttons ------------------ #
colA, colB = st.columns([1, 1])
with colA:
    if st.button("Start Camera"):
        st.session_state.camera_running = True
        st.session_state.current_text = ""
        st.session_state.detected_letters = []
        st.session_state.last_letter = ""

with colB:
    if st.button("Stop Camera"):
        st.session_state.camera_running = False

# ------------------ Main Camera Loop ------------------ #
if st.session_state.camera_running:
    camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not camera.isOpened():
        st.error("Could not open camera. Please check your camera settings.")
        st.session_state.camera_running = False
        st.stop()

    frame_count = 0

    while st.session_state.camera_running:
        ret, frame = camera.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        frame_count += 1

        results = model(frame, verbose=False)[0]
        frame = draw_boxes(frame, results)

        if frame_count % 30 == 0:
            for box in results.boxes:
                conf = float(box.conf[0])
                if conf > 0.5:
                    cls = int(box.cls[0])
                    letter = model.names[cls].strip()
          
                    if letter.lower() == "space":
                        letter = " "

                    if letter and letter != st.session_state.last_letter:
                        st.session_state.detected_letters.append(letter)
                        st.session_state.current_text = "".join(st.session_state.detected_letters)
                        st.session_state.last_letter = letter
                        print(f"[DEBUG] Added letter: {letter}")
                        break

        cv2.putText(frame, f"Text: {st.session_state.current_text}", (10, 450),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

        FRAME_WINDOW.image(frame, channels="BGR")

        if len(st.session_state.detected_letters) >= 12:
            st.session_state.camera_running = False
            camera.release()
            break

    camera.release()
else:
    FRAME_WINDOW.image(np.zeros((480, 640, 3), dtype=np.uint8), caption="Camera stopped")

# ------------------ Humanize and Text-to-Speech Button ------------------ #
with output_col:
    st.subheader("Detected Letters")
    st.write("".join(list(st.session_state.current_text)))
    colC, colD = st.columns([1, 1])
    with colC:
        if st.button("Humanize and Speak"):
            humanized_text = gemini_ai_response(
                "Convert this to a more natural sentence:",
                gemini_api_key,
                st.session_state.current_text
            )
            st.write("Humanized Text:", humanized_text)
            generate_voice(humanized_text)
            audio_file = open("D:/ASL prj/final_project/final_project/Audio/output.mp3", "rb")