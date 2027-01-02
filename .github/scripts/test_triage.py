#!/usr/bin/env python3
"""Unit tests for deterministic triage and Gemini result validation."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import triage  # noqa: E402


class TestDeterministicLabels(unittest.TestCase):
    def test_complete_bug_report_with_screenshot_and_zip(self):
        issue = {
            "title": "[Bug]: Clouds flicker at dusk",
            "body": (
                "### Build / Git Hash / Retail or ModDev\n"
                "abc1234 Retail\n\n"
                "### GPU, Driver, Resolution, MSAA, Post-Processing level\n"
                "RTX 2080 Ti, 572.18, 2560x1440, 4x, High\n\n"
                "### Track & Car\n"
                "Spa, GT3\n\n"
                "### Active rF2fx Modules\n"
                "fxNumosphere\n\n"
                "### What happened & steps to reproduce\n"
                "Clouds flicker when sun hits horizon.\n\n"
                "### Key log tail / error lines, pre-filled by tool or pasted\n"
                "DXGI_ERROR_DEVICE_HUNG\n\n"
                "### Attachments\n"
                "![screenshot](https://github.com/user-attachments/assets/abc-123)\n"
                "report_bundle.zip\n"
            ),
        }
        labels, signals = triage.deterministic_labels(issue)
        self.assertEqual(
            labels,
            {"inbox", "bug", "in-game-report", "fxNumosphere"},
        )
        self.assertTrue(signals["bug_report"])
        self.assertFalse(signals["feature_request"])
        self.assertTrue(signals["image_present"])
        self.assertTrue(signals["zip_or_log_present"])

    def test_bug_report_missing_attachments_gets_needs_info(self):
        issue = {
            "title": "[Bug]: White flash on pit exit",
            "body": (
                "### Build / Git Hash / Retail or ModDev\n"
                "abc1234 Retail\n\n"
                "### GPU, Driver, Resolution, MSAA, Post-Processing level\n"
                "RTX 4070, 572.18, 1920x1080, 2x, Medium\n\n"
                "### Track & Car\n"
                "Monza, LMP2\n\n"
                "### What happened & steps to reproduce\n"
                "Screen flashes white for one frame.\n\n"
                "### Key log tail / error lines, pre-filled by tool or pasted\n"
                "_\n\n"
                "### Attachments\n"
                "_\n"
            ),
        }
        labels, signals = triage.deterministic_labels(issue)
        self.assertIn("inbox", labels)
        self.assertIn("bug", labels)
        self.assertIn("in-game-report", labels)
        self.assertIn("needs-info", labels)
        self.assertFalse(signals["image_present"])
        self.assertFalse(signals["zip_or_log_present"])

    def test_perf_report(self):
        issue = {
            "title": "[Perf]: Frame time spike with fxUpscale",
            "body": (
                "### Build / Git Hash / Retail or ModDev\n"
                "def5678 Retail\n\n"
                "### GPU, Driver, Resolution, MSAA, Post-Processing level\n"
                "RTX 3080, 572.18, 3440x1440, 0x, High\n\n"
                "### Track & Car\n"
                "Sebring, Hypercar\n\n"
                "### Performance scenario\n"
                "Night start with rain.\n\n"
                "### Expected and observed performance\n"
                "Expected 120 FPS, got 78 FPS.\n\n"
                "### Active rF2fx Modules\n"
                "fxUpscale\n"
            ),
        }
        labels, signals = triage.deterministic_labels(issue)
        self.assertEqual(labels, {"inbox", "perf", "in-game-report", "fxUpscale"})
        self.assertFalse(signals["bug_report"])
        self.assertNotIn("needs-info", labels)

    def test_perf_report_detected_by_heading_or_label_without_prefix(self):
        heading_issue = {
            "title": "FPS drop in rain at night",
            "body": (
                "### Performance scenario\n"
                "Heavy rain with 20 AI cars.\n\n"
                "### Expected and observed performance\n"
                "Expected 90 FPS, observed 55 FPS.\n"
            ),
        }
        labels, signals = triage.deterministic_labels(heading_issue)
        self.assertEqual(labels, {"inbox", "perf"})
        self.assertFalse(signals["bug_report"])
        self.assertNotIn("needs-info", labels)

        label_issue = {
            "title": "Frame pacing hitch on pit entry",
            "labels": [{"name": "perf"}],
            "body": "Noticeable stutter entering pit lane.",
        }
        labels, signals = triage.deterministic_labels(label_issue)
        self.assertEqual(labels, {"inbox", "perf"})
        self.assertFalse(signals["bug_report"])
        self.assertNotIn("needs-info", labels)

    def test_feature_request_ui_overlay_with_shader_word(self):
        issue = {
            "title": "[Feature]: Add shader debug toggle in overlay",
            "body": (
                "### Target module\n"
                "UI / Overlay\n\n"
                "### Problem or goal\n"
                "Hard to inspect shader presets quickly.\n\n"
                "### Proposed feature\n"
                "Add a toggle button and fxc reload option.\n"
            ),
        }
        labels, signals = triage.deterministic_labels(issue)
        self.assertEqual(labels, {"inbox", "feature", "ui-overlay"})
        self.assertTrue(signals["feature_request"])
        self.assertNotIn("needs-info", labels)
        self.assertNotIn("bug", labels)

    def test_feature_request_target_fxnumosphere(self):
        issue = {
            "title": "[Feature]: Save cloud preset profiles",
            "body": (
                "### Target module\n"
                "fxNumosphere\n\n"
                "### Problem or goal\n"
                "Need repeatable weather looks for screenshots.\n\n"
                "### Proposed feature\n"
                "Allow saving and loading cloud presets.\n"
            ),
        }
        labels, signals = triage.deterministic_labels(issue)
        self.assertEqual(labels, {"inbox", "feature", "fxNumosphere"})
        self.assertTrue(signals["feature_request"])
        self.assertNotIn("needs-info", labels)
        self.assertNotIn("bug", labels)

    def test_feature_request_detected_by_existing_label(self):
        issue = {
            "title": "Preset export option",
            "labels": [{"name": "feature"}],
            "body": "Would be nice to export shader settings as JSON.",
        }
        labels, signals = triage.deterministic_labels(issue)
        self.assertEqual(labels, {"inbox", "feature"})
        self.assertTrue(signals["feature_request"])
        self.assertNotIn("bug", labels)
        self.assertNotIn("needs-info", labels)


class TestValidateGeminiResult(unittest.TestCase):
    def test_valid_result_passes(self):
        result = {
            "labels": ["bug", "fxNumosphere", "duplicate"],
            "visual_observation": "Flickering clouds on horizon.",
            "suspected_module": "fxNumosphere",
            "possible_duplicate_number": 12,
            "missing_info": ["driver version"],
        }
        cleaned = triage.validate_gemini_result(result, duplicate_candidates={12, 19})
        self.assertEqual(cleaned["labels"], {"bug", "fxNumosphere", "duplicate"})
        self.assertEqual(cleaned["duplicate"], 12)
        self.assertEqual(cleaned["module"], "fxNumosphere")

    def test_rejects_disallowed_label(self):
        result = {
            "labels": ["wontfix"],
            "visual_observation": "No image.",
            "suspected_module": "unknown",
            "possible_duplicate_number": None,
            "missing_info": [],
        }
        with self.assertRaises(ValueError):
            triage.validate_gemini_result(result, duplicate_candidates=set())

    def test_rejects_unknown_duplicate_number(self):
        result = {
            "labels": ["duplicate"],
            "visual_observation": "Matches another report.",
            "suspected_module": "fxUpscale",
            "possible_duplicate_number": 999,
            "missing_info": [],
        }
        with self.assertRaises(ValueError):
            triage.validate_gemini_result(result, duplicate_candidates={12, 19})

    def test_rejects_duplicate_label_without_number(self):
        result = {
            "labels": ["duplicate"],
            "visual_observation": "Matches another report.",
            "suspected_module": "unknown",
            "possible_duplicate_number": None,
            "missing_info": [],
        }
        with self.assertRaises(ValueError):
            triage.validate_gemini_result(result, duplicate_candidates={12})


if __name__ == "__main__":
    unittest.main()
