
"""Assignment 1: Make a Car Drive Itself - starter code."""

import math
import pygame
import time

# ---------------- Settings ----------------

WIDTH, HEIGHT = 900, 600

BG_COLOR = (235, 235, 225)
LINE_COLOR = (40, 40, 40)
CAR_COLOR = (220, 60, 50)
SENSOR_COLOR = (0, 120, 255)

FPS = 60
TURN_RATE = 4.0

START = (450, 115, 0)
SENSOR_ANGLES = [-40, -20, 0, 20, 40]
SENSOR_DISTANCE = 40
KP = 0.025
OBSTACLE_COLOR = (220, 40, 40)
OBSTACLE_RADIUS = 12

class Car:
    def __init__(self, x, y, heading):
        self.x = x
        self.y = y
        self.heading = heading
        self.speed = 5.0

    def move(self, steer):
        """steer: -1.0 = full left, 0.0 = straight, +1.0 = full right."""
        # TODO Step 7
        steer = max(-1.0, min(1.0, steer))

        self.heading += steer * TURN_RATE

        rad = math.radians(self.heading)

        self.x += math.cos(rad) * self.speed
        self.y += math.sin(rad) * self.speed

    def draw(self, screen):
        rad = math.radians(self.heading)

        nose = (
            self.x + math.cos(rad) * 14,
            self.y + math.sin(rad) * 14
        )

        left = (
            self.x + math.cos(rad + 2.5) * 10,
            self.y + math.sin(rad + 2.5) * 10
        )

        right = (
            self.x + math.cos(rad - 2.5) * 10,
            self.y + math.sin(rad - 2.5) * 10
        )

        pygame.draw.polygon(
            screen, CAR_COLOR, [nose, left, right]
        )



def get_track_points():
    """Generate the racing circuit coordinates."""

    points = [
        (450, 115), (620, 115), (735, 125),
        (800, 175), (820, 235), (790, 290),
        (740, 325), (675, 325), (625, 295),
        (590, 255), (550, 245), (515, 265),
        (495, 310), (485, 365), (455, 415),
        (405, 450), (340, 465), (280, 450),
        (230, 415), (195, 365), (180, 305),
        (190, 250), (220, 215), (270, 200),
        (320, 210), (365, 235), (405, 225),
        (430, 195), (440, 155), (420, 125),
        (370, 105), (310, 100), (245, 110),
        (180, 130), (125, 125), (90, 95),
        (90, 60), (130, 40), (195, 45),
        (265, 65), (345, 90),
    ]

    smooth_points = []
    steps = 15
    count = len(points)

    for i in range(count):
        p0 = points[(i - 1) % count]
        p1 = points[i]
        p2 = points[(i + 1) % count]
        p3 = points[(i + 2) % count]

        for step in range(steps):
            t = step / steps
            t2 = t * t
            t3 = t2 * t

            x = 0.5 * (
                2 * p1[0]
                + (-p0[0] + p2[0]) * t
                + (2*p0[0] - 5*p1[0] + 4*p2[0] - p3[0]) * t2
                + (-p0[0] + 3*p1[0] - 3*p2[0] + p3[0]) * t3
            )

            y = 0.5 * (
                2 * p1[1]
                + (-p0[1] + p2[1]) * t
                + (2*p0[1] - 5*p1[1] + 4*p2[1] - p3[1]) * t2
                + (-p0[1] + 3*p1[1] - 3*p2[1] + p3[1]) * t3
            )

            smooth_points.append((int(x), int(y)))

    return smooth_points


def make_track():
    """Create the logical track used by the sensors."""

    track = pygame.Surface((WIDTH, HEIGHT))
    track.fill(BG_COLOR)

    smooth_points = get_track_points()

    pygame.draw.lines(
        track, LINE_COLOR, True, smooth_points, 56
    )

    for point in smooth_points:
        pygame.draw.circle(track, LINE_COLOR, point, 28)

    return track

