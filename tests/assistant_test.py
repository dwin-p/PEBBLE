from ai.assistant import init_assistant, ask_question
from ai.voice import init_voice

print("Initializing assistant...\n")

try:
    init_voice()
    init_assistant()
    
    print("Assistant ready.\n")

    while True:
        cmd = input("Press ENTER to ask a question (or type 'q' to quit): ").strip()

        if cmd.lower() == "q":
            break

        print("\nListening...\n")
        ask_question()
        print("\nDone.\n")

except Exception as e:
    print("Error:", e)

print("Exiting assistant test.")