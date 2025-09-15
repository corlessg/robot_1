#include <Servo.h>

#define MAX_SERVOS 6

Servo servos[MAX_SERVOS]

int servoPins[MAX_SERVOS] = {3,4,5,6,7,8}

void setup() {
    Serial.begin(115200) // ?
    
    for (int i = 0; i<MAX_SERVOS, i++) {
        servos[i].attach(servoPins[i]);
    }

    Serial.println("Robot armed");
}


void loop() {
    
}