def make_visual_track():
    """Create the visual racing circuit."""

    visual = pygame.Surface((WIDTH, HEIGHT))

    GRASS = (76, 145, 70)
    ROAD_BORDER = (220, 220, 210)
    ASPHALT = (65, 68, 72)
    WHITE = (245, 245, 245)

    visual.fill(GRASS)

    smooth_points = get_track_points()

    # Outer road border
    pygame.draw.lines(
        visual,
        ROAD_BORDER,
        True,
        smooth_points,
        74
    )

    for point in smooth_points:
        pygame.draw.circle(visual, ROAD_BORDER, point, 37)

    # Asphalt surface
    pygame.draw.lines(
        visual,
        ASPHALT,
        True,
        smooth_points,
        64
    )

    for point in smooth_points:
        pygame.draw.circle(visual, ASPHALT, point, 32)

    # Dashed center line
    for i in range(0, len(smooth_points), 30):
        segment = smooth_points[i:i + 12]

        if len(segment) > 1:
            pygame.draw.lines(
                visual,
                WHITE,
                False,
                segment,
                2
            )

    return visual

def create_obstacle(x, y):
    """Create an obstacle at the given position."""
    return {
        "x": x,
        "y": y,
        "radius": OBSTACLE_RADIUS
    }
def detect_obstacle(car, obstacles, detection_distance=90):
    """Detect an obstacle in front of the car."""

    for obstacle in obstacles:
        distance = math.hypot(
            obstacle["x"] - car.x,
            obstacle["y"] - car.y
        )
        angle_to_obstacle = math.degrees(
            math.atan2(
                obstacle["y"] - car.y,
                obstacle["x"] - car.x
            )
        )

        angle_difference = (
            angle_to_obstacle - car.heading + 180
        ) % 360 - 180

        if (
            distance <= detection_distance + obstacle["radius"]
            and abs(angle_difference) < 45
        ):
            return obstacle

    return None
def avoid_obstacle(car, obstacle):
    """Choose a smooth steering direction to avoid an obstacle."""

    obstacle_angle = math.degrees(
        math.atan2(
            obstacle["y"] - car.y,
            obstacle["x"] - car.x
        )
    )

    angle_difference = (
        obstacle_angle - car.heading + 180
    ) % 360 - 180

    if angle_difference >= 0:
        return -0.6

    return 0.6



# ---------------- SENSE ----------------

def sensor_points(car):
    """Return a list of (x, y) points just ahead of the car."""
    
    
    points = []

    for angle in SENSOR_ANGLES:
        rad = math.radians(car.heading + angle)

        sx = car.x + math.cos(rad) * SENSOR_DISTANCE
        sy = car.y + math.sin(rad) * SENSOR_DISTANCE

        points.append((sx, sy))

    return points


def read_sensors(car, track):
    """Return one True/False per sensor point: is it on the dark line?"""
    readings = []

    for x, y in sensor_points(car):
        readings.append(on_line(track, x, y))

    return readings


# ---------------- THINK ----------------
last_steer = 0.0

def brain(readings):
    """Turn sensor readings into a steering value."""
    global last_steer

    seen = [
        angle
        for angle, on in zip(SENSOR_ANGLES, readings)
        if on
    ]

    if not seen:
        return last_steer

    error = sum(seen) / len(seen)

    last_steer = KP * error

    return last_steer

def find_nearest_path_index(car, path_points, last_index):
    """Find the nearest path point while preserving forward progress."""

    best_index = last_index
    best_distance = float("inf")

    count = len(path_points)

    for offset in range(30):
        index = (last_index + offset) % count
        px, py = path_points[index]

        distance = math.hypot(
            px - car.x,
            py - car.y
        )

        if distance < best_distance:
            best_distance = distance
            best_index = index

    return best_index

def get_lookahead_point(path_points, nearest_index, lookahead=25):
    """Select a point ahead on the track."""

    target_index = (
        nearest_index + lookahead
    ) % len(path_points)

    return path_points[target_index]

