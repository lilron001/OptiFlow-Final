import logging
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from detection.deep_q_learning import VEHICLE_WEIGHTS
from detection.yolo_detector import YOLODetector


class TricycleDetectionTests(unittest.TestCase):
    def test_checkpoint_tricycle_alias_is_selected_for_custom_inference(self):
        detector = YOLODetector.__new__(YOLODetector)
        detector.logger = logging.getLogger(__name__)
        detector.custom_model = SimpleNamespace(names={8: "z_tricycle"})
        detector.custom_class_names = {}
        detector.custom_class_ids = []
        detector.custom_wanted = {"emergency_vehicle", "jeepney", "tricycle"}

        detector._sync_custom_names()

        self.assertEqual(detector.custom_class_names[8], "tricycle")
        self.assertEqual(detector.custom_class_ids, [8])

    def test_tricycle_is_returned_as_a_vehicle_and_weighted(self):
        detector = YOLODetector.__new__(YOLODetector)
        with patch.object(
            detector,
            "detect",
            return_value={"detections": [{"class_name": "tricycle"}]},
        ):
            self.assertEqual(
                detector.detect_vehicles(None),
                [{"class_name": "tricycle"}],
            )

        self.assertEqual(VEHICLE_WEIGHTS["tricycle"], 2.0)


if __name__ == "__main__":
    unittest.main()
