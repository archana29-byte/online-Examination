import cv2
import numpy as np
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timedelta

from app.core.config import settings

# Try to import MediaPipe
try:
    from mediapipe.python.solutions import face_detection as mp_face_detection
    from mediapipe.python.solutions import face_mesh as mp_face_mesh
    MEDIAPIPE_AVAILABLE = True
except (ImportError, AttributeError):
    try:
        import mediapipe as mp
        mp_face_detection = mp.solutions.face_detection
        mp_face_mesh = mp.solutions.face_mesh
        MEDIAPIPE_AVAILABLE = True
    except (ImportError, AttributeError):
        MEDIAPIPE_AVAILABLE = False


class AIDetectionService:
    """AI-powered video analysis for proctoring"""
    
    def __init__(self):
        # Initialize MediaPipe Face Detection if available
        if MEDIAPIPE_AVAILABLE:
            try:
                self.face_detection = mp_face_detection.FaceDetection(
                    model_selection=1,
                    min_detection_confidence=settings.FACE_DETECTION_CONFIDENCE
                )
                
                self.face_mesh = mp_face_mesh.FaceMesh(
                    max_num_faces=5,
                    refine_landmarks=True,
                    min_detection_confidence=settings.FACE_DETECTION_CONFIDENCE,
                    min_tracking_confidence=0.5
                )
                self.use_mediapipe = True
            except Exception as e:
                print(f"⚠️ MediaPipe initialization failed: {e}")
                self.use_mediapipe = False
        else:
            self.use_mediapipe = False
        
        # OpenCV Haar Cascade for backup face detection
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        
        # Track previous states for movement detection
        self.previous_head_position = None
        self.previous_eye_positions = None
        self.violation_timestamps = {}
    
    def analyze_frame(self, image_data: bytes) -> Dict:
        """
        Analyze a single video frame for violations
        
        Returns:
            Dict with detection results and violations
        """
        # Convert bytes to numpy array
        nparr = np.frombuffer(image_data, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if image is None:
            return {"error": "Invalid image data"}
        
        # Convert BGR to RGB for MediaPipe
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        results = {
            "timestamp": datetime.utcnow().isoformat(),
            "violations": [],
            "detections": {}
        }
        
        # Face detection
        face_results = self._detect_faces(rgb_image)
        results["detections"]["faces"] = face_results
        
        # Check for violations
        if face_results["face_count"] == 0:
            if self._should_report_violation("no_face"):
                results["violations"].append({
                    "type": "no_face_detected",
                    "severity": "high",
                    "description": "No face detected in frame"
                })
        
        elif face_results["face_count"] > settings.MULTIPLE_FACE_THRESHOLD - 1:
            if self._should_report_violation("multiple_faces"):
                results["violations"].append({
                    "type": "multiple_faces",
                    "severity": "critical",
                    "description": f"{face_results['face_count']} faces detected"
                })
        
        # Head pose and eye tracking (if face detected)
        if face_results["face_count"] == 1:
            head_pose = self._analyze_head_pose(rgb_image)
            results["detections"]["head_pose"] = head_pose
            
            if head_pose:
                # Check head movement
                if abs(head_pose.get("yaw", 0)) > settings.HEAD_MOVEMENT_THRESHOLD:
                    if self._should_report_violation("excessive_movement"):
                        results["violations"].append({
                            "type": "excessive_movement",
                            "severity": "medium",
                            "description": f"Excessive head movement detected (yaw: {head_pose['yaw']:.1f}°)"
                        })
                
                # Check looking away
                if abs(head_pose.get("yaw", 0)) > settings.LOOKING_AWAY_THRESHOLD or \
                   abs(head_pose.get("pitch", 0)) > settings.LOOKING_AWAY_THRESHOLD:
                    if self._should_report_violation("looking_away"):
                        results["violations"].append({
                            "type": "looking_away",
                            "severity": "high",
                            "description": "Student looking away from screen"
                        })
        
        return results
    
    def _detect_faces(self, rgb_image: np.ndarray) -> Dict:
        """Detect faces in the image"""
        face_count = 0
        faces = []
        
        # Try MediaPipe first if available
        if self.use_mediapipe:
            try:
                mp_results = self.face_detection.process(rgb_image)
                
                if mp_results.detections:
                    face_count = len(mp_results.detections)
                    for detection in mp_results.detections:
                        bbox = detection.location_data.relative_bounding_box
                        faces.append({
                            "x": bbox.xmin,
                            "y": bbox.ymin,
                            "width": bbox.width,
                            "height": bbox.height,
                            "confidence": detection.score[0] if hasattr(detection, 'score') else 0.9
                        })
            except Exception as e:
                print(f"⚠️ MediaPipe detection error: {e}")
                # Fall through to OpenCV
        
        # Fallback to OpenCV Haar Cascade if no faces found or MediaPipe unavailable
        if face_count == 0:
            gray = cv2.cvtColor(rgb_image, cv2.COLOR_RGB2GRAY)
            opencv_faces = self.face_cascade.detectMultiScale(
                gray, scaleFactor=1.05, minNeighbors=3, minSize=(20, 20)
            )
            face_count = len(opencv_faces)
            
            h, w = rgb_image.shape[:2]
            for (x, y, fw, fh) in opencv_faces:
                faces.append({
                    "x": x / w,
                    "y": y / h,
                    "width": fw / w,
                    "height": fh / h,
                    "confidence": 0.8
                })
        
        return {
            "face_count": face_count,
            "faces": faces
        }
    
    def _analyze_head_pose(self, rgb_image: np.ndarray) -> Optional[Dict]:
        """Analyze head pose using facial landmarks"""
        if not self.use_mediapipe:
            return None
            
        try:
            results = self.face_mesh.process(rgb_image)
            
            if not results.multi_face_landmarks:
                return None
            
            # Get first face landmarks
            landmarks = results.multi_face_landmarks[0]
            
            h, w = rgb_image.shape[:2]
            
            # Get key points for pose estimation
            # Nose tip, chin, left eye, right eye, left mouth, right mouth
            indices = [1, 152, 33, 263, 61, 291]
            
            image_points = np.array([
                [landmarks.landmark[idx].x * w, landmarks.landmark[idx].y * h]
                for idx in indices
            ], dtype="double")
            
            # 3D model points
            model_points = np.array([
                (0.0, 0.0, 0.0),             # Nose tip
                (0.0, -330.0, -65.0),        # Chin
                (-225.0, 170.0, -135.0),     # Left eye
                (225.0, 170.0, -135.0),      # Right eye
                (-150.0, -150.0, -125.0),    # Left mouth
                (150.0, -150.0, -125.0)      # Right mouth
            ])
            
            # Camera internals
            focal_length = w
            center = (w / 2, h / 2)
            camera_matrix = np.array([
                [focal_length, 0, center[0]],
                [0, focal_length, center[1]],
                [0, 0, 1]
            ], dtype="double")
            
            dist_coeffs = np.zeros((4, 1))
            
            # Solve PnP
            success, rotation_vector, translation_vector = cv2.solvePnP(
                model_points,
                image_points,
                camera_matrix,
                dist_coeffs,
                flags=cv2.SOLVEPNP_ITERATIVE
            )
            
            if not success:
                return None
            
            # Convert rotation vector to euler angles
            rotation_mat, _ = cv2.Rodrigues(rotation_vector)
            pose_mat = cv2.hconcat((rotation_mat, translation_vector))
            _, _, _, _, _, _, euler_angles = cv2.decomposeProjectionMatrix(pose_mat)
            
            pitch = euler_angles[0][0]
            yaw = euler_angles[1][0]
            roll = euler_angles[2][0]
            
            return {
                "pitch": float(pitch),
            "yaw": float(yaw),
            "roll": float(roll)
        }
        except Exception as e:
            print(f"⚠️ Head pose analysis error: {e}")
            return None
    
    def _should_report_violation(self, violation_type: str) -> bool:
        """Check if violation should be reported (cooldown period)"""
        now = datetime.utcnow()
        
        if violation_type not in self.violation_timestamps:
            self.violation_timestamps[violation_type] = now
            return True
        
        last_reported = self.violation_timestamps[violation_type]
        cooldown = timedelta(seconds=settings.VIOLATION_COOLDOWN_SECONDS)
        
        if now - last_reported >= cooldown:
            self.violation_timestamps[violation_type] = now
            return True
        
        return False
    
    def cleanup(self):
        """Cleanup resources"""
        self.face_detection.close()
        self.face_mesh.close()


# Singleton instance
ai_detector = AIDetectionService()
