# trackpad_controller.py
import pyautogui
import numpy as np
import config
import utils

# Safety: Fail-safe
pyautogui.FAILSAFE = False

class TrackpadController:
    def __init__(self):
        # Physics State
        self.vel_x = 0.0
        self.vel_y = 0.0
        
        # Previous Hand Position (for delta calc)
        self.prev_hand_x = None
        self.prev_hand_y = None
        
        # Current Cursor Position (Maintained internally for sub-pixel precision)
        # Initialize to center of screen usually, or get current
        screen_w, screen_h = pyautogui.size()
        self.cursor_x = screen_w / 2
        self.cursor_y = screen_h / 2
        
        # Screen Bounds
        self.screen_w = screen_w
        self.screen_h = screen_h

    def update(self, hand_x, hand_y, is_moving=True):
        """
        Update cursor physics based on hand position.
        hand_x, hand_y: Raw camera coordinates of the hand center.
        is_moving: If False (e.g. gesture is not 'MOVE'), we only apply friction, no input.
        """
        
        # 1. Calculate Input Force (Delta)
        if self.prev_hand_x is None:
            self.prev_hand_x = hand_x
            self.prev_hand_y = hand_y
            return int(self.cursor_x), int(self.cursor_y)

        dx = 0.0
        dy = 0.0

        if is_moving:
            raw_dx = hand_x - self.prev_hand_x
            raw_dy = hand_y - self.prev_hand_y
            
            # Deadzone Check
            dist = (raw_dx**2 + raw_dy**2)**0.5
            if dist > config.DEADZONE_RADIUS:
                dx = raw_dx * config.SENSITIVITY_X * config.ACCELERATION_FACTOR
                dy = raw_dy * config.SENSITIVITY_Y * config.ACCELERATION_FACTOR
        
        # Update references
        self.prev_hand_x = hand_x
        self.prev_hand_y = hand_y

        # 2. Apply Physics (Velocity + Friction)
        # Add input acceleration
        self.vel_x += dx
        self.vel_y += dy
        
        # Apply Friction (Damping)
        self.vel_x *= config.FRICTION
        self.vel_y *= config.FRICTION
        
        # Cap Velocity (Safety)
        speed = (self.vel_x**2 + self.vel_y**2)**0.5
        if speed > config.MAX_VELOCITY:
            scale = config.MAX_VELOCITY / speed
            self.vel_x *= scale
            self.vel_y *= scale
            
        # Stop completely if very slow (avoid drift)
        if abs(self.vel_x) < 0.1: self.vel_x = 0
        if abs(self.vel_y) < 0.1: self.vel_y = 0

        # 3. Update Cursor Position
        self.cursor_x += self.vel_x
        self.cursor_y += self.vel_y
        
        # 4. Clamp to Screen
        self.cursor_x = utils.clamp(self.cursor_x, 0, self.screen_w - 1)
        self.cursor_y = utils.clamp(self.cursor_y, 0, self.screen_h - 1)
        
        return int(self.cursor_x), int(self.cursor_y)

    def reset_anchor(self, hand_x, hand_y):
        """Reset the delta calculation anchor (e.g. after a click or pause)"""
        self.prev_hand_x = hand_x
        self.prev_hand_y = hand_y
