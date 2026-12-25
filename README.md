<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/banner-phone-dark-still.webp">
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="assets/banner-phone-light-still.webp">
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/banner-wide-dark-still.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-wide-light-still.webp">
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/banner-phone-dark.webp">
  <source media="(max-width: 600px)" srcset="assets/banner-phone-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-wide-dark.webp">
  <img src="assets/banner-wide-light.webp" alt="Sutirtha Halder. UAV Engineer | Computer Vision & Edge AI | VLSI Design Enthusiast. A 3D render of a six-rotor delivery drone comes apart into flight control and GPS, battery and radio link, vision computer and ten relief kits, then closes again." width="100%">
</picture>



I'm an Electronics and Communication Engineering undergraduate learning to build intelligent autonomous systems across the stack: the algorithms that let a drone see and decide, the hardware it flies on, and the circuits that make edge intelligence efficient.
**[See the project](https://github.com/SingularisX/Jatau-Rescueswarm)** or find me on [LinkedIn](https://www.linkedin.com/in/sutirtha-halder).

### From first sighting to relief kit

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/rescue-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/rescue-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/rescue-dark.svg">
  <img src="assets/rescue-light.svg" alt="Animated drawing of a flooded street with people waving from rooftops. A small scout drone spots each person and shares the position. A larger delivery drone follows and drops an orange relief kit beside them." width="100%">
</picture>

After a flood the phone network is often down, so our drones work without it. They find people, share positions and plan every delivery on board, over their own radio link. One operator presses Start, and nobody steers.

We prove this first in a simulated flooded village, flying the same detection and mission code that we run on our Raspberry Pi hardware.

| 57 seconds | 35 cm | 23 of 26 kits |
|:---:|:---:|:---:|
| typical wait from first sighting to relief kit | typical error in a person's position | landed within 1 metre of the person |

Results from two full 30-minute simulated missions; the wait and position figures are from the better one. Each mission located 15 of the 25 people in the village. Real flights come next. [See how it works](https://github.com/SingularisX/jatau-showcase).

### Current work

**Finding people from the air.** Our detection software already runs on a Raspberry Pi 4B. It is built to work on the aircraft itself, because the phone network is often down after a flood. Flight tests are next.

**Two drones, one mission.** The scout searches and shares each find. The delivery drone picks the order that keeps people's total waiting time shortest.

**Aircraft and kit rack.** The rack holds ten kits and is designed in CAD. The first 3D print is next.

**Memory circuits.** In a 2025 research internship at IEM Kolkata under Dr. Subhajit Das, I worked on DRAM sense-amplifier circuits in Cadence Virtuoso and studied how read margin trades against switching speed.

The drone project was shortlisted in Round 1 of NIDAR, the national drone challenge run by MeitY with Drone Federation India. Its source is private while we compete. Ask me if you would like to see it.

### Research and recognition

- "Artificial Intelligence (AI)-Based Medical Recommendation System Using Several Classifier Models", with S. Saha, S. Ghosh, S. Dey, S. Chatterjee and D. Ghosh. Accepted at UEMGREEN 2025, the 6th International Conference on Green Computing.
- International research immersion at Hiroshima University, Japan, June 2026
- Samsung Fellowship, ISWDP Cohort 9 (IISc)
- Finalist, Techathon 3.0, West Bengal State Council of Science and Technology
- Second in the B.Tech ECE third-year final semester exam, 2025-26, IEM Newtown
- First place, technical poster presentation, IEM Kolkata

### Tools

ArduPilot, Pixhawk and MAVLink for flight. PyTorch, Ultralytics YOLO, NCNN and OpenCV for vision. Raspberry Pi, ESP32 and Arduino on the bench. Cadence Virtuoso, Verilog and Xilinx ISE for circuits. Webots, MATLAB and Blender for simulation and 3D. I write Python and C.
