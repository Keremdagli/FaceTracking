import cv2

class FaceTracker:
    """Performant face tracking module with multiple tracker options"""
    
    def __init__(self, tracker_type='KCF'):
        """
        Initialize face tracker
        
        Args:
            tracker_type: 'CSRT' (accurate), 'KCF' (balanced), 'MOSSE' (fastest)
        """
        self.tracker_type = tracker_type
        self.tracker = None
        self.face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        
    def _create_tracker(self):
        """Create tracker instance compatible with all OpenCV versions"""
        tracker_map = {
            'CSRT': 'TrackerCSRT_create',
            'KCF': 'TrackerKCF_create',
            'MOSSE': 'TrackerMOSSE_create'
        }
        
        tracker_name = tracker_map.get(self.tracker_type, tracker_map['KCF'])
        
        if hasattr(cv2, 'legacy'):
            return getattr(cv2.legacy, tracker_name)()
        
        if hasattr(cv2, tracker_name):
            return getattr(cv2, tracker_name)()
        
        raise RuntimeError(f"OpenCV tracker not found. Run: pip install opencv-contrib-python")
    
    def detect_face(self, frame):
        """Initial face detection"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
        
        if len(faces) > 0:
            face = max(faces, key=lambda f: f[2] * f[3])
            self.tracker = self._create_tracker()
            self.tracker.init(frame, tuple(face))
            return True, face
        return False, None
    
    def track(self, frame):
        """Track face in frame"""
        if self.tracker is None:
            return False, None
        
        success, box = self.tracker.update(frame)
        
        if success:
            return True, tuple(map(int, box))
        return False, None
    
    def validate_face(self, frame, box):
        """Validate if tracked region contains a face"""
        x, y, w, h = box
        
        if x < 0 or y < 0 or x+w > frame.shape[1] or y+h > frame.shape[0]:
            return False
        
        roi = frame[y:y+h, x:x+w]
        if roi.size == 0:
            return False
        
        gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.3, 3)
        
        return len(faces) > 0
    
    def reset(self):
        """Reset tracker"""
        self.tracker = None


def run_tracker(tracker_type='KCF', window_title='Face Tracking'):
    """
    Run face tracker with webcam
    
    Args:
        tracker_type: Type of tracker to use
        window_title: Window title for display
    """
    tracker = FaceTracker(tracker_type=tracker_type)
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open camera!")
        return
    
    print(f"Starting {tracker_type} tracker... Press 'q' to quit")
    tracking = False
    frame_count = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        frame_count += 1
        
        if not tracking:
            tracking, box = tracker.detect_face(frame)
            if tracking:
                print("Face detected, tracking started!")
        else:
            success, box = tracker.track(frame)
            if success:
                x, y, w, h = box
                
                if frame_count % 30 == 0:
                    if not tracker.validate_face(frame, box):
                        tracker.reset()
                        tracking = False
                        continue
                
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                cv2.putText(frame, tracker_type, (x, y-10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            else:
                tracker.reset()
                tracking = False
        
        status = "Tracking" if tracking else "Detecting"
        cv2.putText(frame, f"Status: {status}", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        cv2.imshow(window_title, frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run_tracker(tracker_type='KCF', window_title='Face Tracking - KCF')

