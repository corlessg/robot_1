
from voice_arm.speech import recognizer, parser
import sounddevice as sd


def select_input_device():
    devices = sd.query_devices()
    input_devices = [dev for dev in devices if dev['max_input_channels'] > 0]
    
    priority_devices = ['respeaker','seeed','webcam']

    for p in priority_devices:
        for idx, dev in enumerate(input_devices):
            if p in dev['name'].lower():
                print(f"Selected device: {dev['name']}")
                return idx
            
    if input_devices:
        first = input_devices[0]
        idx = devices.index(first)
        print(f"No priority devices found, defaulting to: {first['name']}")
        return idx

    raise RuntimeError("No audio input devices available")




def main():
    # arm = ArmController(port="/dev/ttySUB0", baudrate=115200)

    # intelligently get the right device
    
    while True:
        
        device_id = select_input_device()

        recog = recognizer.SpeechRecognizer(model_name="base",device=device_id)
        
        text = recog.listen_and_transcribe(duration=5)

        if text:
            print(f"Command recognized: {text}")
            print("Parsing command...")
            command = parser.parse_command(text)
            if command:
                print(f"Executing command: {command}")
                break
                # arm.execute_command(command)
            else:
                print("No valid command found")

        else:
            print("Nothing detected")
            break

if __name__ == "__main__":
    main()