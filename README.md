# camera_subscriber

Paczka **ROS 2** do sterowania robotem **TurtleBot3** w symulacji **Gazebo**  
na podstawie **kliknięć myszą w oknie kamery**.

Kliknięcie w oknie powoduje publikację punktu, a robot reaguje ruchem.

---

## Instalacja

1. Skopiuj repozytorium do workspace ROS2:
```bash
cd ~/ros2_ws/src
git clone https://github.com/JanekHorabik/Ros2-Robot-Project-niosr.git
```

2. Budowa workspace
```bash
cd ~/ros2_ws
colcon build
source install/setup.bash
```

3. Uruchamianie turtlebota
```bash
export TURTLEBOT3_MODEL=burger
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```

4. Uruchamianie kamery
```bash
ros2 run camera_subscriber camera_node
```

5. Uruchamianie sterowania
```bash
ros2 run camera_subscriber robot.control.py
```

## Odpalanie z launcha
3.  
```bash
ros2 launch camera_subscriber robot.launch.py   
```

---

## Zawartość paczki

### `camera_node.py`
- Wyświetla okno OpenCV
- Rejestruje kliknięcia myszą (lewy przycisk)
- Publikuje kliknięty punkt jako `geometry_msgs/point`

---

### `robot_control.py`
- Subskrybuje topic `/point`
- Publikuje komendy prędkości na topic `/cmd_vel`
- Steruje robotem **TurtleBot3** w symulacji Gazebo

**Zasada sterowania:**
- Punkt **powyżej progu Y** (`y < 200`) → robot jedzie **do przodu**  
  `linear.x = 0.2`
- Punkt **poniżej progu Y** (`y ≥ 200`) → robot jedzie **do tyłu**  
  `linear.x = -0.2`

---