"""
FIXED MediaPipe Physiotherapy Standards - 20+ Exercises
Proper bilateral monitoring with accurate angle measurement
Research-validated stretching and physio exercises
"""

# MediaPipe 33 Landmark Indices
MEDIAPIPE_LANDMARKS = {
    0: 'nose', 1: 'left_eye_inner', 2: 'left_eye', 3: 'left_eye_outer',
    4: 'right_eye_inner', 5: 'right_eye', 6: 'right_eye_outer',
    7: 'left_ear', 8: 'right_ear', 9: 'mouth_left', 10: 'mouth_right',
    11: 'left_shoulder', 12: 'right_shoulder',
    13: 'left_elbow', 14: 'right_elbow',
    15: 'left_wrist', 16: 'right_wrist',
    17: 'left_pinky', 18: 'right_pinky',
    19: 'left_index', 20: 'right_index',
    21: 'left_thumb', 22: 'right_thumb',
    23: 'left_hip', 24: 'right_hip',
    25: 'left_knee', 26: 'right_knee',
    27: 'left_ankle', 28: 'right_ankle',
    29: 'left_heel', 30: 'right_heel',
    31: 'left_foot_index', 32: 'right_foot_index'
}

EXERCISE_STANDARDS = {
    
    # ==================== SEATED STRETCHES ====================
    
    "seated_forward_bend": {
        "description": "SITTING: Lean forward toward toes. Stretches hamstrings and lower back. Hold 20-30s, repeat 3x, 2x daily.",
        "instructions": [
            "Sit with legs extended straight",
            "Keep back straight",
            "Lean forward from hips",
            "Reach toward toes",
            "Hold 20-30 seconds"
        ],
        "left": {
            "hip_flexion": {
                "ideal_range": (60, 78),
                "keypoints": (11, 23, 25),
                "feedback": "LEFT: Lean forward more (current: {angle:.0f}°, target: 65-75°)"
            },
            "knee_straight": {
                "ideal_range": (170, 180),
                "keypoints": (23, 25, 27),
                "feedback": "LEFT knee: Keep straight (current: {angle:.0f}°)"
            }
        },
        "right": {
            "hip_flexion": {
                "ideal_range": (60, 78),
                "keypoints": (12, 24, 26),
                "feedback": "RIGHT: Lean forward more (current: {angle:.0f}°, target: 65-75°)"
            },
            "knee_straight": {
                "ideal_range": (170, 180),
                "keypoints": (24, 26, 28),
                "feedback": "RIGHT knee: Keep straight (current: {angle:.0f}°)"
            }
        },
        "camera_view": "Side view, 2m away"
    },
    
    "seated_side_stretch": {
        "description": "SITTING: One arm overhead, lean to opposite side. Hold 15-20s per side, 3x, 2x daily.",
        "instructions": [
            "Sit upright, feet flat",
            "Raise one arm overhead",
            "Lean to opposite side",
            "Feel stretch along ribs",
            "Hold 15-20 seconds"
        ],
        "left": {
            "arm_overhead": {
                "ideal_range": (165, 180),
                "keypoints": (23, 11, 13),
                "feedback": "LEFT arm: Raise higher (current: {angle:.0f}°, target: 170-180°)"
            },
            "side_bend": {
                "ideal_range": (110, 128),
                "keypoints": (11, 23, 27),
                "feedback": "Lean more RIGHT (current: {angle:.0f}°, target: 115-125°)"
            }
        },
        "right": {
            "arm_overhead": {
                "ideal_range": (165, 180),
                "keypoints": (24, 12, 14),
                "feedback": "RIGHT arm: Raise higher (current: {angle:.0f}°, target: 170-180°)"
            },
            "side_bend": {
                "ideal_range": (110, 128),
                "keypoints": (12, 24, 28),
                "feedback": "Lean more LEFT (current: {angle:.0f}°, target: 115-125°)"
            }
        },
        "camera_view": "Front view, 2m away"
    },
    
    "seated_spinal_twist": {
        "description": "SITTING: Twist upper body to look over shoulder. Hold 15-20s each side, 3x, 2x daily.",
        "instructions": [
            "Sit tall, feet flat",
            "Place hands on knees",
            "Rotate upper body to side",
            "Look over shoulder",
            "Hold 15-20 seconds"
        ],
        "left": {
            "upper_rotation": {
                "ideal_range": (155, 168),
                "keypoints": (11, 23, 12),
                "feedback": "Rotate more LEFT (current: {angle:.0f}°, target: 158-165°)"
            }
        },
        "right": {
            "upper_rotation": {
                "ideal_range": (155, 168),
                "keypoints": (12, 24, 11),
                "feedback": "Rotate more RIGHT (current: {angle:.0f}°, target: 158-165°)"
            }
        },
        "camera_view": "Front view, 2m away"
    },
    
    "seated_neck_rotation": {
        "description": "SITTING: Turn head side to side. Hold 10s each side, 5x, 3x daily.",
        "instructions": [
            "Sit upright",
            "Keep shoulders still",
            "Slowly turn head to side",
            "Try to look over shoulder",
            "Hold 10 seconds"
        ],
        "left": {
            "neck_turn": {
                "ideal_range": (140, 165),
                "keypoints": (11, 0, 7),  # left_shoulder, nose, left_ear
                "feedback": "Turn head more LEFT (current: {angle:.0f}°)"
            }
        },
        "right": {
            "neck_turn": {
                "ideal_range": (140, 165),
                "keypoints": (12, 0, 8),  # right_shoulder, nose, right_ear
                "feedback": "Turn head more RIGHT (current: {angle:.0f}°)"
            }
        },
        "camera_view": "Front view, 2m away"
    },
    
    # ==================== STANDING UPPER BODY ====================
    
    "shoulder_flexion_stretch": {
        "description": "STANDING: Raise arm forward overhead. Hold 15-20s per arm, 3x, 2x daily.",
        "instructions": [
            "Stand with good posture",
            "Keep arm straight",
            "Raise arm forward and up",
            "Try to get arm beside ear",
            "Hold 15-20 seconds"
        ],
        "left": {
            "shoulder_elevation": {
                "ideal_range": (165, 180),
                "keypoints": (23, 11, 13),
                "feedback": "LEFT arm: Raise to 170-180° (current: {angle:.0f}°)"
            },
            "elbow_straight": {
                "ideal_range": (172, 180),
                "keypoints": (11, 13, 15),
                "feedback": "LEFT elbow: Keep straight (current: {angle:.0f}°)"
            }
        },
        "right": {
            "shoulder_elevation": {
                "ideal_range": (165, 180),
                "keypoints": (24, 12, 14),
                "feedback": "RIGHT arm: Raise to 170-180° (current: {angle:.0f}°)"
            },
            "elbow_straight": {
                "ideal_range": (172, 180),
                "keypoints": (12, 14, 16),
                "feedback": "RIGHT elbow: Keep straight (current: {angle:.0f}°)"
            }
        },
        "camera_view": "Side view, 2m away"
    },
    
    "shoulder_abduction_stretch": {
        "description": "STANDING: Raise arm out to side to shoulder level. Hold 15-20s per arm, 3x, 2x daily.",
        "instructions": [
            "Stand tall",
            "Raise arm straight out to side",
            "Keep elbow locked",
            "Go to shoulder height (90°)",
            "Hold 15-20 seconds"
        ],
        "left": {
            "shoulder_abduction": {
                "ideal_range": (82, 92),
                "keypoints": (23, 11, 13),
                "feedback": "LEFT arm: Raise to 85-90° (current: {angle:.0f}°)"
            },
            "elbow_extension": {
                "ideal_range": (172, 180),
                "keypoints": (11, 13, 15),
                "feedback": "LEFT elbow: Lock straight (current: {angle:.0f}°)"
            }
        },
        "right": {
            "shoulder_abduction": {
                "ideal_range": (82, 92),
                "keypoints": (24, 12, 14),
                "feedback": "RIGHT arm: Raise to 85-90° (current: {angle:.0f}°)"
            },
            "elbow_extension": {
                "ideal_range": (172, 180),
                "keypoints": (12, 14, 16),
                "feedback": "RIGHT elbow: Lock straight (current: {angle:.0f}°)"
            }
        },
        "camera_view": "Front view, 2m away"
    },
    
    "overhead_triceps_stretch": {
        "description": "STANDING: Bend elbow behind head. Hold 15-20s per arm, 3x, 2x daily.",
        "instructions": [
            "Stand upright",
            "Raise arm overhead",
            "Bend elbow, hand behind head",
            "Gently pull elbow with other hand",
            "Hold 15-20 seconds"
        ],
        "left": {
            "elbow_flexion": {
                "ideal_range": (40, 54),
                "keypoints": (11, 13, 15),
                "feedback": "LEFT elbow: Bend to 45-52° (current: {angle:.0f}°)"
            },
            "shoulder_position": {
                "ideal_range": (168, 180),
                "keypoints": (23, 11, 13),
                "feedback": "LEFT arm: Keep vertical (current: {angle:.0f}°)"
            }
        },
        "right": {
            "elbow_flexion": {
                "ideal_range": (40, 54),
                "keypoints": (12, 14, 16),
                "feedback": "RIGHT elbow: Bend to 45-52° (current: {angle:.0f}°)"
            },
            "shoulder_position": {
                "ideal_range": (168, 180),
                "keypoints": (24, 12, 14),
                "feedback": "RIGHT arm: Keep vertical (current: {angle:.0f}°)"
            }
        },
        "camera_view": "Side view, 2m away"
    },
    
    "chest_doorway_stretch": {
        "description": "STANDING: Forearm on doorframe, rotate away. Hold 20-25s per side, 3x, 2x daily.",
        "instructions": [
            "Stand in doorway",
            "Raise arm to shoulder height",
            "Bend elbow 90°",
            "Place forearm on frame",
            "Rotate chest away"
        ],
        "left": {
            "shoulder_height": {
                "ideal_range": (85, 95),
                "keypoints": (23, 11, 13),
                "feedback": "LEFT: Keep at 88-92° (current: {angle:.0f}°)"
            },
            "elbow_bend": {
                "ideal_range": (85, 95),
                "keypoints": (11, 13, 15),
                "feedback": "LEFT elbow: 90° (current: {angle:.0f}°)"
            }
        },
        "right": {
            "shoulder_height": {
                "ideal_range": (85, 95),
                "keypoints": (24, 12, 14),
                "feedback": "RIGHT: Keep at 88-92° (current: {angle:.0f}°)"
            },
            "elbow_bend": {
                "ideal_range": (85, 95),
                "keypoints": (12, 14, 16),
                "feedback": "RIGHT elbow: 90° (current: {angle:.0f}°)"
            }
        },
        "camera_view": "Front view, 2m away"
    },
    
    "cross_body_shoulder_stretch": {
        "description": "STANDING: Pull arm across chest. Hold 20s per arm, 3x, 2x daily.",
        "instructions": [
            "Stand or sit upright",
            "Bring one arm across body",
            "Use other hand to pull gently",
            "Keep shoulders down",
            "Hold 20 seconds"
        ],
        "left": {
            "arm_across": {
                "ideal_range": (25, 45),
                "keypoints": (23, 11, 13),
                "feedback": "LEFT: Pull across to 30-42° (current: {angle:.0f}°)"
            }
        },
        "right": {
            "arm_across": {
                "ideal_range": (25, 45),
                "keypoints": (24, 12, 14),
                "feedback": "RIGHT: Pull across to 30-42° (current: {angle:.0f}°)"
            }
        },
        "camera_view": "Front view, 2m away"
    },
    
    # ==================== STANDING LOWER BODY ====================
    
    "standing_quad_stretch": {
        "description": "STANDING: Hold ankle behind you. Hold 20-30s per leg, 3x, 2x daily.",
        "instructions": [
            "Stand next to wall",
            "Bend one knee",
            "Hold ankle behind",
            "Pull heel to buttocks",
            "Keep knees together"
        ],
        "left": {
            "knee_flexion": {
                "ideal_range": (38, 54),
                "keypoints": (23, 25, 27),
                "feedback": "LEFT: Bend to 42-52° (current: {angle:.0f}°)"
            },
            "standing_leg": {
                "ideal_range": (172, 180),
                "keypoints": (24, 26, 28),
                "feedback": "RIGHT leg: Keep straight (current: {angle:.0f}°)"
            }
        },
        "right": {
            "knee_flexion": {
                "ideal_range": (38, 54),
                "keypoints": (24, 26, 28),
                "feedback": "RIGHT: Bend to 42-52° (current: {angle:.0f}°)"
            },
            "standing_leg": {
                "ideal_range": (172, 180),
                "keypoints": (23, 25, 27),
                "feedback": "LEFT leg: Keep straight (current: {angle:.0f}°)"
            }
        },
        "camera_view": "Side view, 2m away"
    },
    
    "calf_wall_stretch": {
        "description": "STANDING: Back leg straight, heel down. Hold 25-30s per leg, 3x, 2x daily.",
        "instructions": [
            "Face wall, hands on wall",
            "Step one leg back",
            "Keep back leg straight",
            "Press heel into floor",
            "Hold 25-30 seconds"
        ],
        "left": {
            "knee_extension": {
                "ideal_range": (172, 180),
                "keypoints": (23, 25, 27),
                "feedback": "LEFT: Lock straight (current: {angle:.0f}°)"
            }
        },
        "right": {
            "knee_extension": {
                "ideal_range": (172, 180),
                "keypoints": (24, 26, 28),
                "feedback": "RIGHT: Lock straight (current: {angle:.0f}°)"
            }
        },
        "camera_view": "Side view, 2m away"
    },
    
    "hip_flexor_lunge_stretch": {
        "description": "STANDING: Lunge position, sink hips forward. Hold 20-25s per side, 3x, 2x daily.",
        "instructions": [
            "Step forward into lunge",
            "Back knee can touch floor",
            "Keep front knee over ankle",
            "Sink hips forward",
            "Hold 20-25 seconds"
        ],
        "left": {
            "front_knee": {
                "ideal_range": (85, 95),
                "keypoints": (23, 25, 27),
                "feedback": "LEFT front: 90° (current: {angle:.0f}°)"
            },
            "back_hip": {
                "ideal_range": (155, 175),
                "keypoints": (11, 24, 26),
                "feedback": "Sink hips forward (current: {angle:.0f}°)"
            }
        },
        "right": {
            "front_knee": {
                "ideal_range": (85, 95),
                "keypoints": (24, 26, 28),
                "feedback": "RIGHT front: 90° (current: {angle:.0f}°)"
            },
            "back_hip": {
                "ideal_range": (155, 175),
                "keypoints": (12, 23, 25),
                "feedback": "Sink hips forward (current: {angle:.0f}°)"
            }
        },
        "camera_view": "Side view, 2m away"
    },
    
    # ==================== ISOMETRIC HOLDS ====================
    
    "wall_sit": {
        "description": "STANDING: Slide down wall to 90°. Hold 15-30s, 4x, 2x daily.",
        "instructions": [
            "Back against wall",
            "Feet shoulder-width",
            "Slide to 90° knees",
            "Thighs parallel to floor",
            "Hold 15-30 seconds"
        ],
        "both": {
            "knee_angle": {
                "ideal_range": (87, 93),
                "keypoints": (23, 25, 27),
                "feedback": "Knees: Exactly 90° (current: {angle:.0f}°)"
            },
            "hip_angle": {
                "ideal_range": (87, 93),
                "keypoints": (11, 23, 25),
                "feedback": "Hips: 90° (current: {angle:.0f}°)"
            }
        },
        "camera_view": "Side view, 2m away"
    },
    
    "single_leg_balance": {
        "description": "STANDING: Balance on one leg. Hold 20-30s per leg, 4x, 2x daily.",
        "instructions": [
            "Stand near wall",
            "Shift weight to one leg",
            "Lift other foot 2-3 inches",
            "Keep standing leg straight",
            "Hold 20-30 seconds"
        ],
        "left": {
            "standing_knee": {
                "ideal_range": (172, 180),
                "keypoints": (23, 25, 27),
                "feedback": "LEFT standing: Lock (current: {angle:.0f}°)"
            },
            "lifted_hip": {
                "ideal_range": (108, 128),
                "keypoints": (12, 24, 26),
                "feedback": "RIGHT: Lift (current: {angle:.0f}°)"
            }
        },
        "right": {
            "standing_knee": {
                "ideal_range": (172, 180),
                "keypoints": (24, 26, 28),
                "feedback": "RIGHT standing: Lock (current: {angle:.0f}°)"
            },
            "lifted_hip": {
                "ideal_range": (108, 128),
                "keypoints": (11, 23, 25),
                "feedback": "LEFT: Lift (current: {angle:.0f}°)"
            }
        },
        "camera_view": "Front or side, 2m away"
    },
    
    "modified_plank": {
        "description": "FLOOR: Forearms and knees. Hold 15-30s, 4x, daily.",
        "instructions": [
            "Forearms on mat",
            "Elbows under shoulders",
            "Rest on knees",
            "Body straight head to knees",
            "Hold 15-30 seconds"
        ],
        "both": {
            "body_line": {
                "ideal_range": (168, 180),
                "keypoints": (11, 23, 25),
                "feedback": "Body: Straight 170-180° (current: {angle:.0f}°)"
            }
        },
        "camera_view": "Side view, ground level"
    },
    
    # ==================== LYING STRETCHES ====================
    
    "lying_hamstring_stretch": {
        "description": "LYING: Pull leg toward chest. Hold 25-30s per leg, 3x, 2x daily.",
        "instructions": [
            "Lie on back",
            "Bend one knee, hold thigh",
            "Straighten knee toward ceiling",
            "Pull gently toward chest",
            "Hold 25-30 seconds"
        ],
        "left": {
            "knee_extension": {
                "ideal_range": (165, 180),
                "keypoints": (23, 25, 27),
                "feedback": "LEFT: Straighten (current: {angle:.0f}°)"
            },
            "hip_flexion": {
                "ideal_range": (75, 95),
                "keypoints": (11, 23, 25),
                "feedback": "LEFT: Pull to 80-92° (current: {angle:.0f}°)"
            }
        },
        "right": {
            "knee_extension": {
                "ideal_range": (165, 180),
                "keypoints": (24, 26, 28),
                "feedback": "RIGHT: Straighten (current: {angle:.0f}°)"
            },
            "hip_flexion": {
                "ideal_range": (75, 95),
                "keypoints": (12, 24, 26),
                "feedback": "RIGHT: Pull to 80-92° (current: {angle:.0f}°)"
            }
        },
        "camera_view": "Side view, ground level"
    },
    
    "lying_spinal_twist": {
        "description": "LYING: Knee across body. Hold 20-25s per side, 3x, 2x daily.",
        "instructions": [
            "Lie on back",
            "Bend one knee",
            "Drop knee across body",
            "Keep shoulders on floor",
            "Hold 20-25 seconds"
        ],
        "left": {
            "knee_across": {
                "ideal_range": (100, 125),
                "keypoints": (23, 25, 12),
                "feedback": "LEFT: Drop across (current: {angle:.0f}°)"
            }
        },
        "right": {
            "knee_across": {
                "ideal_range": (100, 125),
                "keypoints": (24, 26, 11),
                "feedback": "RIGHT: Drop across (current: {angle:.0f}°)"
            }
        },
        "camera_view": "Top view, ground level"
    },
    
    "cobra_back_extension": {
        "description": "LYING: Push upper body up, arch back. Hold 15-20s, 5x, 2x daily.",
        "instructions": [
            "Lie on stomach",
            "Hands under shoulders",
            "Push chest up",
            "Keep hips on floor",
            "Hold 15-20 seconds"
        ],
        "both": {
            "back_extension": {
                "ideal_range": (140, 165),
                "keypoints": (0, 23, 25),  # nose, hip, knee
                "feedback": "Arch back more (current: {angle:.0f}°, target: 145-160°)"
            }
        },
        "camera_view": "Side view, ground level"
    },
    
    # ==================== YOGA POSES ====================
    
    "warrior_two_pose": {
        "description": "STANDING: Lunge with arms extended. Hold 20-30s per side, 3x, daily.",
        "instructions": [
            "Wide stance, turn one foot out",
            "Bend front knee to 90°",
            "Extend both arms to sides",
            "Look over front hand",
            "Hold 20-30 seconds"
        ],
        "left": {
            "front_knee": {
                "ideal_range": (85, 95),
                "keypoints": (23, 25, 27),
                "feedback": "LEFT knee: 90° (current: {angle:.0f}°)"
            },
            "arms_extended": {
                "ideal_range": (165, 180),
                "keypoints": (11, 13, 15),
                "feedback": "LEFT arm: Extend (current: {angle:.0f}°)"
            }
        },
        "right": {
            "front_knee": {
                "ideal_range": (85, 95),
                "keypoints": (24, 26, 28),
                "feedback": "RIGHT knee: 90° (current: {angle:.0f}°)"
            },
            "arms_extended": {
                "ideal_range": (165, 180),
                "keypoints": (12, 14, 16),
                "feedback": "RIGHT arm: Extend (current: {angle:.0f}°)"
            }
        },
        "camera_view": "Front view, 2m away"
    },
    
    "tree_pose_balance": {
        "description": "STANDING: One foot on inner thigh, balance. Hold 20-30s per side, 3x, daily.",
        "instructions": [
            "Stand on one leg",
            "Place other foot on inner thigh",
            "Hands together at chest or overhead",
            "Focus on fixed point",
            "Hold 20-30 seconds"
        ],
        "left": {
            "standing_leg": {
                "ideal_range": (172, 180),
                "keypoints": (23, 25, 27),
                "feedback": "LEFT standing: Straight (current: {angle:.0f}°)"
            }
        },
        "right": {
            "standing_leg": {
                "ideal_range": (172, 180),
                "keypoints": (24, 26, 28),
                "feedback": "RIGHT standing: Straight (current: {angle:.0f}°)"
            }
        },
        "camera_view": "Front view, 2m away"
    }
}

EXERCISE_CATEGORIES = {
    "Seated Stretches (Safest - Begin Here)": [
        "seated_forward_bend",
        "seated_side_stretch",
        "seated_spinal_twist",
        "seated_neck_rotation"
    ],
    "Standing Upper Body Stretches": [
        "shoulder_flexion_stretch",
        "shoulder_abduction_stretch",
        "overhead_triceps_stretch",
        "chest_doorway_stretch",
        "cross_body_shoulder_stretch"
    ],
    "Standing Lower Body Stretches": [
        "standing_quad_stretch",
        "calf_wall_stretch",
        "hip_flexor_lunge_stretch"
    ],
    "Isometric Holds (Strengthening)": [
        "wall_sit",
        "single_leg_balance",
        "modified_plank"
    ],
    "Lying Down Stretches": [
        "lying_hamstring_stretch",
        "lying_spinal_twist",
        "cobra_back_extension"
    ],
    "Yoga Poses (Balance & Flexibility)": [
        "warrior_two_pose",
        "tree_pose_balance"
    ]
}
