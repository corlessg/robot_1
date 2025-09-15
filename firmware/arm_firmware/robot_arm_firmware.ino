#include <Servo.h>

#define MAX_SERVOS 6

Servo servos[MAX_SERVOS]

// configure this depending on setup. Will start with just one on pin 8
// int servoPins[MAX_SERVOS] = {3,4,5,6,7,8}
int servoPins[MAX_SERVOS] = {8}

void setup() {
    Serial.begin(115200) 
    
    for (int i = 0; i<MAX_SERVOS, i++) {
        servos[i].attach(servoPins[i]);
    }

    Serial.println("WaveBot armed");
}

void loop() {
    if (Serial.available() > 0) {
        String command = Serial.readStringUntil('\n');
        handleCommand(command);
    }
}


void handleCommand(String cmd) {
    cmd.trim();
    cmd.toUpperCase()

    if (cmd.startswith("WAVE")) {
        waveServo(0)
    }
}

void waveServo(int index) {
    if (index >= MAX_SERVOS) return;

    for (int i = 0; i < 90; i++) {
        servos[index].write(i);
        delay(5)
    }
    for (int i = 90; i > 0; i--) {
        servos[index].write(i);
        delay(5)
    } 
}