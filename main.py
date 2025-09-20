import os
import warnings
import google.generativeai as genai

# ----------------------------
# SETTINGS
# ----------------------------

CHAT_HISTORY_FILE = "chat_history.txt"

# Suppress gRPC ALTS warnings
os.environ["GRPC_VERBOSITY"] = "ERROR"
warnings.filterwarnings("ignore")

# Configure your Gemini API key
genai.configure(api_key="AIzaSyDQdfk4UMnliZY5qi0Evo8p0KSF_3R_En0")

# Initialize the model
model = genai.GenerativeModel("gemini-2.5-flash")

# ----------------------------
# HELPER FUNCTIONS
# ----------------------------

def save_chat(user_message, bot_response):
    """Append conversation to a file"""
    with open(CHAT_HISTORY_FILE, "a", encoding="utf-8") as f:
        f.write(f"You: {user_message}\n")
        f.write(f"Gemini: {bot_response}\n\n")

def reset_chat():
    """Clear the chat history file"""
    if os.path.exists(CHAT_HISTORY_FILE):
        os.remove(CHAT_HISTORY_FILE)
        print("✅ Chat history has been reset.\n")
    else:
        print("⚠️ No chat history found to reset.\n")

# ----------------------------
# MAIN CHAT LOOP
# ----------------------------

def main():
    print("Welcome to Gemini Chatbot!")
    print("Type 'exit' to quit, 'reset' to clear chat history.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            print("Goodbye!")
            break
        elif user_input.lower() == "reset":
            reset_chat()
            continue

        try:
            response = model.generate_content(user_input)
            bot_reply = response.text.strip()
            print("Gemini:", bot_reply)

            # Save to chat history
            save_chat(user_input, bot_reply)

        except Exception as e:
            print("⚠️ Error:", e)

# ----------------------------
# RUN
# ----------------------------

if __name__ == "__main__":
    main()
