import cv2 # Access and work with Webcam
import mediapipe as mp # Detect body parts
import pygame # To make game window - visuals, control, etc.

# pose detection setup
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(min_detection_confidence=0.6, min_tracking_confidence=0.6)

# setup the pygame
pygame.init()

#car size has to be defined before using image 
car_width, car_height = 100, 160

#must set up display before loading the car and background image
screen = pygame.display.set_mode((800, 600))  # Any screen size 

car_img = pygame.image.load("car3.png").convert_alpha()
car_img = pygame.transform.scale(car_img, (car_width, car_height))

#Final Display and clock setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ghost Gear")
clock = pygame.time.Clock()

# load background image and scale to screen size
road_img = pygame.image.load("road.png").convert()
road_img = pygame.transform.scale(road_img, (WIDTH, HEIGHT))

# Car setup
car_x, car_y = WIDTH // 2, HEIGHT - car_height - 20
car_speed = 5

# Webcam setup
cap = cv2.VideoCapture(0)

#Movement Variable 
move_direction = "STOP"

def detect_movement(frame):
    global move_direction
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(frame_rgb)

    if results.pose_landmarks:
        lm = results.pose_landmarks.landmark

        # Get y positions of wrists and shoulders
        left_wrist_y = lm[mp_pose.PoseLandmark.LEFT_WRIST].y
        right_wrist_y = lm[mp_pose.PoseLandmark.RIGHT_WRIST].y
        left_shoulder_y = lm[mp_pose.PoseLandmark.LEFT_SHOULDER].y
        right_shoulder_y = lm[mp_pose.PoseLandmark.RIGHT_SHOULDER].y

        # Get x positions of wrists and shoulders
        left_wrist_x = lm[mp_pose.PoseLandmark.LEFT_WRIST].x
        right_wrist_x = lm[mp_pose.PoseLandmark.RIGHT_WRIST].x
        left_shoulder_x = lm[mp_pose.PoseLandmark.LEFT_SHOULDER].x
        right_shoulder_x = lm[mp_pose.PoseLandmark.RIGHT_SHOULDER].x

        # Gesture logic
        if left_wrist_y < left_shoulder_y and right_wrist_y < right_shoulder_y:
            move_direction = "FORWARD"
        elif left_wrist_y > left_shoulder_y and right_wrist_y > right_shoulder_y:
            move_direction = "BACKWARD"
        elif left_wrist_x < left_shoulder_x and right_wrist_x < right_shoulder_x:
            move_direction = "LEFT"
        elif left_wrist_x > left_shoulder_x and right_wrist_x > right_shoulder_x:
            move_direction = "RIGHT"
        else:
            move_direction = "STOP"
    else:
        move_direction = "STOP"

# To make the background move, we keep an offset that changes with car movement
bg_offset_y = 0

# Game loop
while True:
    ret, frame = cap.read() # grabs latest image from webcam
    if not ret:
        break

    # Flip image for mirrored webcam
    frame = cv2.flip(frame, 1)

    # Detect gesture
    detect_movement(frame)

    # Handling Events like quitting 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            cap.release()
            pygame.quit()
            exit()

    # Move car & adjust background offset for vertical movement (simulate road moving)
    if move_direction == "FORWARD":
        car_y -= car_speed
        bg_offset_y = (bg_offset_y + car_speed) % HEIGHT  # Loop the background vertically
    elif move_direction == "BACKWARD":
        car_y += car_speed
        bg_offset_y = (bg_offset_y - car_speed) % HEIGHT
    elif move_direction == "LEFT":
        car_x -= car_speed
    elif move_direction == "RIGHT":
        car_x += car_speed

    # Keep car on screen
    car_x = max(0, min(WIDTH - car_width, car_x))
    car_y = max(0, min(HEIGHT - car_height, car_y))

    # Draw moving background (draw twice for looping effect)
    screen.blit(road_img, (0, bg_offset_y - HEIGHT))
    screen.blit(road_img, (0, bg_offset_y))

    # Draw car image
    screen.blit(car_img, (car_x, car_y))

    # Display move direction
    font = pygame.font.SysFont(None, 36)
    text = font.render(f"Move: {move_direction}", True, (255, 255, 255))
    screen.blit(text, (10, 10))

    # Show webcam feed small in the top-right corner
    small_frame = cv2.resize(frame, (160, 120))
    frame_surface = pygame.surfarray.make_surface(cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB).swapaxes(0,1))
    screen.blit(frame_surface, (WIDTH - 170, 10))

    pygame.display.flip()
    clock.tick(30)
