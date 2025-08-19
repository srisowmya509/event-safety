import streamlit as st
import cv2
import os
import tempfile
from safety_ai import get_safety_advice
from chat_ai import ask_gemini

st.set_page_config(page_title="Event Safety AI", page_icon="⚠️", layout="centered")
st.title("Event Safety Video Analyzer 🚨")

# Upload video
video_file = st.file_uploader("Upload Event Video (any format)", type=["mp4","avi","mov","mkv"])

# Store last scene description globally
if 'last_scene_description' not in st.session_state:
    st.session_state.last_scene_description = ""

# Initialize HOG people detector
hog = cv2.HOGDescriptor()
hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())

def describe_frame(frame, frame_index):
    boxes, _ = hog.detectMultiScale(frame, winStride=(8,8))
    people_count = len(boxes)
    description = f"Frame {frame_index+1}: Detected {people_count} people. "
    if people_count > 50:
        description += "High crowd density, possible congestion."
    elif people_count > 20:
        description += "Moderate crowd density."
    else:
        description += "Low crowd density."
    return description

if video_file:
    st.video(video_file)

    # Save temporarily
    temp_video_path = os.path.join(tempfile.gettempdir(), video_file.name)
    with open(temp_video_path, "wb") as f:
        f.write(video_file.getbuffer())

    st.info("Analyzing video and generating descriptions... ⏳")

    # Extract 7 key frames
    cap = cv2.VideoCapture(temp_video_path)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    interval = max(1, frame_count // 7)
    key_frames = []
    frame_descriptions = []

    for i in range(7):
        cap.set(cv2.CAP_PROP_POS_FRAMES, i * interval)
        ret, frame = cap.read()
        if ret:
            key_frames.append(frame)
            desc = describe_frame(frame, i)
            frame_descriptions.append(desc)

    cap.release()

    # Combine descriptions for AI analysis
    scene_description = " ".join(frame_descriptions)
    st.session_state.last_scene_description = scene_description

    # Get initial safety advice
    advice = get_safety_advice(scene_description)

    st.success("Analysis Complete ✅")
    st.subheader("Safety Advice / Warnings")
    st.write(advice)

    st.info("Frame-by-frame analysis:")
    for desc in frame_descriptions:
        st.write(desc)

    # --- Chat interface ---
    st.subheader("Ask AI about this scene")
    user_question = st.text_input("Your Question:")
    if st.button("Send Question") and user_question.strip() != "":
        response = ask_gemini(st.session_state.last_scene_description, user_question)
        st.markdown(f"**AI Answer:** {response}")


