"""
FIXED MediaPipe Physiotherapy System
Proper bilateral monitoring with accuracy display
"""

import cv2
import mediapipe as mp
import time
import numpy as np
from pose_analyzer_mediapipe import MediaPipePoseAnalyzer
from exercise_standards_mediapipe import EXERCISE_STANDARDS, EXERCISE_CATEGORIES

class MediaPipePhysiotherapySystem:
    """FIXED: Production-ready system with proper visualization"""
    
    def __init__(self, exercise_name: str, model_complexity: int = 1):
        print("=" * 85)
        print("   MEDIAPIPE POSE PHYSIOTHERAPY SYSTEM - PRODUCTION LEVEL")
        print("   33 Landmarks | Bilateral Monitoring | Accuracy Tracking")
        print("=" * 85)
        
        self.mp_pose = mp.solutions.pose
        
        print(f"\n[Loading] MediaPipe Pose (complexity={model_complexity})...")
        self.pose = self.mp_pose.Pose(
            static_image_mode=False,
            model_complexity=model_complexity,
            smooth_landmarks=True,
            enable_segmentation=False,
            min_detection_confidence=0.6,
            min_tracking_confidence=0.6
        )
        print("[✓] MediaPipe loaded successfully")
        
        self.analyzer = MediaPipePoseAnalyzer(
            tolerance_degrees=5,
            visibility_threshold=0.65
        )
        
        self.exercise_name = exercise_name
        self.exercise_data = EXERCISE_STANDARDS.get(exercise_name)
        
        if not self.exercise_data:
            raise ValueError(f"Unknown exercise: {exercise_name}")
        
        print(f"\n[✓] Exercise: {exercise_name.replace('_', ' ').title()}")
        print(f"[✓] Tolerance: ±5°")
        print(f"[✓] Visibility: 0.65 threshold")
        
        desc = self.exercise_data.get('description', '')
        if desc:
            print(f"\n[Description]\n  {desc}")
        
        instructions = self.exercise_data.get('instructions', [])
        if instructions:
            print(f"\n[Instructions]")
            for i, inst in enumerate(instructions, 1):
                print(f"  {i}. {inst}")
        
        camera_view = self.exercise_data.get('camera_view', '')
        print(f"\n[Camera Setup]\n  {camera_view}")
        
        has_left = "left" in self.exercise_data
        has_right = "right" in self.exercise_data
        has_both = "both" in self.exercise_data
        
        if has_left and has_right:
            print(f"\n[Monitoring] BOTH sides independently (LEFT + RIGHT)")
        elif has_left:
            print(f"\n[Monitoring] LEFT side only")
        elif has_right:
            print(f"\n[Monitoring] RIGHT side only")
        elif has_both:
            print(f"\n[Monitoring] BILATERAL (both sides together)")
        
        print("\n" + "=" * 85)
        print("CONTROLS: SPACE=Pause | R=Reset Stats | Q=Quit")
        print("=" * 85 + "\n")
        
        self.fps_history = []
        self.last_time = time.time()
    
    def process_frame(self, frame):
        """Process frame"""
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        rgb_frame.flags.writeable = False
        
        results = self.pose.process(rgb_frame)
        
        rgb_frame.flags.writeable = True
        annotated = frame.copy()
        
        if results.pose_landmarks:
            landmarks = results.pose_landmarks.landmark
            visibility_scores = np.array([lm.visibility for lm in landmarks])
            
            h, w = frame.shape[:2]
            
            analysis = self.analyzer.analyze_exercise(
                landmarks, visibility_scores, self.exercise_data, w, h
            )
            
            annotated = self.analyzer.draw_feedback(
                annotated, analysis, landmarks, self.exercise_name
            )
        else:
            h, w = frame.shape[:2]
            cv2.rectangle(annotated, (0, 0), (w, 110), (30, 30, 30), -1)
            cv2.putText(annotated, "NO PERSON DETECTED", (15, 50),
                       cv2.FONT_HERSHEY_DUPLEX, 0.9, (0, 0, 255), 2)
            cv2.putText(annotated, "Step into camera view", (15, 85),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 200), 1)
        
        # FPS
        current_time = time.time()
        fps = 1 / (current_time - self.last_time + 1e-6)
        self.last_time = current_time
        self.fps_history.append(fps)
        if len(self.fps_history) > 30:
            self.fps_history.pop(0)
        avg_fps = sum(self.fps_history) / len(self.fps_history)
        
        fps_color = (0, 255, 0) if avg_fps >= 20 else (0, 200, 255) if avg_fps >= 12 else (0, 100, 255)
        cv2.putText(annotated, f"FPS:{avg_fps:.0f}", (frame.shape[1] - 85, 22),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, fps_color, 1)
        
        return annotated
    
    def run_webcam(self, camera_id=0):
        """Run monitoring"""
        cap = cv2.VideoCapture(camera_id)
        if not cap.isOpened():
            raise RuntimeError("Cannot open camera")
        
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        cap.set(cv2.CAP_PROP_FPS, 30)
        
        paused = False
        print("[Starting] Webcam monitoring...\n")
        
        while True:
            if not paused:
                ret, frame = cap.read()
                if not ret:
                    print("[ERROR] Frame read failed")
                    break
                annotated = self.process_frame(frame)
                cv2.imshow('MediaPipe Physiotherapy - BILATERAL MONITORING', annotated)
            else:
                cv2.waitKey(100)
            
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord(' '):
                paused = not paused
                print("[PAUSED]" if paused else "[RESUMED]")
            elif key == ord('r'):
                self.analyzer.reset_statistics()
                print("[RESET] Statistics cleared")
        
        cap.release()
        cv2.destroyAllWindows()
        self.pose.close()
        self._display_stats()
    
    def _display_stats(self):
        """Display final stats"""
        stats = self.analyzer.get_statistics()
        print("\n" + "=" * 85)
        print("SESSION COMPLETE - FINAL STATISTICS")
        print("=" * 85)
        print(f"Exercise: {self.exercise_name.replace('_', ' ').title()}")
        print(f"Overall Accuracy: {stats['overall_accuracy']:.1f}%")
        print(f"Correct Frames: {stats['correct_frames']}/{stats['total_frames']}")
        
        if stats['left_total'] > 0:
            print(f"\nLEFT Side:")
            print(f"  Accuracy: {stats['left_accuracy']:.1f}%")
            print(f"  Correct: {stats['left_correct']}/{stats['left_total']}")
        
        if stats['right_total'] > 0:
            print(f"\nRIGHT Side:")
            print(f"  Accuracy: {stats['right_accuracy']:.1f}%")
            print(f"  Correct: {stats['right_correct']}/{stats['right_total']}")
        
        overall = stats['overall_accuracy']
        if overall >= 90:
            feedback = "EXCELLENT! Perfect form!"
        elif overall >= 75:
            feedback = "GOOD! Minor adjustments needed."
        elif overall >= 60:
            feedback = "FAIR. Focus on corrections."
        else:
            feedback = "NEEDS WORK. Review instructions."
        
        print(f"\nFeedback: {feedback}")
        print("=" * 85 + "\n")


