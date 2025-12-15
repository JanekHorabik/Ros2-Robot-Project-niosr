#!/usr/bin/env python3

from launch import LaunchDescription
from launch.actions import ExecuteProcess, TimerAction, SetEnvironmentVariable
from launch_ros.actions import Node

# 1. Ustawienie zmiennej środowiskowej TURTLEBOT3_MODEL na 'burger'.
# 2. Uruchomienie symulacji TurtleBota w Gazebo (turtlebot3_world.launch.py).
# 3. Odczekanie kilku sekund, aby symulator zdążył się załadować.
# 4. Uruchomienie noda 'camera_node' z pakietu camera_subscriber.
# 5. Uruchomienie noda 'robot_control' z pakietu camera_subscriber.

def generate_launch_description():
    return LaunchDescription([
        SetEnvironmentVariable('TURTLEBOT3_MODEL', 'burger'),

        ExecuteProcess(
            cmd=['ros2', 'launch', 'turtlebot3_gazebo', 'turtlebot3_world.launch.py'],
            output='screen'
        ),

        TimerAction(
            period=8.0,
            actions=[
                Node(
                    package='camera_subscriber',
                    executable='camera_node',
                    name='camera_node',
                    output='screen',
                ),
                Node(
                    package='camera_subscriber',
                    executable='robot_control',
                    name='robot_control',
                    output='screen'
                ),
            ]
        )
    ])