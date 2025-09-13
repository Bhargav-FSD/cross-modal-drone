from drone_controller import DroneController
from obstacle_avoidance import check_obstacle
from camera_module import capture_video
import threading
import time

def camera_thread():
    capture_video()

def main():
    drone = DroneController()
    drone.arm_and_takeoff(10)

    threading.Thread(target=camera_thread, daemon=True).start()

    try:
        while True:
            if check_obstacle():
                print("Obstacle detected! Hovering...")
            else:
                print("No obstacle, moving forward...")
            time.sleep(1)
    except KeyboardInterrupt:
        print("Landing...")
        drone.land()

if __name__ == "__main__":
    main()