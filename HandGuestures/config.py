# config.py - Virtual Trackpad Configuration

# -----------------------------------------------------------------------------
# CAMERA
# -----------------------------------------------------------------------------
CAMERA_INDEX = 0
FRAME_WIDTH = 640
FRAME_HEIGHT = 480
FPS_LIMIT = 60

# -----------------------------------------------------------------------------
# HAND TRACKING
# -----------------------------------------------------------------------------
MIN_DETECTION_CONFIDENCE = 0.75
MIN_TRACKING_CONFIDENCE = 0.75
MAX_NUM_HANDS = 1
COLOR_HAND_LANDMARKS = (0, 255, 0)
COLOR_HAND_CONNECTIONS = (0, 255, 255)

# -----------------------------------------------------------------------------
# TRACKPAD PHYSICS (The "Iron Man" Feel)
# -----------------------------------------------------------------------------
# Sensitivity: How much cursor moves per pixel of hand movement
# Higher = Faster cursor. Lower = More precision.
SENSITIVITY_X = 3.5
SENSITIVITY_Y = 3.5

# Inertia / Physics
# Friction: 0.0 (slider) to 1.0 (sticky).
FRICTION = 0.88         # Velocity retention per frame (0.9 = Glide, 0.5 = Stiff)
ACCELERATION_FACTOR = 1.2 # Multiplier for hand input force
MAX_VELOCITY = 80.0       # Cap speed to prevent flying off screen

# Deadzone: Ignore small jitters (in pixels)
DEADZONE_RADIUS = 2.0 

# -----------------------------------------------------------------------------
# GESTURE RECOGNITION
# -----------------------------------------------------------------------------
# Stability: How many frames a gesture must be held
GESTURE_HISTORY_SIZE = 5      
GESTURE_LOCK_DURATION = 0.6   # Seconds to lock mode after switching

# Thresholds (Normalized Distance 0.0 to 1.0 relative to frame height)
PINCH_THRESHOLD = 0.05
FIST_THRESHOLD_AVG = 0.0      # Not used directly if we use finger states
ZOOM_START_DIST = 0.05

# -----------------------------------------------------------------------------
# ACTION TIMING
# -----------------------------------------------------------------------------
CLICK_COOLDOWN = 0.3
DOUBLE_CLICK_TIME = 0.3
SCROLL_SPEED = 4.0
SCROLL_COOLDOWN = 0.05

# -----------------------------------------------------------------------------
# UI COLORS
# -----------------------------------------------------------------------------
COLOR_TEXT = (255, 255, 255)
COLOR_HUD_BG = (20, 20, 20)
COLOR_POINTER = (0, 255, 255) # Cyan for Iron Man look

# -----------------------------------------------------------------------------
# VIRTUAL TRACKPAD CONTACT
# -----------------------------------------------------------------------------

# Palm must be visible & stable to enable movement
TRACKPAD_CONTACT_FRAMES = 3   # Frames required to "touch" pad
TRACKPAD_RELEASE_FRAMES = 4   # Frames to "lift" from pad


SCROLL_SPEED = 4.0

# -----------------------------------------------------------------------------
# SCROLL PHYSICS (TRACKPAD STYLE)
# -----------------------------------------------------------------------------

SCROLL_FRICTION = 0.85
SCROLL_MAX_SPEED = 40.0
