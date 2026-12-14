"""Exercise Flask without loading a serialized model or sending mail."""
import csv
from pathlib import Path
import unittest
from unittest.mock import patch

import joblib

with patch.object(joblib, "load", return_value=None):
    import predict_logic as api


class ApiTests(unittest.TestCase):
    def setUp(self):
        self.client = api.app.test_client()

    def test_features(self):
        response = self.client.get("/symptoms")
        self.assertEqual(response.status_code, 200)
        features = response.get_json()["symptoms"]
        self.assertIn("itching", features)
        self.assertNotIn("prognosis", features)
        self.assertFalse(any(name.startswith("Unnamed:") for name in features))

    def test_saved_feature_schema(self):
        path = Path(api.BASE_DIR) / "outputs" / "feature_columns.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.reader(stream)
            next(reader)  # column header
            expected = [row[0] for row in reader]
        self.assertEqual(api.feature_cols, expected)

    def test_missing_model(self):
        with patch.object(api, "model", None):
            self.assertEqual(self.client.post("/predict", json={}).status_code, 500)

    def test_feature_order_and_default_values(self):
        with patch.object(api, "model") as model:
            model.predict.return_value = [0]
            response = self.client.post("/predict", json={"itching": 1})
            self.assertEqual(response.status_code, 200)
            frame = model.predict.call_args.args[0]
            self.assertEqual(list(frame.columns), api.feature_cols)
            self.assertEqual(frame.loc[0, "itching"], 1)
            self.assertEqual(frame.loc[0, "skin_rash"], 0)
            self.assertEqual(response.get_json()["prediction"], api.encoder.classes_[0])
