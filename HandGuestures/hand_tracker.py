# hand_tracker.py
import cv2
import mediapipe as mp
import config

class HandTracker:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=config.MAX_NUM_HANDS,
            min_detection_confidence=config.MIN_DETECTION_CONFIDENCE,
            min_tracking_confidence=config.MIN_TRACKING_CONFIDENCE
        )
        self.mp_draw = mp.solutions.drawing_utils
        self.results = None

    def find_hands(self, img, draw=True):
        """
        Process the image and find hands.
        Returns the image with drawings (if draw=True).
        """
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(img_rgb)

        if self.results.multi_hand_landmarks:
            for hand_lms in self.results.multi_hand_landmarks:
                if draw:
                    self.mp_draw.draw_landmarks(
                        img, 
                        hand_lms, 
                        self.mp_hands.HAND_CONNECTIONS,
                        self.mp_draw.DrawingSpec(color=config.COLOR_HAND_LANDMARKS, thickness=2, circle_radius=2),
                        self.mp_draw.DrawingSpec(color=config.COLOR_HAND_CONNECTIONS, thickness=2, circle_radius=2)
                    )
        return img

    def find_position(self, img):
        """
        Returns a list of landmarks for the first detected hand.
        Format: [[id, x, y], ...] where x, y are pixel coordinates.
        """
        lm_list = []
        if self.results.multi_hand_landmarks:
            # We only care about the first hand detected (index 0)
            my_hand = self.results.multi_hand_landmarks[0]
            
            h, w, c = img.shape
            for id, lm in enumerate(my_hand.landmark):
                cx, cy = int(lm.x * w), int(lm.y * h)
                lm_list.append([id, cx, cy])
        
        return lm_list
