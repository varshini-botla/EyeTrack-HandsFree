import cv2
import mediapipe as mp
import pyautogui

# Function to smooth coordinates, preventing jittery movements 
def smooth(coordinates, alpha=0.5): 
    # Initialize previous_coordinates attribute if it doesn't exist 
    if not hasattr(smooth, 'previous_coordinates'): 
        smooth.previous_coordinates = coordinates 
 
    smoothed_coordinates = []  # List to store the smoothed coordinates 
    for (x, y), (prev_x, prev_y) in zip(coordinates, smooth.previous_coordinates): 
        # Apply smoothing formula to each coordinate 
        smoothed_x = int(prev_x * alpha + x * (1 - alpha)) 
        smoothed_y = int(prev_y * alpha + y * (1 - alpha)) 
        smoothed_coordinates.append((smoothed_x, smoothed_y)) 
 
    # Save smoothed coordinates for the next frame 
    smooth.previous_coordinates = smoothed_coordinates 
    return smoothed_coordinates 
 
# Initialize the webcam and MediaPipe face mesh solution 
cam = cv2.VideoCapture(0)  # Start webcam capture 
face_mesh = mp.solutions.face_mesh.FaceMesh(refine_landmarks=True)  # Initialize face mesh detector 
screen_w, screen_h = pyautogui.size()  # Get the screen width and height 
 
# Initialize feedback variables for visual display 
blink_feedback = ""  # Text feedback for blink detection 
movement_feedback = ""  # Text feedback for cursor movement 
 
while True: 
    # Capture frame from webcam 
    _, frame = cam.read() 
    frame = cv2.flip(frame, 1)  # Flip the frame horizontally for a mirror view 
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)  # Convert frame to RGB format for MediaPipe 
 
    # Process the frame with MediaPipe's face mesh solution 
    output = face_mesh.process(rgb_frame) 
    landmark_points = output.multi_face_landmarks  # Extract face landmarks from the output 
 
    frame_h, frame_w, _ = frame.shape  # Get the frame's dimensions (height and width) 
 
    if landmark_points:  # Check if landmarks are detected 
        landmarks = landmark_points[0].landmark  # Get the first face's landmarks 
 
        # Map the landmarks to 2D coordinates on the frame 
        coordinates = [(int(landmark.x * frame_w), int(landmark.y * frame_h)) for landmark in landmarks[:468]] 
        smoothed_coordinates = smooth(coordinates)  # Smooth the coordinates 
 
        # Draw circles at each smoothed landmark position 
        for (x, y) in smoothed_coordinates: 
            cv2.circle(frame, (x, y), 3, (0, 255, 0))  # Draw circle with green color 
 
        x, y = smoothed_coordinates[1]  # Select a specific landmark (index 1 for control point) 
 
        # Set a threshold for detecting a blink (when the distance between two landmarks is small) 
        click_threshold = 5 
 
        # Check if the eye blink is detected by comparing vertical distance between landmarks 145 and 159 
        if abs(coordinates[145][1] - coordinates[159][1]) < click_threshold: 
            pyautogui.click()  # Perform a mouse click 
            pyautogui.sleep(0.2)  # Wait briefly before next action to prevent multiple clicks 
            blink_feedback = "Blink Detected"  # Provide feedback for blink detection 
 
        else: 
            blink_feedback = ""  # Clear blink feedback if no blink is detected 
 
        # Map the face mesh coordinates to screen coordinates 
        screen_x = int(screen_w * x / frame_w) 
        screen_y = int(screen_h * y / frame_h) 
 
        pyautogui.moveTo(screen_x, screen_y)  # Move the mouse to the new coordinates 
        movement_feedback = "Cursor is Active"  # Provide feedback for cursor movement 
 
    else: 
        # If no landmarks are detected, reset the feedback messages 
        blink_feedback = "Cursor is not active " 
        movement_feedback = "" 
 
    # Display the feedback text on the frame (blink and movement status) 
    cv2.putText(frame, blink_feedback, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)  # Red color for blink feedback 
    cv2.putText(frame, movement_feedback, (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)  # Green color for movement feedback 
 
    # Show the frame in a window with title "Eye Controlled Mouse" 
    cv2.imshow('Eye Controlled Mouse', frame) 
 
    # Exit the loop if the user presses the 'q' key 
    if cv2.waitKey(1) & 0xFF == ord('q'): 
        break 
 
# Release the webcam and close any OpenCV windows 
cam.release() 
cv2.destroyAllWindows()
