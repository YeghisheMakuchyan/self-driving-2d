# self-driving-2d

# 2D Autonomous Car Simulation

A 2D autonomous driving simulation built with Python and Pygame. The project demonstrates how a vehicle can detect a track, make steering decisions, and follow the track autonomously using sensor-based control.

## Project Overview

The goal of this project is to develop a simple autonomous vehicle simulation and explore the basic principles of self-driving cars.

The car can be controlled manually or operate in autonomous mode. In autonomous mode, virtual sensors detect the track, and a Proportional Controller calculates the steering direction.

## Features

- **Manual Driving:** Control the car using keyboard input.
- **Sensor System:** Five virtual sensors detect the track.
- **Autonomous Driving:** Follow the track using a Proportional Controller.
- **Wobble Meter:** Measure steering smoothness.
- **Fail-safe System:** Stop the car after 30 consecutive frames without track detection.
- **Adaptive Speed Control:** Reduce speed during turns and increase it on straight sections.
- **Lap Counter and Timer:** Count completed laps and measure lap times.
- **Look-ahead Sensors:** Adjust sensor distance to improve track detection.

## Technologies Used

- Python 3.11.9
- Pygame 2.6.1
- Git
- GitHub

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/YeghisheMakuchyan/self-driving-2d.git
   ```

2. Navigate to the project directory:

   ```bash
   cd self-driving-2d
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate the virtual environment:

   **Windows:**
   ```bash
   venv\Scripts\activate
   ```

5. Install Pygame:

   ```bash
   pip install pygame==2.6.1
   ```

## How to Run

Run the simulation using:

```bash
python main.py
```

## Controls

| Key | Action |
|---|---|
| Left Arrow | Steer left |
| Right Arrow | Steer right |
| Up Arrow | Increase speed |
| Down Arrow | Decrease speed |
| A | Enable / Disable Autopilot |
| R | Reset the car |
| Esc | Exit the simulation |

## Autonomous Driving Configuration

The final autonomous driving configuration uses:

- **Controller:** Proportional Controller
- **Number of Sensors:** 5
- **Sensor Angles:** -40°, -20°, 0°, +20°, +40°
- **Proportional Gain:** KP = 0.05
- **Sensor Distance:** 60 pixels

## Project Structure

```text
self-driving-2d/
│
├── main.py
└── README.md
```

The `venv/` directory is a local virtual environment and should not be uploaded to the repository.

## Project Goal

This project was developed as a practical introduction to autonomous driving concepts, including sensor-based perception, steering control, safety mechanisms, and performance evaluation.
