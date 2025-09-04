# api_test.py
import google.generativeai as genai

# --- Use your API key ---
API_KEY = ""  # Replace with your actual API key or use environment variable

print("--- Attempting to configure API key... ---")
try:
    genai.configure(api_key=API_KEY)
    print("API key configured successfully.")
    
    print("\n--- Creating a model instance... ---")
    model = genai.GenerativeModel('gemini-1.5-flash')
    print("Model created successfully.")
    
    print("\n--- Sending a simple text prompt to the API... ---")
    response = model.generate_content("What is the capital of France? Be concise.")
    
    print("\n--- API Response ---")
    print(f"Response Text: {response.text}")
    print("\n--- Test Complete ---")

except Exception as e:
    print(f"\n--- AN ERROR OCCURRED ---")
    import traceback
    traceback.print_exc()