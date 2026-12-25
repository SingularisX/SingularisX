<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/banner-phone-dark-still.webp">
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="assets/banner-phone-light-still.webp">
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/banner-wide-dark-still.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-wide-light-still.webp">
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/banner-phone-dark.webp">
  <source media="(max-width: 600px)" srcset="assets/banner-phone-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-wide-dark.webp">
  <img src="assets/banner-wide-light.webp" alt="Sutirtha Halder. I build search-and-rescue drones and study memory circuits. A 3D render of a six-rotor delivery drone comes apart into flight control and GPS, battery and radio link, vision computer and ten relief kits, then closes again." width="100%">
</picture>

<sub>3D render of our delivery drone design, not a photo.</sub>

I'm an electronics and communication engineering student at the Institute of Engineering & Management, Kolkata. I lead Team JATAU, with [ZG0D-FF](https://github.com/ZG0D-FF) as co-lead. We are building two drones that work as a pair after a flood: one finds stranded people, the other brings them relief kits.

**[See the project](https://github.com/SingularisX/jatau-showcase)** or find me on [LinkedIn](https://www.linkedin.com/in/sutirtha-halder).

### One simulated mission, kit by kit

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/mission-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/mission-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/mission-dark.svg">
  <img src="assets/mission-light.svg" alt="Timeline of one 30 minute simulated mission. Fourteen lines, one per relief kit, each running from the first sighting of a person to the moment the kit was dropped. Eleven kits landed within 1 metre of the person and three landed further away." width="100%">
</picture>

Each line is one person, from the first time a drone saw them to the kit being dropped. The drones located 15 of the 25 people hidden in the simulated village and dropped 14 kits. Ten people were never found.

This was a simulation. We have not flown the mission with real drones yet.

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
