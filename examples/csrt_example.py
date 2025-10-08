try:
    from face_tracker import run_tracker
except ImportError:
    import sys
    import os
    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
    from face_tracker import run_tracker

if __name__ == "__main__":
    run_tracker(tracker_type='CSRT', window_title='Face Tracking - CSRT (Most Accurate)')

