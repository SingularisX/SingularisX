<picture>
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/header-dark-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/header-light-still.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" alt="Sutirtha Halder. Drones that find people and bring them help, without internet." width="100%">
</picture>

I build search-and-rescue drones, from the airframe to the software that flies them. After a flood the phone network is often down, so the detection and the mission planning run on the aircraft itself.

I lead Team JATAU, with [ZG0D-FF](https://github.com/ZG0D-FF) as co-lead. We are entering the NIDAR 2026-27 RescueSwarm challenge: two drones, ten hectares, up to ten survivors, thirty minutes.

### What I am working on

| Project | What it does | Status |
|---|---|---|
| RescueDroneVision | Finds people from the air on a Raspberry Pi 4B and works out their GPS position | Runs on the Pi. Next: flight tests |
| Two-drone mission | One drone searches while the other delivers relief kits | Works in simulation, not yet flown |
| Ground station | One operator sees both drones, every survivor and each delivery | In development |
| Airframe and payload | Drone build, kit release and 3D-printed parts | In testing |

The source is private while we compete. Ask me if you would like to see it.

### A simulated mission

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/mission-static.svg">
  <img src="assets/mission.svg" alt="Animation of a simulated mission: a scout drone sweeps the area while a delivery drone flies relief kits to six survivors in 11.2 minutes" width="100%">
</picture>

The paths come from our mission controller. In this run it located six survivors and delivered six kits in 11.2 minutes.

### Tools I use

Python, PyTorch, Ultralytics YOLO, NCNN, OpenCV, ArduPilot, MAVLink, Raspberry Pi, ESP32, Webots, MATLAB, Blender