def calculate_steering(car, target):
    """Calculate steering toward the look-ahead target."""

    target_x, target_y = target

    desired_heading = math.degrees(
        math.atan2(
            target_y - car.y,
            target_x - car.x
        )
    )

    angle_error = (
        desired_heading - car.heading + 180
    ) % 360 - 180

    steer = angle_error / 60.0

    return max(-1.0, min(1.0, steer))


# ---------------- Manual driving ----------------

def keyboard_steer():
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        return -1.0

    if keys[pygame.K_RIGHT]:
        return 1.0

    return 0.0


def on_line(track, x, y):
    """True if the point is inside the window and on the dark line."""

    if not (0 <= x < WIDTH and 0 <= y < HEIGHT):
        return False

    r, g, b, _ = track.get_at((int(x), int(y)))

    return r + g + b < 300


def main():
    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Self-driving 2D car")

    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 26)

    track = make_track()
    visual_track = make_visual_track()
    path_points = get_track_points()
    obstacles = [
        create_obstacle(620, 115)
    ]
    last_path_index = 0
    car = Car(*START)

    autopilot = False
    obstacle_state = "NORMAL"
    avoid_direction = 0.0
    active_obstacle = None
    avoid_heading = 0.0
    frames_off_line = 0
    steer = 0.0
    lost_frames = 0
    line_lost = False
    lap_count = 0
    last_lap_time = 0.0
    lap_start_time = time.time()
    previous_x = car.x
    previous_y = car.y

    running = True

    wobble = 0.0
    prev_steer = 0.0
    frames = 0
    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    running = False

                elif event.key == pygame.K_a:
                    autopilot = not autopilot

                    if autopilot:
                        lost_frames = 0
                        line_lost = False

                elif event.key == pygame.K_r:
                    car = Car(*START)
                    last_path_index = 0
                    lap_count = 0
                    last_lap_time = 0.0
                    lap_start_time = time.time()
                    previous_x = car.x
                    previous_y = car.y
                    lost_frames = 0
                    line_lost = False
                    obstacle_state = "NORMAL"
                    active_obstacle = None
                    avoid_direction = 0.0
                    avoid_heading = 0.0
                    frames_off_line = 0
                    wobble = 0.0
                    prev_steer = 0.0
                    frames = 0

                elif event.key == pygame.K_UP:
                    car.speed += 0.5
                    print("Speed:", car.speed)
                elif event.key == pygame.K_DOWN:
                    car.speed = max(0, car.speed - 0.5)
                    print("Speed:", car.speed)
        if autopilot:
            last_path_index = find_nearest_path_index(
                car,
                path_points,
                last_path_index
            )

        readings = read_sensors(car, track)
        detected_obstacle = detect_obstacle(car, obstacles)

        if detected_obstacle:
            print("OBSTACLE DETECTED!")
        
        if (
            autopilot
            and obstacle_state == "NORMAL"
            and not any(readings)
        ):
            lost_frames += 1
        else:
            lost_frames = 0

        if lost_frames >= 30:
            line_lost = True
            car.speed = 0.0

        target = None
        if autopilot:
            if detected_obstacle and obstacle_state == "NORMAL":
                obstacle_state = "AVOIDING"
                active_obstacle = detected_obstacle
                avoid_heading = car.heading

                obstacle_angle = math.degrees(
                    math.atan2(
                        detected_obstacle["y"] - car.y,
                        detected_obstacle["x"] - car.x
                    )
                )

                angle_difference = (
                    obstacle_angle - car.heading + 180
                ) % 360 - 180

                avoid_direction = -0.25 if angle_difference >= 0 else 0.25

            if obstacle_state == "AVOIDING":
                target = (
                    active_obstacle["x"] + 35,
                    active_obstacle["y"] + 34
                )

                steer = calculate_steering(car, target)
                

                if active_obstacle:
                    passed_obstacle = (
                        (car.x - active_obstacle["x"]) * math.cos(
                            math.radians(avoid_heading)
                        )
                        +
                        (car.y - active_obstacle["y"]) * math.sin(
                            math.radians(avoid_heading)
                        )               
                    ) > active_obstacle["radius"] + 15

                    if passed_obstacle:
                        obstacle_state = "RETURNING"

            elif obstacle_state == "RETURNING":
                target = get_lookahead_point(
                    path_points,
                    last_path_index,
                    lookahead=1
                )

                steer = calculate_steering(car, target)

                nearest_point = path_points[last_path_index]

                distance_to_path = math.hypot(
                    car.x - nearest_point[0],
                    car.y - nearest_point[1]
                )

                if distance_to_path < 18 and abs(steer) < 0.15:
                    obstacle_state = "NORMAL"
                    active_obstacle = None
                    avoid_direction = 0.0

            else:
                target = get_lookahead_point(
                    path_points,
                    last_path_index,
                    lookahead=15
                )  

                steer = calculate_steering(car, target)

            
        else:
            steer = keyboard_steer()
        if autopilot and not line_lost:
            if abs(steer) > 0.35:
                car.speed = 3.0
            else:
                car.speed = 5.0
        

        car.move(steer)

        if (
            previous_x < START[0] <= car.x
            and abs(previous_y - START[1]) < 20
            and abs(car.y - START[1]) < 20
        ):
            current_time = time.time()
            last_lap_time = current_time - lap_start_time
            lap_start_time = current_time
            lap_count += 1

        previous_x = car.x
        previous_y = car.y

        wobble += abs(steer - prev_steer)
        prev_steer = steer
        frames += 1

        if not on_line(track, car.x, car.y):
            frames_off_line += 1

        screen.blit(visual_track, (0, 0))
        for obstacle in obstacles:
            pygame.draw.circle(
                screen,
                OBSTACLE_COLOR,
                (obstacle["x"], obstacle["y"]),
                obstacle["radius"]
            )
        if autopilot and target is not None:
            pygame.draw.circle(
                screen,
                (255, 0, 255),
                (int(target[0]), int(target[1])),
                7
            )
        for angle, point, reading in zip(
                    SENSOR_ANGLES, sensor_points(car), readings
                ):
                    color = (0, 255, 0) if reading else (255, 0, 0)
                    pygame.draw.circle(
                        screen,
                        color,
                        (int(point[0]), int(point[1])),
                        5
                    )

        car.draw(screen)

        for (sx, sy) in sensor_points(car):
            pygame.draw.circle(
                screen, SENSOR_COLOR, (int(sx), int(sy)), 4
            )

        mode = "AUTOPILOT" if autopilot else "MANUAL"

        average_wobble = wobble / max(frames, 1)

        status = "LINE LOST: STOPPED" if line_lost else mode

        hud_lines = [
            status,
            f"Speed: {car.speed:.1f}",
            f"Steer: {steer:+.2f} | Frames off line: {frames_off_line}",
            f"Average Wobble: {average_wobble:.3f} | Laps: {lap_count}",
            f"Last lap: {last_lap_time:.2f}s",
            f"Obstacle State: {obstacle_state}",
            f"Obstacle Distance: {math.hypot(car.x - active_obstacle['x'], car.y - active_obstacle['y']):.1f}" if active_obstacle else "Obstacle Distance: None"
        ]

        for i, line in enumerate(hud_lines):
            screen.blit(
                font.render(line, True, (20, 20, 20)),
                (12, 12 + i * 24)
            )

        screen.blit(
            font.render(
                "[A] autopilot [R] reset [Esc] quit",
                True,
                (245, 245, 245)
            ),
            (12, HEIGHT - 30)
        )

        pygame.display.flip()
        clock.tick(FPS)

pygame.quit()


if __name__ == "__main__":
    main()
