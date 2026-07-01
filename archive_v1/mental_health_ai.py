import cv2
from deepface import DeepFace
from transformers import pipeline
import pyttsx3
import time
import threading

# --- 1. SETUP BRAIN ---
print("🧠 Loading AI Therapist Brain...")
# repetition_penalty=1.3 stops the stuttering
generator = pipeline('text-generation', model='distilgpt2')

# Control variables
last_advice_time = 0
cooldown_seconds = 15  # Wait 15 seconds before speaking again

def speak_advice(text):
    """
    Function to speak in a separate thread.
    We initialize the engine INSIDE the thread to prevent it from freezing or going silent.
    """
    try:
        # Initialize a fresh voice engine every time to ensure it works
        engine = pyttsx3.init()
        
        # SETTINGS FOR LOUD & CLEAR VOICE
        engine.setProperty('rate', 140)    # Slower speed (Default is usually 200)
        engine.setProperty('volume', 1.0)  # MAX Volume (0.0 to 1.0)
        
        # Speak
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"⚠️ Voice Error: {e}")

def get_advice(emotion):
    """Generates advice using the local AI"""
    print(f"\n... Thinking of advice for {emotion.upper()} ...")
    
    # Prompt Engineering
    prompt = f"Advice for someone feeling {emotion}: You should"
    
    try:
        # Generate Text
        result = generator(
            prompt, 
            max_new_tokens=40, 
            num_return_sequences=1,
            repetition_penalty=1.3,
            truncation=True
        )
        
        full_text = result[0]['generated_text']
        
        # Clean up text
        advice = full_text.replace(prompt, "You should")
        
        # Cut off at the first period
        first_period = advice.find('.')
        if first_period != -1:
            advice = advice[:first_period+1]
            
        print(f"🤖 Therapist: {advice}")
        
        # Speak it in a background thread
        threading.Thread(target=speak_advice, args=(advice,)).start()
        
    except Exception as e:
        print(f"Brain Error: {e}")

# --- 2. SETUP CAMERA ---
cap = cv2.VideoCapture(0)
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

print("📷 Camera started! Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret: break
    
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)
    
    for (x, y, w, h) in faces:
        # Draw box
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        face_img = frame[y:y+h, x:x+w]
        
        try:
            # Detect Emotion
            results = DeepFace.analyze(face_img, actions=['emotion'], enforce_detection=False)
            emotion = results[0]['dominant_emotion']
            
            # Show label
            cv2.putText(frame, emotion.upper(), (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
            
            # TRIGGER THERAPIST (Only if Sad/Angry/Fear & Timer is ready)
            current_time = time.time()
            if emotion in ['sad', 'angry', 'fear'] and (current_time - last_advice_time > cooldown_seconds):
                last_advice_time = current_time # Reset timer
                
                # Trigger the brain
                threading.Thread(target=get_advice, args=(emotion,)).start()
                
        except:
            pass

    cv2.imshow('Mental Health AI Companion', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()