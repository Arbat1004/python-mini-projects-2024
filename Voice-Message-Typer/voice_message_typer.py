import speech_recognition as sr
import pyautogui
import asyncio

recognizer = sr.Recognizer()


async def countdown_timer(seconds):
    for i in range(seconds, 0, -1):
        print(f">>>> {i} sec left")
        await asyncio.sleep(1)


async def message_sender(txt):
    pyautogui.write(txt)


async def speech_to_text():
    with sr.Microphone() as source:
        while True:
            print("Adjusting for ambient noise... Please wait")
            recognizer.adjust_for_ambient_noise(source)
            print(">>>>>>> Speak now... I am listening \n")
            audio_data = recognizer.listen(source)

            try:
                text = recognizer.recognize_google(audio_data).lower()
                print(f"Recognized: {text}")

                if "close" in text:
                    print("Closing program...")
                    return
                elif "send" in text or "bhej" in text:
                    pyautogui.press("enter")
                elif "next line" in text:
                    pyautogui.keyDown("shift")
                    pyautogui.press("enter")
                    pyautogui.keyUp("shift")
                elif "space" in text:
                    pyautogui.press("space")
                elif "clear" in text:
                    pyautogui.keyDown("ctrl")
                    pyautogui.press("a")
                    pyautogui.keyUp("ctrl")
                    pyautogui.press("backspace")
                else:
                    await message_sender(text)

            except sr.UnknownValueError:
                print("I couldn't understand what you said. Try again.")
            except sr.RequestError:
                print("Request error. Please check your connection.")


async def main():
    print(">>>>> Press Enter to start \n")
    input()
    await countdown_timer(10)
    await speech_to_text()


if __name__ == "__main__":
    asyncio.run(main())
