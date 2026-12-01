
# Self-Driving 2D
### Autonomous Vehicle Simulation with Python and Pygame

A 2D autonomous driving simulation built with Python and Pygame. The project demonstrates the fundamental concepts behind autonomous vehicle systems, including sensor-based perception, steering control, feedback loops, safety mechanisms, and performance evaluation.

The project was developed step by step, starting with manual vehicle movement and progressing toward an autonomous line-following system.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Project Development](#project-development)
- [Key Features](#key-features)
- [Autonomous Driving Architecture](#autonomous-driving-architecture)
- [Control Algorithms](#control-algorithms)
- [Performance Evaluation](#performance-evaluation)
- [Safety Mechanisms](#safety-mechanisms)
- [Controls](#controls)
- [Installation](#installation)
- [Running the Project](#running-the-project)
- [Project Structure](#project-structure)
- [Project Documentation](#project-documentation)
- [Technologies](#technologies)
- [Limitations](#limitations)

---

## Project Overview

The goal of this project is to build a simplified autonomous vehicle that can follow a predefined track without continuous human steering.

The vehicle uses virtual line sensors to detect the track, processes sensor readings through a steering-control algorithm, and adjusts its movement accordingly.

The project follows the fundamental autonomous driving cycle:

**Sense → Think → Act**

- **Sense:** Detect the track using virtual sensors.
- **Think:** Process sensor readings and calculate the steering correction.
- **Act:** Apply steering and movement to the vehicle.

Although this is a 2D educational simulation, it demonstrates several important principles used in real autonomous driving systems.

## Project Demonstrations

The following videos showcase the development and final capabilities of the autonomous driving simulation, from basic autonomous navigation to the completed system.

### 1. Autonomous Driving – Three-Lap Test

This demonstration shows the vehicle autonomously completing three consecutive laps around the track using its sensor-based line-following system.

https://github.com/user-attachments/assets/9adc75d0-57ca-4ae9-a48f-374b86113782

### 2. Final Autonomous Driving System

The final demonstration showcases the completed project and its key improvements, including five virtual line sensors, proportional steering control, adaptive speed adjustment, line-loss detection, emergency stopping, lap counting, and lap timing.

https://github.com/user-attachments/assets/a8a8d598-09d8-487d-a391-7cc38c88980d

### 1. Environment Setup

- Configured Python and Pygame.
- Created the project structure.
- Initialized Git version control.
- Connected the project to GitHub.

### 2. Vehicle Movement and Manual Control

- Implemented the vehicle movement system.
- Added keyboard-based steering.
- Used trigonometric calculations to update the vehicle's position based on its heading and speed.

### 3. Sensor Implementation

- Introduced virtual line sensors.
- Added sensor positions and detection logic.
- Implemented sensor readings to determine whether the vehicle is over the track.

### 4. Initial Autonomous Control

- Implemented a Bang-Bang controller.
- Enabled autonomous steering.
- Tested the controller at different speeds.
- Evaluated how vehicle speed affects tracking performance.

### 5. Performance Improvement

- Introduced a Wobble Meter.
- Replaced the initial two-sensor configuration with five sensors.
- Implemented Proportional Control.
- Tested different proportional gain values (KP).
- Added a line-loss safety mechanism.

### 6. Additional Improvements

- Implemented adaptive speed control for curves.
- Added a lap counter and lap timer.
- Increased sensor look-ahead distance.
- Compared different sensor distances using experimental results.

---

## Key Features

| Feature | Description |
|---|---|
| Manual Driving | Control the vehicle using keyboard input |
| Virtual Line Sensors | Detect the track using five sensors |
| Bang-Bang Control | Initial autonomous steering algorithm |
| Proportional Control | Smoother steering based on sensor readings |
| Wobble Meter | Measure steering instability |
| Line-Loss Detection | Stop the vehicle when the track cannot be detected |
| Adaptive Speed | Reduce speed during sharper turns |
| Lap Counter | Count completed laps |
| Lap Timer | Measure lap completion time |
| Look-Ahead Sensors | Detect the track farther ahead |

---

## Autonomous Driving Architecture

The autonomous driving system follows a continuous feedback loop:

1. The sensors read the track.
2. The controller processes the sensor readings.
3. A steering correction is calculated.
4. The vehicle moves according to the calculated steering value.
5. The process repeats in the next frame.

### Sensor Configuration

The final sensor configuration uses five sensors positioned at different angles.

```python
SENSOR_ANGLES = [-40, -20, 0, 20, 40]
SENSOR_DISTANCE = 60
```

The sensors are distributed across the front of the vehicle to provide information about the track's position.

The final look-ahead distance was selected after comparing different configurations.

## Control Algorithms

### Bang-Bang Controller

The first autonomous controller used two sensors:

```python
SENSOR_ANGLES = [-30, 30]
SENSOR_DISTANCE = 25
```

The controller made steering decisions based on which sensor detected the track.

This approach was simple to implement, but its steering behavior could be abrupt.

### Proportional Controller

The initial controller was improved by introducing five sensors and a Proportional Control algorithm.

The controller calculates the average angle of the sensors that detect the track and uses it to determine the steering correction.

The proportional gain is configured as:

```python
KP = 0.05
```

The steering correction is calculated using:

```python
seen = [
    angle
    for angle, on in zip(SENSOR_ANGLES, readings)
    if on
]

if not seen:
    return last_steer

error = sum(seen) / len(seen)
last_steer = KP * error
```

If no sensor detects the track, the controller preserves the previous steering command until the safety mechanism takes action.

---

## Performance Evaluation

The project includes experiments to evaluate autonomous driving performance.

### Bang-Bang Controller: Speed Tests

The controller was tested at different speeds over three laps.

| Speed | Frames Off Line |
|---:|---:|
| 2 | 0 |
| 4 | 0 |
| 6 | 0 |
| 8 | 0 |
| 10 | 136 |
| 12 | 238 |

The highest tested speed with zero frames off the line was 8.

### Proportional Controller: KP Tuning

Different proportional gain values were tested at speeds 5 and 8.

| KP | Speed 5: Frames Off | Speed 5: Wobble | Speed 8: Frames Off | Speed 8: Wobble |
|---:|---:|---:|---:|---:|
| 0.01 | 780 | 0.008 | 851 | 0.008 |
| 0.03 | 0 | 0.108 | 121 | 0.047 |
| 0.05 | 0 | 0.213 | 0 | 0.192 |
| 0.08 | 0 | 0.361 | 0 | 0.309 |
| 0.15 | 0 | 0.672 | 0 | 0.627 |

These experiments demonstrate how the proportional gain affects steering behavior and tracking performance.

### Look-Ahead Distance Tests

The sensor look-ahead distance was tested using three configurations.

| Sensor Distance | Frames Off Line | Average Wobble |
|---:|---:|---:|
| 25 | 114 | 0.138 |
| 40 | 153 | 0.181 |
| 60 | 95 | 0.168 |

The distance of 60 was selected because it produced the lowest number of frames off the line among the tested configurations.

### Wobble Measurement

The Wobble Meter measures changes in steering commands over time.

The total wobble is calculated as:

\[
Wobble = \sum |steer_{current} - steer_{previous}|
\]

Average wobble is calculated by dividing the accumulated wobble by the number of frames:

\[
Average\ Wobble = \frac{Total\ Wobble}{Frames}
\]

This metric helps evaluate the smoothness and stability of the vehicle's steering behavior.

---

## Safety Mechanisms

### Line-Loss Detection

A safety mechanism monitors sensor readings continuously.

If none of the sensors detects the track for 30 consecutive frames:

- The vehicle stops.
- The autonomous driving process is interrupted.
- A warning message is displayed:

`LINE LOST: STOPPED`

This prevents the vehicle from continuing uncontrolled movement after losing the track.

### Adaptive Speed Control

The vehicle adjusts its speed based on the steering correction.

- During sharper turns, the speed is reduced to 3.0.
- During straighter sections, the speed is increased to 5.0.

This helps reduce instability when navigating curves.

---

## Controls

| Key | Action |
|---|---|
| ← | Steer left |
| → | Steer right |
| A | Toggle autonomous driving |
| R | Reset the vehicle and simulation |
| ESC | Exit the application |

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YeghisheMakuchyan/self-driving-2d.git
cd self-driving-2d
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install pygame
```

---

## Running the Project

Run the simulation with:

```bash
python main.py
```

---


## Project Structure

```text
self-driving-2d/
│
├── assets/
│   └── demo videos
│
├── docs/
│   ├── Week-1-Autonomous-Driving-Research.pdf
│   ├── Week-2-Make-a-Car-Drive-Itself.pdf
│   └── README.md
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

The virtual environment (`venv/`) is created locally and excluded from the GitHub repository using `.gitignore`.

---
## Project Documentation

This project was developed as part of a two-week autonomous driving internship.

The documentation is available below:

- [Week 1 – Autonomous Driving Research](docs/Week-1-Autonomous-Driving-Research.pdf)
- [Week 2 – Make a Car Drive Itself](docs/Week-2-Make-a-Car-Drive-Itself.pdf)

Week 1 covers autonomous driving concepts, sensors, perception, planning, and existing autonomous driving systems.

Week 2 documents the implementation of the 2D self-driving car, including sensor-based line detection, steering control, safety mechanisms, and performance experiments.
---

## Technologies

- **Python 3.11** — Main programming language
- **Pygame 2.6.1** — 2D simulation and visualization
- **Git** — Version control
- **GitHub** — Source code hosting and project history
- **Visual Studio Code** — Development environment

---

## Limitations

This project is an educational 2D simulation, not a real autonomous vehicle system.

It uses simplified virtual sensors and a predefined track. It does not include real-world perception systems, camera processing, LiDAR, radar, traffic understanding, or real vehicle hardware.

Nevertheless, it provides a practical introduction to autonomous driving concepts, feedback control, sensor-based decision-making, and performance optimization.

---

## Final Result

The final project demonstrates a working autonomous line-following vehicle with:

- Five virtual line sensors.
- Proportional steering control.
- Adaptive speed adjustment.
- Line-loss detection and emergency stopping.
- Steering stability measurement.
- Lap counting and timing.
- Configurable look-ahead distance.

The project was built incrementally, tested through experiments, and improved based on measured performance.

**Repository:** [self-driving-2d](https://github.com/YeghisheMakuchyan/self-driving-2d)
