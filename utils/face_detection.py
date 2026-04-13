"""
Face detection using OpenCV's Haar Cascade.
Captures a single frame from webcam and returns True if a face is found.
"""
import cv2
import streamlit as st
import numpy as np


def detect_face() -> bool:
    """
    Captures one frame from the default webcam,
    runs Haar Cascade face detection, displays the result,
    and returns True if at least one face is detected.
    """
    try:
        cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )

        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            st.markdown(
                "<p style='color:#64748b;font-size:13px;'>📷 Camera not available — skipping face check.</p>",
                unsafe_allow_html=True,
            )
            return False

        ret, frame = cap.read()
        cap.release()

        if not ret or frame is None:
            return False

        gray  = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = cascade.detectMultiScale(
            gray, scaleFactor=1.1, minNeighbors=5, minSize=(80, 80)
        )

        detected = len(faces) > 0

        # Draw rectangles on detections
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (99, 102, 241), 2)

        # Show frame in app
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        st.image(frame_rgb, channels="RGB", use_container_width=True)

        return detected

    except Exception as e:
        st.markdown(
            f"<p style='color:#64748b;font-size:13px;'>📷 Camera error: {e}</p>",
            unsafe_allow_html=True,
        )
        return False