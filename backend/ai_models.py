import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=api_key)

def generate_advice(emotion: str) -> str:
    """Generates clinical, empathetic CBT reframing advice via Cloud API."""
    
    system_prompt = (
        "You are an expert mental health companion specializing in Cognitive Behavioral Therapy (CBT). "
        "Your target audience is a university student dealing with academic and personal stressors. "
        "Provide actionable, empathetic reframing techniques. Do not give generic clichés. "
        "Keep your output strictly under 3 sentences."
    )
    
    user_prompt = f"I am feeling overwhelmed by {emotion} right now. Help me reframe this condition."

    try:
        # Pinging the newer Llama-3.1 model hosted on Groq's cloud servers
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            model="llama-3.1-8b-instant",
            temperature=0.7,
            max_tokens=150,
        )
        
        return chat_completion.choices[0].message.content.strip()
        
    except Exception as e:
        print(f"⚠️ Cloud API Generation Failure: {e}")
        return "Acknowledge the feeling without judgment. Let's break down the immediate task into smaller steps together."