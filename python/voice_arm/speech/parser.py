# converting the input speech into a command structure
import re

def parse_command(speech_text):

    # commands will include: wave

    commands = {
        "wave": ["wave", "hello there", "greet"]
        }
    
    for command, keywords in commands.items():
        for keyword in keywords:
            if re.search(rf"\b{keyword}\b", speech_text, re.IGNORECASE):
                return command
            