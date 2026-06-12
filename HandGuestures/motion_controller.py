# motion_controller.py
import numpy as np
import config
import utils

class MotionController:
    def __init__(self):
        # Current cursor position (float for precision)
        self.cursor_x = 0.0
        self.cursor_y = 0.0
        
        # Velocity vector
        self.vel_x = 0.0
        self.vel_y = 0.0
        
        # Previous target position (for raw delta calc)
        self.prev_target_x = 0.0
        self.prev_target_y = 0.0
        
        # Initialize screen dimensions (will be updated on first update if needed, 
        # but generally mapped to 0..ScreenW, 0..ScreenH externally)
        # However, this controller logic mostly deals with the "virtual" cursor space.
        pass

    def update(self, target_x, target_y):
        """
        Update the physics simulation towards the target (finger) position.
        target_x, target_y: The raw mapped screen coordinates where the finger 'wants' to be.
        Returns: (int_x, int_y) - The new smooth cursor position.
        """
        
        # 1. Calculate the 'force' or distance to target
        # In a spring-damper system, force is proportional to distance
        diff_x = target_x - self.cursor_x
        diff_y = target_y - self.cursor_y
        
        # 2. Update Velocity (Acceleration)
        # Apply acceleration towards the target
        self.vel_x += diff_x * config.INERTIA_ACCEL * 0.01  # Scaling for stability
        self.vel_y += diff_y * config.INERTIA_ACCEL * 0.01

        # 3. Apply Damping (Friction)
        # This prevents overshooting and makes it feel like it has weight
        self.vel_x *= config.INERTIA_DAMPING
        self.vel_y *= config.INERTIA_DAMPING

        # 4. Dead Zone Optimization
        # If velocity is extremely low, kill it to prevent micro-jitters
        if abs(self.vel_x) < config.MIN_VELOCITY_THRESHOLD:
            self.vel_x = 0
        if abs(self.vel_y) < config.MIN_VELOCITY_THRESHOLD:
            self.vel_y = 0

        # 5. Update Position
        self.cursor_x += self.vel_x
        self.cursor_y += self.vel_y
        
        # Return as integers for PyAutoGUI
        return int(self.cursor_x), int(self.cursor_y)
    
    def reset(self, x, y):
        """Immediately teleport to a position (e.g. on mode switch)"""
        self.cursor_x = float(x)
        self.cursor_y = float(y)
        self.vel_x = 0
        self.vel_y = 0
