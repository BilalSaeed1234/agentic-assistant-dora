import cv2
import base64
import os
from dotenv import load_dotenv
import google.generativeai as genai  # Gemini SDK

load_dotenv()

# Load Gemini API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

def capture_image() -> str:
    """
    Captures one frame from the default webcam, resizes it,
    encodes it as Base64 JPEG (raw string) and returns it.
    """
    for idx in range(4):
        cap = cv2.VideoCapture(idx, cv2.CAP_AVFOUNDATION)
        if cap.isOpened():
            for _ in range(10):  # Warm up
                cap.read()
            ret, frame = cap.read()
            cap.release()
            if not ret:
                continue
            cv2.imwrite("sample.jpg", frame)  # Optional
            ret, buf = cv2.imencode('.jpg', frame)
            if ret:
                return base64.b64encode(buf).decode('utf-8')
    raise RuntimeError("Could not open any webcam (tried indices 0-3)")


def analyze_image_with_query(query: str) -> str:
    """
    Expects a string with 'query'.
    Captures the image and sends the query and the image to
    Gemini's vision model and returns the analysis.
    """
    img_b64 = capture_image()
    model = genai.GenerativeModel("gemini-1.5-flash")  # You can also try gemini-1.5-pro

    if not query or not img_b64:
        return "Error: both 'query' and 'image' fields required."

    # Save Base64 image temporarily
    img_bytes = base64.b64decode(img_b64)
    img_path = "temp.jpg"
    with open(img_path, "wb") as f:
        f.write(img_bytes)

    # Send query + image
    response = model.generate_content([query, {"mime_type": "image/jpeg", "data": img_bytes}])

    return response.text


# Example
# query = "How many people do you see?"
# print(analyze_image_with_query(query))
