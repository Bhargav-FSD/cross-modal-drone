from sensors import read_ultrasonic, read_infrared

def check_obstacle():
    distance = read_ultrasonic()
    ir_value = read_infrared()
    if distance < 50 or ir_value > 0.8:
        return True
    return False