from ai.voice import init_voice, speak
from time import sleep

init_voice()

speak("Testing voice system.")
sleep(1)
speak("This should not crash.")
sleep(5)


# from voice import init_voice, speak
# from time import sleep

# print("Initializing voice...")
# init_voice()

# print("Testing voice output...\n")

# try:
#     speak("Hello. This is a voice test.")
#     sleep(1)

#     speak("If you can hear this, the system is working correctly.")
#     sleep(1)

#     speak("You are ready for your final demo.")

#     print("\nVoice test complete.")

# except Exception as e:
#     print("Error during voice test:", e)