def display_menu():
    """Display menu"""
    print("\n" + "=" * 85)
    print("                       SELECT YOUR EXERCISE")
    print("=" * 85 + "\n")
    
    exercise_list = []
    counter = 1
    
    for category, exercises in EXERCISE_CATEGORIES.items():
        print(f"\n{category}")
        print("-" * 85)
        for ex in exercises:
            if ex in EXERCISE_STANDARDS:
                print(f"  [{counter:2d}] {ex.replace('_', ' ').title()}")
                exercise_list.append(ex)
                counter += 1
    
    print("\n" + "=" * 85 + "\n")
    return exercise_list


def main():
    """Main entry"""
    print("\n" + "█" * 85)
    print("█  MEDIAPIPE POSE PHYSIOTHERAPY SYSTEM - PRODUCTION LEVEL" + " " * 26 + "█")
    print("█  20+ Exercises | Bilateral Monitoring | Research-Based Angles" + " " * 19 + "█")
    print("█" * 85)
    
    try:
        while True:
            exercise_list = display_menu()
            choice = input(f"Select (1-{len(exercise_list)}) or 'q' to quit: ").strip()
            
            if choice.lower() == 'q':
                print("\n[✓] Exiting system. Great session!")
                break
            
            try:
                idx = int(choice) - 1
                if 0 <= idx < len(exercise_list):
                    system = MediaPipePhysiotherapySystem(
                        exercise_list[idx], 
                        model_complexity=1
                    )
                    system.run_webcam()
                    
                    cont = input("\nDo another exercise? (y/n): ").strip().lower()
                    if cont != 'y':
                        print("\n[✓] Session complete!")
                        break
                else:
                    print(f"[!] Enter 1-{len(exercise_list)}")
            except ValueError:
                print("[!] Invalid input")
    
    except KeyboardInterrupt:
        print("\n\n[!] Interrupted by user")
    except Exception as e:
        print(f"\n[ERROR] {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
