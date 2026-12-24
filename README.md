# tb3_gezgin_py

TurtleBot3 Burger robotunun `turtlebot3_world` haritasında beş noktaya sırayla gitmesini sağlayan ROS 2 Humble paketi. Noktalar `config/noktalar.yaml` dosyasından okunur ve her varışın sonucu ekrana yazdırılır.

## Kurulum

```bash
sudo apt update
sudo apt install ros-humble-turtlebot3 ros-humble-turtlebot3-simulations ros-humble-turtlebot3-cartographer ros-humble-navigation2 ros-humble-nav2-bringup ros-humble-nav2-simple-commander
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
echo "export TURTLEBOT3_MODEL=burger" >> ~/.bashrc
source ~/.bashrc
```

## Derleme

```bash
cd ~/turtlebot3_ws
colcon build --packages-select tb3_gezgin_py
source install/setup.bash
```

## 1. SLAM ile harita çıkarma

Terminal 1:
```bash
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```

Terminal 2:
```bash
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True
```

Terminal 3:
```bash
ros2 run turtlebot3_teleop teleop_keyboard
```

Harita tamamlanınca Terminal 4:
```bash
ros2 run nav2_map_server map_saver_cli -f ~/map
```

Ardından tüm terminaller kapatılır.

## 2. Gezinme

Terminal 1:
```bash
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```

Terminal 2:
```bash
ros2 launch turtlebot3_navigation2 navigation2.launch.py use_sim_time:=True map:=$HOME/map.yaml
```

Terminal 3:
```bash
cd ~/turtlebot3_ws
source install/setup.bash
ros2 launch tb3_gezgin_py gezgin.launch.py
```

Başlangıç konumu düğüm tarafından verilir; RViz2 üzerinde `2D Pose Estimate` gerekmez.

## Parametreler

| Parametre | Açıklama |
|---|---|
| `baslangic` | Robotun haritadaki başlangıç konumu: x, y, yaw |
| `noktalar` | Hedefler: her nokta için sırayla x, y, yaw (metre, radyan) |

