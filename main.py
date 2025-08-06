import google.generativeai as genai

API_KEY = "YOUR_API_KEY"
API_MODEL = "gemini-2.0-flash"

try:
    genai.configure(api_key=API_KEY)
except Exception:
    print("Failed to configure API key. Check valid key again.")
    exit()

model = genai.GenerativeModel(API_MODEL)

print("Model loaded successfully.")
print("Chatbot is ready to use. (Type 'exit' to quit)")
print("==========================")

while True:
    user_input = input("You: ")
    if user_input.lower() == 'exit':
        print("Exiting the chatbot. Goodbye!")
        break
    try:
        response = model.generate_content(user_input)
        print(f"Bot: {response.text}")
    except Exception as e:
        print(f"An error occurred: {e}")
        print("Please try again or check your input.")
        break