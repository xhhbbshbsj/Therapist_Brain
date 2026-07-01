from transformers import pipeline
import pyttsx3

# --- 1. SETUP ---
print("🧠 Loading Local Brain (distilgpt2)...")
# We use the same model from your Chatbot project
generator = pipeline('text-generation', model='distilgpt2')

# Initialize Voice
try:
    engine = pyttsx3.init()
    voice_available = True
    print("✅ Voice Engine ready.")
except:
    print("⚠️ Voice not available (Text only mode).")
    voice_available = False

def get_comforting_message(detected_emotion):
    print(f"\nTarget Emotion: {detected_emotion.upper()}")
    
    # 2. PROMPT ENGINEERING
    # Since distilgpt2 completes sentences, we start the sentence for it.
    # Example: "Advice for someone feeling sad: You should..."
    prompt = f"Helpful advice for a student feeling {detected_emotion}: You should always remember that"
    
    # 3. GENERATE (Local)
    result = generator(prompt, max_length=50, num_return_sequences=1)
    
    # Get the text
    full_text = result[0]['generated_text']
    
    # Clean it up: Remove the prompt part to just get the advice
    # We find where the prompt ends and take the rest
    advice = full_text.replace(prompt, "Remember that")
    
    # Cut off incomplete sentences at the end
    last_period = advice.rfind('.')
    if last_period != -1:
        advice = advice[:last_period+1]
        
    print(f"💬 Therapist: {advice}")
    
    # 4. SPEAK
    if voice_available:
        try:
            engine.say(advice)
            engine.runAndWait()
        except:
            pass

# --- 5. TEST LOOP ---
emotions = ["sad", "angry", "stress"]
for e in emotions:
    get_comforting_message(e)