import cv2
import face_recognition
import os
import time
from utils.utilis import speak, listen, get_today_schedule, get_top_headlines
from command_router import CommandRouter

# Paths
KNOWN_FACES_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data", "known_faces"))
# Storage
known_face_encodings = []
known_face_names = []

# Load all known faces automatically
for filename in os.listdir(KNOWN_FACES_DIR):
    if filename.endswith(".jpg") or filename.endswith(".png"):
        path = os.path.join(KNOWN_FACES_DIR, filename)
        name = os.path.splitext(filename)[0]  # "dark" from "dark.jpg"

        # Load and encode
        image = face_recognition.load_image_file(path)
        encodings = face_recognition.face_encodings(image)
        if encodings:  # if a face was found
            known_face_encodings.append(encodings[0])
            known_face_names.append(name.capitalize())  # e.g., Dark
            print(f"[Satkara] Loaded face: {name}")
        else:
            print(f"[Satkara] No face found in {filename}, skipped.")

def main():
    video_capture = cv2.VideoCapture(0)
    command_router = CommandRouter()
    last_greeted = {}

    while True:
        ret, frame = video_capture.read()
        if not ret:
            continue

        # Resize for speed
        small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
        rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB).copy()

        # Detect faces
        face_locations = face_recognition.face_locations(rgb_small_frame)
        face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

        for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
            matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
            name = "Unknown"

            if True in matches:
                first_match_index = matches.index(True)
                name = known_face_names[first_match_index]

            # Greet recognized user and listen for commands (with cooldown)
            now = time.time()
            if name != "Unknown":
                if name not in last_greeted or now - last_greeted[name] > 120:
                    speak(f"Hello {name}, what can I do for you?")
                    last_greeted[name] = now
                    command = listen()
                    if command is not None:
                        command_router.route_command(command)
                    else:
                        speak("Sorry, I didn't catch that. Please repeat your command.")

            # Scale back up face locations (because we resized to 1/4)
            top *= 4
            right *= 4
            bottom *= 4
            left *= 4

            # Draw rectangle + label
            cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
            cv2.rectangle(frame, (left, bottom - 35), (right, bottom), (0, 255, 0), cv2.FILLED)
            font = cv2.FONT_HERSHEY_DUPLEX
            cv2.putText(frame, f"{name}", (left + 6, bottom - 6),
                        font, 0.8, (255, 255, 255), 1)

        # Show window
        cv2.imshow('Satkara', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    video_capture.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()