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
**[See the drone project](https://github.com/SingularisX/jatau-showcase)** or find me on [LinkedIn](https://www.linkedin.com/in/sutirtha-halder).

## Main project: rescue drones

**From first sighting to relief kit.** In progress since April 2026.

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

**Finding people from the air.** Our detection software already runs on a Raspberry Pi 4B. Flight tests are next.

**Two drones, one mission.** The scout searches and shares each find. The delivery drone picks the order that keeps people's total waiting time shortest.

**Aircraft and kit rack.** The rack holds ten kits and is designed in CAD. The first 3D print is next.

The project was shortlisted in Round 1 of NIDAR, the national drone challenge run by MeitY with Drone Federation India. Its source is private while we compete. Ask me if you would like to see it.

## Chip design: DRAM sense amplifiers

**Research internship, IEM Kolkata, June 2025.** Supervised by Dr. Subhajit Das.

A memory cell holds such a small charge that a circuit has to amplify it before a computer can read it as a 0 or a 1. That circuit is the sense amplifier. I designed and simulated DRAM sense amplifiers in Cadence Virtuoso, using full-custom CMOS design.

- Studied how read margin trades against switching speed
- Simulated the circuits at schematic level across varying process conditions

I also design digital logic in Verilog, and synthesise and simulate it in Xilinx ISE.

## Machine learning: medical recommendation system

**Student project, April 2025.** A Python and scikit-learn system that predicts a disease from symptoms and suggests a treatment. I compared three models on accuracy: decision tree, support vector and k-nearest neighbours.

**Paper:** S. Saha, S. Halder, S. Ghosh, S. Dey, S. Chatterjee and D. Ghosh, "Artificial Intelligence (AI)-Based Medical Recommendation System Using Several Classifier Models". Accepted at UEMGREEN 2025, the 6th International Conference on Green Computing.

## Education and recognition

- **B.Tech, Electronics and Communication Engineering**, IEM Newtown, Kolkata, 2023 to 2027. Second in the third-year final semester exam, 2025-26.
- **Research immersion at Hiroshima University, Japan**, June 2026. Lectures and lab visits in machine dynamics, nanoelectronics and robotics.
- **Samsung Fellowship**, ISWDP Cohort 9 (IISc)
- **Finalist, Techathon 3.0**, West Bengal State Council of Science and Technology
- **First place, technical poster presentation**, IEM Kolkata
- **Certificates:** IoT Wireless and Cloud Computing (Yonsei University), IoT DragonBoard Bring-Up (UC San Diego), Google AI Essentials

## Tools

- **Drones:** ArduPilot, Pixhawk, Mission Planner, MAVLink, Webots
- **Computer vision and machine learning:** PyTorch, Ultralytics YOLO, NCNN, OpenCV, scikit-learn
- **Chip design:** Cadence Virtuoso, Verilog, Xilinx ISE
- **Embedded:** Raspberry Pi, ESP32, Arduino, UART, I2C, SPI
- **Programming and 3D:** Python, C, MATLAB, Blender
