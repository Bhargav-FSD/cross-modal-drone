from dronekit import connect, VehicleMode
import time

class DroneController:
    def __init__(self, connection_string='127.0.0.1:14550'):
        self.vehicle = connect(connection_string, wait_ready=True)

    def arm_and_takeoff(self, target_altitude):
        print("Arming motors...")
        while not self.vehicle.is_armable:
            print(" Waiting for vehicle to initialize...")
            time.sleep(1)
        self.vehicle.mode = VehicleMode("GUIDED")
        self.vehicle.armed = True
        while not self.vehicle.armed:
            print(" Waiting for arming...")
            time.sleep(1)
        print("Taking off!")
        self.vehicle.simple_takeoff(target_altitude)
        while True:
            print(f" Altitude: {self.vehicle.location.global_relative_frame.alt}")
            if self.vehicle.location.global_relative_frame.alt >= target_altitude * 0.95:
                print("Reached target altitude")
                break
            time.sleep(1)

    def land(self):
        self.vehicle.mode = VehicleMode("LAND")