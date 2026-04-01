from gpiozero import PWMOutputDevice
from time import sleep
from outputs.outputs import buzzer, flash_cycle


def play_tone(freq, duration):
    buzzer.frequency = freq
    buzzer.value = 0.5
    sleep(duration)
    buzzer.off()


def happy_beep():
    play_tone(1500, 0.1)
    sleep(0.05)
    play_tone(2000, 0.1)

def happy_beep2():
    # Friendly ascending greeting
    for freq in [800, 1000, 1300]:
        play_tone(freq, 0.08)
        sleep(0.03)


def sad_beep():
    play_tone(600, 0.3)

def sad_beep2():
    # Gentle descending tone
    for freq in [900, 700]:
        play_tone(freq, 0.15)
        sleep(0.04)


def alert_beep():
    for _ in range(3):
        play_tone(1200, 0.1)
        sleep(0.05)

def alert_beep2():
    # Slightly sharper attention sound
    for _ in range(2):
        play_tone(1200, 0.12)
        sleep(0.05)
    play_tone(900, 0.18)


def ready_beep():
    play_tone(1500, 0.15)
    sleep(0.05)
    play_tone(1800, 0.15)
    sleep(0.05)
    play_tone(2200, 0.2)

def complete_beep():
    # Video-game style level complete fanfare
    
    notes = [
        (523, 0.12),  # C5
        (659, 0.12),  # E5
        (784, 0.12),  # G5
        (1046, 0.25), # High C6 (hold)
    ]

    for freq, duration in notes:
        buzzer.frequency = freq
        buzzer.value = 0.5
        sleep(duration)
        buzzer.off()
        sleep(0.05)

def complete_beep2():
    # Video game level complete fanfare
    notes = [
        (659, 0.1),
        (784, 0.1),
        (1046, 0.18),
        (1318, 0.25)
    ]
    for freq, dur in notes:
        play_tone(freq, dur)
        sleep(0.04)

def cancel_beep():
    # Neutral cancel tone
    play_tone(850, 0.12)
    sleep(0.04)
    play_tone(700, 0.12)

def shutdown_beep():
    # Soft goodbye
    for freq in [1000, 800, 600]:
        play_tone(freq, 0.12)
        sleep(0.05)

def sweep():
    for freq in range(500, 2500, 100):
        play_tone(freq, 0.02)


def melody():
    notes = [523, 659, 784, 1046]  # C, E, G, High C
    for n in notes:
        play_tone(n, 0.15)
        sleep(0.05)

def melody2():
    # More complex melody (Twinkle Twinkle Little Star)
    notes = [
        (523, 0.3),  # C
        (523, 0.3),  # C
        (784, 0.3),  # G
        (784, 0.3),  # G
        (880, 0.3),  # A
        (880, 0.3),  # A
        (784, 0.6),  # G (hold)
    ]

    for freq, duration in notes:
        play_tone(freq, duration)
        sleep(0.05)

def melody3():
    # Another melody (Ode to Joy)
    notes = [
        (523, 0.3),  # C
        (523, 0.3),  # C
        (587, 0.3),  # D
        (659, 0.3),  # E
        (659, 0.3),  # E
        (587, 0.3),  # D
        (523, 0.6),  # C (hold)
    ]

    for freq, duration in notes:
        play_tone(freq, duration)
        sleep(0.05)

def melody4():
    # Yet another melody (Mario Jump)
    notes = [
        (659, 0.1),  # E
        (784, 0.1),  # G
        (1046, 0.2), # C6
    ]
    for freq, duration in notes:
        play_tone(freq, duration)
        sleep(0.05)

def melody5():
    # And another (Star Wars Imperial March)
    notes = [
        (523, 0.3),  # C
        (523, 0.3),  # C
        (523, 0.3),  # C
        (415, 0.2),  # F
        (587, 0.5),  # D
    ]
    for freq, duration in notes:
        play_tone(freq, duration)
        sleep(0.05)

def melody6():
    # Final melody (Super Mario Power-Up)
    notes = [
        (1046, 0.1), # C6
        (1318, 0.1), # E6
        (1567, 0.1), # G6
        (2093, 0.2), # C7
    ]
    for freq, duration in notes:
        play_tone(freq, duration)
        sleep(0.05)


def complete_beep3():
    # More dramatic version
    
    notes = [
        (659, 0.1),
        (784, 0.1),
        (1046, 0.2),
        (784, 0.1),
        (1046, 0.3),
    ]

    for freq, duration in notes:
        buzzer.frequency = freq
        buzzer.value = 0.5
        sleep(duration)
        buzzer.off()
        sleep(0.04)

def boss_mode():
    # Chaotic 8-bit boss battle riff
    riff = [
        (988, 0.08), (1175, 0.08), (1318, 0.08), (1175, 0.08),
        (988, 0.08), (1175, 0.08), (1318, 0.08), (1568, 0.12),
        (1318, 0.08), (1175, 0.08), (988, 0.12),
        (784, 0.08), (988, 0.08), (1175, 0.08), (1318, 0.15),
    ]

    for freq, dur in riff:
        buzzer.frequency = freq
        buzzer.value = 0.5
        sleep(dur)
        buzzer.off()
        sleep(0.02)


print("Testing Passive Buzzer Sounds")
sleep(1)

print("Happy")
happy_beep()
sleep(1)

print ("Happy 2")
happy_beep2()
sleep(1)

print("Sad")
sad_beep()
sleep(1)

print("Sad 2")
sad_beep2()
sleep(1)

print("Alert")
alert_beep()
sleep(1)

print("Alert 2")
alert_beep2()
sleep(1)

print("Ready")
ready_beep()
sleep(1)

print ("Complete")
complete_beep()
sleep(1)

print("Complete 2")
complete_beep2()
sleep(1)

print("Complete 3")
complete_beep3()
sleep(1)

print("Sweep")
sweep()
sleep(1)

print("Melody")
melody()
sleep(1)

print("Melody 2")
melody2()
sleep(1)

print("Melody 3")
melody3()
sleep(1)

print("Melody 4")
melody4()
sleep(1)

print("Melody 5")
melody5()
sleep(1)

print("Melody 6")
melody6()
sleep(1)

print("Boss Mode")
boss_mode()
sleep(1)

print("Done.")
sleep(10)



print("You actually waited...")
from no import secret_melody
secret_melody()
sleep(1)