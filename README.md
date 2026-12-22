<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-still.webp">
  <img src="assets/banner.webp" alt="Sutirtha Halder. UAV Engineer, VLSI Design Enthusiast. Computer Vision, Embedded Systems. ECE ’27 at IEM Kolkata, University Rank 2 (ECE). Samsung Fellowship, ISWDP Cohort 9 (IISc). Hiroshima Univ. Immersion ’26. A 3D scene of two drones over a flooded valley at dusk, one of them marking people on rooftops." width="100%">
</picture>

I'm an electronics and communication engineering student at the Institute of Engineering & Management, Kolkata. I build search-and-rescue drones and study memory circuits.

I lead Team JATAU, with [ZG0D-FF](https://github.com/ZG0D-FF) as co-lead. Our two-drone rescue system was shortlisted in Round 1 of NIDAR, the national drone challenge run by MeitY with Drone Federation India. After a flood the phone network is often down, so the detection and the mission planning run on the aircraft itself.

### How our drones search

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/search-still.webp">
  <img src="assets/search.webp" alt="3D animation of a simulated search. Each column is a patch of ground and its height is the chance that someone is still there. Columns sink as the drones search them and rise around each person found. The run ends with six people found and six kits delivered in 11.2 minutes." width="100%">
</picture>

Each column is a patch of ground, and its height is the chance that someone is still there. A patch sinks once a camera has seen it. When a drone finds a person, the unsearched patches nearby rise, because flood survivors tend to gather on the same roofs and high ground.

The drones fly fixed lanes so that no patch is missed. After a find, a wolf pack search picks a detour through the raised patches, and then the drone goes back to its lanes. This is a recorded simulation of our mission controller. It found all six people and delivered six kits in 11.2 minutes.

### Current work

| Project | What it does | Status |
|---|---|---|
| RescueDroneVision | Finds people from the air on a Raspberry Pi 4B and works out their GPS position | Runs on the Pi. Next: flight tests |
| Two-drone mission | One drone searches while the other delivers relief kits | Works in simulation, not yet flown |
| Ground station | One operator sees both drones, every survivor and each delivery | In development |
| Airframe and payload | Drone build, kit release and 3D-printed parts | In testing |

The source is private while we compete. Ask me if you would like to see it.

### Research

- DRAM sense-amplifier circuits in Cadence Virtuoso. Research internship at IEM Kolkata under Dr. Subhajit Das, 2025. I studied how read margin trades against switching speed.
- "Artificial Intelligence (AI)-Based Medical Recommendation System Using Several Classifier Models", with S. Saha, S. Ghosh, S. Dey, S. Chatterjee and D. Ghosh. Accepted at UEMGREEN 2025, the 6th International Conference on Green Computing.
- International research immersion at Hiroshima University, Japan, June 2026.

### Recognition

- Finalist, Techathon 3.0, West Bengal State Council of Science and Technology
- Second in the B.Tech ECE third-year exams, 2025-26, IEM Newtown
- First place, technical poster presentation, IEM Kolkata
- Core committee member, IEEE Signal Processing Society, IEM Newtown chapter

### Tools

| Area | What I use |
|---|---|
| Flight | ArduPilot, Pixhawk, Mission Planner, MAVLink |
| Vision | PyTorch, Ultralytics YOLO, NCNN, OpenCV |
| Hardware | Raspberry Pi, ESP32, Arduino, UART, I2C, SPI |
| Circuits | Cadence Virtuoso, Verilog, Xilinx ISE |
| Languages | Python, C |
| Simulation and 3D | Webots, MATLAB, Blender |

You can reach me on [LinkedIn](https://www.linkedin.com/in/sutirtha-halder).
