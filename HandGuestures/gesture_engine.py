# gesture_engine.py
import collections
import time
import config
import utils

class GestureEngine:
    # MODES
    MODE_MOVE = "MOVE"              # Open Palm
    MODE_LEFT_CLICK = "LEFT_CLICK"  # Index+Thumb Pinch
    MODE_RIGHT_CLICK = "RIGHT_CLICK"# Middle+Thumb Pinch
    MODE_DRAG = "DRAG"              # Fist (All fingers closed)
    MODE_ZOOM = "ZOOM"              # Index+Middle V-shape
    MODE_IDLE = "IDLE"              # No consistent gesture

    def __init__(self):
        self.history = collections.deque(maxlen=config.GESTURE_HISTORY_SIZE)
        self.current_state = self.MODE_IDLE
        self.last_state_change = 0

    def process(self, lm_list):
        """
        Input: Landmark list.
        Output: Stable Gesture Mode, Extra Data (e.g. Zoom Dist)
        """
        if not lm_list:
            return self.MODE_IDLE, None

        # 1. Raw Detection
        raw_gesture = self._detect_raw(lm_list)
        
        # 2. Buffer for Stability
        self.history.append(raw_gesture)
        
        # Check stability: All frames in buffer must match to switch
        # Exception: Clicks might be momentary (1-2 frames), but we can handle that via ActionMapper logic 
        # or require a quick hold.
        # Strict approach:
        if self.history.count(raw_gesture) == config.GESTURE_HISTORY_SIZE:
            new_state = raw_gesture
        else:
            new_state = self.current_state # Hold previous stable state

        # 3. Mode Locking (Debounce)
        if new_state != self.current_state:
            now = time.time()
            if (now - self.last_state_change) > config.GESTURE_LOCK_DURATION:
                self.current_state = new_state
                self.last_state_change = now
        
        # 4. Extract Data
        data = {}
        if self.current_state == self.MODE_ZOOM:
            # Distance between index and middle
            i_tip = lm_list[8]
            m_tip = lm_list[12]
            data['dist'] = utils.calculate_distance((i_tip[1], i_tip[2]), (m_tip[1], m_tip[2]))

        return self.current_state, data

    def _detect_raw(self, lms):
        """Classify gesture based on geometry."""
        # Fingers Up/Down
        fingers = self._get_fingers_status(lms) # [Thumb, Index, Middle, Ring, Pinky]
        
        # Coordinates
        x4, y4 = lms[4][1], lms[4][2] # Thumb Tip
        x8, y8 = lms[8][1], lms[8][2] # Index Tip
        x12, y12 = lms[12][1], lms[12][2] # Middle Tip

        dist_index_thumb = utils.calculate_distance((x4, y4), (x8, y8))
        norm_dist_index = dist_index_thumb / config.FRAME_HEIGHT
        
        dist_middle_thumb = utils.calculate_distance((x4, y4), (x12, y12))
        norm_dist_middle = dist_middle_thumb / config.FRAME_HEIGHT

        # 1. FIST / DRAG: All fingers closed (except maybe thumb)
        # 0 0 0 0 0 or 1 0 0 0 0 
        num_up = sum(fingers[1:]) # Count non-thumb fingers up
        if num_up == 0:
            return self.MODE_DRAG

        # 2. LEFT CLICK: Pinch Index + Thumb.
        if norm_dist_index < config.PINCH_THRESHOLD:
             # Ensure Middle is UP to avoid confusion with FIST or Multi-pinch
             if fingers[2] == 1:
                return self.MODE_LEFT_CLICK
             # If Middle is DOWN, it might be a Fist or Drag. 
             # But if Index+Thumb are pinched and others are down, it's ambiguous.
             # Let's say: If Index+Thumb Pinch AND Middle is UP -> Left Click.
             
        # 3. RIGHT CLICK: Pinch Middle + Thumb
        if norm_dist_middle < config.PINCH_THRESHOLD:
            # Ensure Index is UP (or verify context)
            if fingers[1] == 1:
                return self.MODE_RIGHT_CLICK

        # 4. ZOOM: Index + Middle UP. Others DOWN.
        if fingers == [1, 1, 1, 0, 0] or fingers == [0, 1, 1, 0, 0]:
             return self.MODE_ZOOM

        # 5. MOVE: Open Palm or Point
        if num_up >= 4:
            return self.MODE_MOVE
            
        # Pointing (Index only)
        if fingers[1] == 1 and num_up == 1:
             return self.MODE_MOVE

        return self.MODE_IDLE

    def _get_fingers_status(self, lm_list):
        """Returns [1,0,0,0,0] for fingers up."""
        fingers = []
        # Thumb (Check X) - simplified
        if lm_list[4][1] < lm_list[3][1]: # Right hand assumption (mirrored)
            fingers.append(1)
        else:
            fingers.append(0)
            
        # Others (Check Y)
        # Tip < PIP
        tips = [8, 12, 16, 20]
        pips = [6, 10, 14, 18]
        for t, p in zip(tips, pips):
            if lm_list[t][2] < lm_list[p][2]:
                fingers.append(1)
            else:
                fingers.append(0)
        return fingers
