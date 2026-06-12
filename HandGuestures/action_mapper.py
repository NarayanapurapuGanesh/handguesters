# action_mapper.py
import pyautogui
import time
import config

class ActionMapper:
    def __init__(self):
        self.last_click = 0
        self.is_dragging = False

    def execute(self, mode, data, cursor_pos):
        x, y = cursor_pos
        
        # Ensure we release drag if not in DRAG mode
        if mode != "DRAG" and self.is_dragging:
            pyautogui.mouseUp()
            self.is_dragging = False
        
        # 1. MOVE
        if mode == "MOVE":
            pass

        # 2. LEFT CLICK / DOUBLE CLICK
        elif mode == "LEFT_CLICK":
            now = time.time()
            if (now - self.last_click) > config.CLICK_COOLDOWN:
                # Check for Double Click
                if (now - self.last_click) < config.DOUBLE_CLICK_TIME:
                    pyautogui.doubleClick()
                else:
                    pyautogui.click()
                self.last_click = now

        # 3. RIGHT CLICK
        elif mode == "RIGHT_CLICK":
            now = time.time()
            if (now - self.last_click) > config.CLICK_COOLDOWN:
                pyautogui.rightClick()
                self.last_click = now

        # 4. DRAG
        elif mode == "DRAG":
            if not self.is_dragging:
                pyautogui.mouseDown()
                self.is_dragging = True
            
        # 5. ZOOM
        elif mode == "ZOOM" and data:
            current_dist = data.get('dist', 0)
            if not hasattr(self, 'last_zoom_dist') or self.last_zoom_dist is None:
                self.last_zoom_dist = current_dist
                return

            delta = current_dist - self.last_zoom_dist
            
            # Threshold to prevent jitter
            if abs(delta) > 2.0: # Pixel distance change
                # Zoom In (Pinch Out)
                if delta > 0:
                    pyautogui.scroll(10) # Adjust sensitivity
                # Zoom Out (Pinch In)
                else:
                    pyautogui.scroll(-10)
                
                self.last_zoom_dist = current_dist
        
        # Reset Zoom state if not zooming
        if mode != "ZOOM":
            self.last_zoom_dist = None

    def move_to_cursor(self, x, y):
        """Move the actual OS mouse."""
        pyautogui.moveTo(x, y, _pause=False)
