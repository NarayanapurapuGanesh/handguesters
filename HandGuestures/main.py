# main.py
import cv2
import time
import config
from hand_tracker import HandTracker
from trackpad_controller import TrackpadController
from gesture_engine import GestureEngine
from action_mapper import ActionMapper

def main():
    # Setup
    cap = cv2.VideoCapture(config.CAMERA_INDEX)
    cap.set(3, config.FRAME_WIDTH)
    cap.set(4, config.FRAME_HEIGHT)

    tracker = HandTracker()
    trackpad = TrackpadController()
    gesture_engine = GestureEngine()
    mapper = ActionMapper()

    p_time = 0
    
    print("---------------------------------------------")
    print(" VIRTUAL TRACKPAD | IRON MAN INTERFACE")
    print("---------------------------------------------")

    while True:
        success, img = cap.read()
        if not success: break
        
        # Mirror for natural feel
        img = cv2.flip(img, 1)
        
        # 1. Hand Tracking
        img = tracker.find_hands(img)
        lm_list = tracker.find_position(img)
        
        current_mode = "SEARCHING"
        
        if lm_list:
            # 2. Get Center of Palm (Approximate using Node 0 or 9)
            # Node 9 (Middle Finger MCP) is a stable center point.
            # Node 0 (Wrist) is also good but moves with rotation.
            # Let's use Node 9.
            hand_center_x = lm_list[9][1]
            hand_center_y = lm_list[9][2]
            
            # 3. Determine Gesture
            current_mode, data = gesture_engine.process(lm_list)
            
            # 4. Update Physics (Relative Motion)
            # Only move cursor in MOVE or DRAG modes
            # If Zooming or Clicking, we usually Clamp movement or slow it down
            is_moving = (current_mode == GestureEngine.MODE_MOVE or current_mode == GestureEngine.MODE_DRAG)
            
            cursor_x, cursor_y = trackpad.update(hand_center_x, hand_center_y, is_moving=is_moving)
            
            # 5. Execute Actions (Click, Drag, etc)
            # Move the mouse physically
            mapper.move_to_cursor(cursor_x, cursor_y)
            # Perform clicks/drags
            mapper.execute(current_mode, data, (cursor_x, cursor_y))
            
            # Draw Pointer on Camera Feed for feedback
            cv2.circle(img, (hand_center_x, hand_center_y), 8, config.COLOR_POINTER, cv2.FILLED)

        else:
            # No Hand - Friction decays velocity naturally
            cursor_x, cursor_y = trackpad.update(0, 0, is_moving=False)
            # We don't reset anchor here, so if hand comes back, it might jump?
            # Better to reset anchor when hand reappears?
            trackpad.prev_hand_x = None 

        # 6. HUD
        c_time = time.time()
        fps = 1 / (c_time - p_time) if (c_time - p_time) > 0 else 0
        p_time = c_time
        
        cv2.putText(img, f"FPS: {int(fps)}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, config.COLOR_TEXT, 2)
        cv2.putText(img, f"MODE: {current_mode}", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, config.COLOR_POINTER, 2)

        # Show
        cv2.imshow("Virtual Trackpad", img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
