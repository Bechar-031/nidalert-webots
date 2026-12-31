from controller import Robot


robot = Robot()
step = int(robot.getBasicTimeStep())

left = robot.getDevice("left wheel motor")
right = robot.getDevice("right wheel motor")
for motor in (left, right):
    motor.setPosition(float("inf"))
    motor.setVelocity(0.0)

sonar = robot.getDevice("HC-SR04 (simulation)")
sonar.enable(step)
alert_led = robot.getDevice("LED alerte")
buzzer = robot.getDevice("Buzzer")

# Démonstration pédagogique : la mesure augmente quand le faisceau
# incliné rencontre le fond du creux au lieu de la chaussée.
ROAD_REFERENCE = 1.15
POTHOLE_DELTA = 0.16
ALERT_HOLD_SECONDS = 2.8
speed = 3.4
alert_until = -1.0
alerting = False

print("NidAlert prêt : la voiture avance vers le nid-de-poule.")
print("Alerte si la mesure dépasse la chaussée de 16 cm.")

while robot.step(step) != -1:
    now = robot.getTime()
    measured = sonar.getValue()

    if measured > ROAD_REFERENCE + POTHOLE_DELTA:
        if not alerting:
            print("NID-DE-POULE DÉTECTÉ — ralentir et éviter le danger !")
            buzzer.play("sounds/alert.wav")
        alert_until = now + ALERT_HOLD_SECONDS
        alerting = True

    if alerting and now < alert_until:
        left.setVelocity(0.0)
        right.setVelocity(0.0)
        alert_led.set(1)
    else:
        if alerting:
            print("Zone de danger dépassée — reprise du déplacement.")
        alerting = False
        left.setVelocity(speed)
        right.setVelocity(speed)
        alert_led.set(0)
        buzzer.stop()
