import os
from dotenv import load_dotenv
from google import genai

# 1. Load your .env file
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("❌ Error: GEMINI_API_KEY not found in .env file.")
else:
    try:
        # 2. Initialize the client
        client = genai.Client(api_key=api_key)
        
        # 3. Try a simple generation
        response = client.models.generate_content(
            model="gemini-1.5-flash", 
            contents="Say 'Connection Successful!'"
        )
        
        print(f"✅ Success! Response: {response.text}")
    except Exception as e:
        print(f"❌ Connection Failed: {e}")