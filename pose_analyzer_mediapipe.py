"""
FIXED MediaPipe Pose Analyzer - Proper Bilateral Visualization
Shows BOTH sides with correct colors and accuracy percentages
"""

import numpy as np
import cv2
from typing import Dict, Optional, Tuple, List
import mediapipe as mp

class MediaPipePoseAnalyzer:
    """FIXED: Proper bilateral monitoring with visible accuracy"""
    
    def __init__(self, tolerance_degrees: int = 5, visibility_threshold: float = 0.65):
        self.tolerance = tolerance_degrees
        self.visibility_threshold = visibility_threshold
        
        # Statistics
        self.frame_count = 0
        self.correct_frames = 0
        self.left_stats = {"correct": 0, "total": 0}
        self.right_stats = {"correct": 0, "total": 0}
        
        self.min_landmark_distance = 8.0
        
    def calculate_angle(self, p1: np.ndarray, p2: np.ndarray, p3: np.ndarray) -> Optional[float]:
        """Calculate angle at p2"""
        ba = p1 - p2
        bc = p3 - p2
        
        ba_norm = np.linalg.norm(ba)
        bc_norm = np.linalg.norm(bc)
        
        if ba_norm < self.min_landmark_distance or bc_norm < self.min_landmark_distance:
            return None
        
        cosine_angle = np.dot(ba, bc) / (ba_norm * bc_norm)
        cosine_angle = np.clip(cosine_angle, -1.0, 1.0)
        angle_deg = np.degrees(np.arccos(cosine_angle))
        
        if not (0 <= angle_deg <= 180):
            return None
        
        return angle_deg
    
    def validate_landmarks(self, landmarks, visibility_scores: np.ndarray,
                          indices: Tuple[int, int, int]) -> Tuple[bool, str]:
        """Validate landmark visibility"""
        for idx in indices:
            if idx >= len(landmarks):
                return False, f"Missing landmark {idx}"
            
            lm = landmarks[idx]
            vis = visibility_scores[idx]
            
            if vis < self.visibility_threshold:
                return False, f"Low visibility {idx}"
            
            if not (0 <= lm.x <= 1 and 0 <= lm.y <= 1):
                return False, f"Out of frame {idx}"
        
        return True, "Valid"
    
    def analyze_exercise(self, landmarks, visibility_scores: np.ndarray,
                        exercise_data: Dict, frame_width: int, frame_height: int) -> Dict:
        """FIXED: Proper bilateral analysis"""
        results = {
            "left_side": {},
            "right_side": {},
            "both_sides": {},
            "overall_correct": False,
            "sides_status": {"left": None, "right": None, "both": None},
            "has_valid_measurements": False,
            "accuracy_percentage": 0.0
        }
        
        required_count = 0
        valid_count = 0
        all_correct = True
        
        # LEFT side
        if "left" in exercise_data:
            required_count += 1
            left_results, left_correct, left_valid = self._analyze_side(
                landmarks, visibility_scores, exercise_data["left"], "LEFT", frame_width, frame_height
            )
            results["left_side"] = left_results
            
            if left_valid:
                valid_count += 1
                self.left_stats["total"] += 1
                results["sides_status"]["left"] = left_correct
                if left_correct:
                    self.left_stats["correct"] += 1
                else:
                    all_correct = False
            else:
                results["sides_status"]["left"] = False
                all_correct = False
        
        # RIGHT side
        if "right" in exercise_data:
            required_count += 1
            right_results, right_correct, right_valid = self._analyze_side(
                landmarks, visibility_scores, exercise_data["right"], "RIGHT", frame_width, frame_height
            )
            results["right_side"] = right_results
            
            if right_valid:
                valid_count += 1
                self.right_stats["total"] += 1
                results["sides_status"]["right"] = right_correct
                if right_correct:
                    self.right_stats["correct"] += 1
                else:
                    all_correct = False
            else:
                results["sides_status"]["right"] = False
                all_correct = False
        
        # BOTH sides
        if "both" in exercise_data:
            required_count += 1
            both_results, both_correct, both_valid = self._analyze_side(
                landmarks, visibility_scores, exercise_data["both"], "BOTH", frame_width, frame_height
            )
            results["both_sides"] = both_results
            
            if both_valid:
                valid_count += 1
                results["sides_status"]["both"] = both_correct
                if not both_correct:
                    all_correct = False
            else:
                results["sides_status"]["both"] = False
                all_correct = False
        
        # Calculate accuracy percentage
        all_joints = []
        all_joints.extend([r for r in results["left_side"].values() if r.get('visible')])
        all_joints.extend([r for r in results["right_side"].values() if r.get('visible')])
        all_joints.extend([r for r in results["both_sides"].values() if r.get('visible')])
        
        if all_joints:
            correct_joints = [j for j in all_joints if j.get('is_correct')]
            results["accuracy_percentage"] = (len(correct_joints) / len(all_joints)) * 100
        
        results["has_valid_measurements"] = valid_count > 0
        results["overall_correct"] = all_correct and valid_count == required_count
        
        self.frame_count += 1
        if results["overall_correct"]:
            self.correct_frames += 1
        
        return results
    
    def _analyze_side(self, landmarks, visibility_scores: np.ndarray,
                     side_standards: Dict, side_name: str,
                     frame_width: int, frame_height: int) -> Tuple[Dict, bool, bool]:
        """Analyze one side"""
        results = {}
        all_correct = True
        has_valid = False
        
        for joint_name, standard in side_standards.items():
            ideal_min, ideal_max = standard['ideal_range']
            lm_indices = standard['keypoints']
            
            is_visible, reason = self.validate_landmarks(landmarks, visibility_scores, lm_indices)
            
            if not is_visible:
                results[joint_name] = {
                    'visible': False,
                    'angle': None,
                    'is_correct': False,
                    'feedback': f"{joint_name}: {reason}",
                    'severity': 999,
                    'side': side_name
                }
                all_correct = False
                continue
            
            p1 = np.array([landmarks[lm_indices[0]].x * frame_width, 
                          landmarks[lm_indices[0]].y * frame_height])
            p2 = np.array([landmarks[lm_indices[1]].x * frame_width, 
                          landmarks[lm_indices[1]].y * frame_height])
            p3 = np.array([landmarks[lm_indices[2]].x * frame_width, 
                          landmarks[lm_indices[2]].y * frame_height])
            
            angle = self.calculate_angle(p1, p2, p3)
            
            if angle is None:
                results[joint_name] = {
                    'visible': False,
                    'angle': None,
                    'is_correct': False,
                    'feedback': f"{joint_name}: Bad geometry",
                    'severity': 999,
                    'side': side_name
                }
                all_correct = False
                continue
            
            has_valid = True
            is_correct = (ideal_min - self.tolerance) <= angle <= (ideal_max + self.tolerance)
            target = (ideal_min + ideal_max) / 2
            deviation = abs(angle - target)
            
            results[joint_name] = {
                'visible': True,
                'angle': angle,
                'ideal_range': (ideal_min, ideal_max),
                'is_correct': is_correct,
                'feedback': standard['feedback'].format(angle=angle),
                'landmark_coords': (p1, p2, p3),
                'landmark_indices': lm_indices,
                'severity': deviation,
                'side': side_name
            }
            
            if not is_correct:
                all_correct = False
        
        return results, all_correct and has_valid, has_valid
    
    def get_statistics(self) -> Dict:
        """Get statistics"""
        overall_acc = (self.correct_frames / self.frame_count * 100) if self.frame_count > 0 else 0
        left_acc = (self.left_stats["correct"] / self.left_stats["total"] * 100) if self.left_stats["total"] > 0 else 0
        right_acc = (self.right_stats["correct"] / self.right_stats["total"] * 100) if self.right_stats["total"] > 0 else 0
        
        return {
            "overall_accuracy": overall_acc,
            "total_frames": self.frame_count,
            "correct_frames": self.correct_frames,
            "left_accuracy": left_acc,
            "left_correct": self.left_stats["correct"],
            "left_total": self.left_stats["total"],
            "right_accuracy": right_acc,
            "right_correct": self.right_stats["correct"],
            "right_total": self.right_stats["total"]
        }
    
    def reset_statistics(self):
        """Reset"""
        self.frame_count = 0
        self.correct_frames = 0
        self.left_stats = {"correct": 0, "total": 0}
        self.right_stats = {"correct": 0, "total": 0}
    
    def draw_feedback(self, frame: np.ndarray, results: Dict, landmarks,
                     exercise_name: str) -> np.ndarray:
        """FIXED: Draw with proper bilateral colors and accuracy"""
        annotated = frame.copy()
        h, w = frame.shape[:2]
        
        all_results = {}
        all_results.update(results.get("left_side", {}))
        all_results.update(results.get("right_side", {}))
        all_results.update(results.get("both_sides", {}))
        
        if not results.get("has_valid_measurements", False):
            cv2.rectangle(annotated, (0, 0), (w, 110), (30, 30, 30), -1)
            cv2.putText(annotated, "NO PERSON DETECTED", (15, 50),
                       cv2.FONT_HERSHEY_DUPLEX, 0.9, (0, 0, 255), 2)
            cv2.putText(annotated, "Position yourself in frame", (15, 85),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 200), 1)
            return annotated
        
        # Get accuracy
        accuracy = results.get("accuracy_percentage", 0)
        
        # Status color
        if accuracy >= 95:
            status_color, status_text = (0, 255, 0), "PERFECT"
        elif accuracy >= 85:
            status_color, status_text = (0, 255, 0), "EXCELLENT"
        elif accuracy >= 70:
            status_color, status_text = (0, 255, 200), "GOOD"
        elif accuracy >= 50:
            status_color, status_text = (0, 180, 255), "FAIR"
        else:
            status_color, status_text = (0, 100, 255), "NEEDS WORK"
        
        # Header with accuracy
        cv2.rectangle(annotated, (0, 0), (w, 80), (30, 30, 30), -1)
        cv2.putText(annotated, exercise_name.replace('_', ' ').title()[:35], (12, 30),
                   cv2.FONT_HERSHEY_DUPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(annotated, f"{status_text}: {accuracy:.0f}%", (12, 62),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.75, status_color, 2)
        
        # Side stats (top right)
        stats = self.get_statistics()
        y_offset = 25
        
        if stats["left_total"] > 0:
            left_color = (0, 255, 0) if stats["left_accuracy"] >= 75 else (0, 120, 255) if stats["left_accuracy"] >= 50 else (0, 0, 255)
            cv2.putText(annotated, f"L: {stats['left_accuracy']:.0f}%", (w-120, y_offset),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, left_color, 2)
            y_offset += 28
        
        if stats["right_total"] > 0:
            right_color = (0, 255, 0) if stats["right_accuracy"] >= 75 else (0, 120, 255) if stats["right_accuracy"] >= 50 else (0, 0, 255)
            cv2.putText(annotated, f"R: {stats['right_accuracy']:.0f}%", (w-120, y_offset),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, right_color, 2)
        
        # Draw skeleton with bilateral colors
        self._draw_bilateral_skeleton(annotated, landmarks, all_results, w, h)
        
        # Feedback (bottom)
        incorrect = [(n, r) for n, r in all_results.items() if not r.get('is_correct', True)]
        incorrect.sort(key=lambda x: x[1].get('severity', 0), reverse=True)
        
        if incorrect:
            fb_y = h - 75
            cv2.rectangle(annotated, (0, fb_y), (w, h), (30, 30, 30), -1)
            cv2.putText(annotated, "FIX:", (12, fb_y + 20),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 2)
            
            for i, (_, result) in enumerate(incorrect[:2]):
                fb_text = result['feedback'][:65]
                cv2.putText(annotated, fb_text, (12, fb_y + 47 + i*23),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (100, 200, 255), 1)
        
        return annotated
    
    def _draw_bilateral_skeleton(self, frame: np.ndarray, landmarks, 
                                 joint_results: Dict, w: int, h: int):
        """FIXED: Draw skeleton with proper bilateral colors"""
        mp_pose = mp.solutions.pose
        
        # Categorize incorrect landmarks by side
        left_incorrect = set()
        right_incorrect = set()
        
        for result in joint_results.values():
            if not result.get('is_correct', True):
                lm_idx = result.get('landmark_indices', [])
                side = result.get('side', '')
                
                if lm_idx and len(lm_idx) >= 2:
                    # Add the middle keypoint (joint being measured)
                    if side == "LEFT":
                        left_incorrect.add(lm_idx[1])
                        # Also mark connected points
                        left_incorrect.add(lm_idx[0])
                        left_incorrect.add(lm_idx[2])
                    elif side == "RIGHT":
                        right_incorrect.add(lm_idx[1])
                        right_incorrect.add(lm_idx[0])
                        right_incorrect.add(lm_idx[2])
                    else:  # BOTH
                        left_incorrect.add(lm_idx[1])
                        right_incorrect.add(lm_idx[1])
        
        # Define left and right connections
        left_landmarks = {11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31}
        right_landmarks = {12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32}
        
        # Draw connections
        for connection in mp_pose.POSE_CONNECTIONS:
            start_idx = connection[0]
            end_idx = connection[1]
            
            if start_idx < len(landmarks) and end_idx < len(landmarks):
                start_lm = landmarks[start_idx]
                end_lm = landmarks[end_idx]
                
                start_pt = (int(start_lm.x * w), int(start_lm.y * h))
                end_pt = (int(end_lm.x * w), int(end_lm.y * h))
                
                # Determine color based on side
                is_left = start_idx in left_landmarks or end_idx in left_landmarks
                is_right = start_idx in right_landmarks or end_idx in right_landmarks
                
                if is_left:
                    if start_idx in left_incorrect or end_idx in left_incorrect:
                        color = (0, 0, 255)  # RED for left incorrect
                    else:
                        color = (0, 255, 0)  # GREEN for left correct
                elif is_right:
                    if start_idx in right_incorrect or end_idx in right_incorrect:
                        color = (0, 0, 255)  # RED for right incorrect
                    else:
                        color = (0, 255, 0)  # GREEN for right correct
                else:
                    # Center connections (shoulders, hips, nose, etc.)
                    color = (200, 200, 200)  # GRAY for center
                
                cv2.line(frame, start_pt, end_pt, color, 2)
        
        # Draw landmarks
        for idx, lm in enumerate(landmarks):
            cx, cy = int(lm.x * w), int(lm.y * h)
            
            is_left = idx in left_landmarks
            is_right = idx in right_landmarks
            
            if is_left:
                color = (0, 0, 255) if idx in left_incorrect else (0, 255, 0)
            elif is_right:
                color = (0, 0, 255) if idx in right_incorrect else (0, 255, 0)
            else:
                color = (200, 200, 200)
            
            cv2.circle(frame, (cx, cy), 5, color, -1)
            cv2.circle(frame, (cx, cy), 7, (255, 255, 255), 1)
