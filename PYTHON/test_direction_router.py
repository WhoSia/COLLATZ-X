#!/usr/bin/env python3
"""Unit tests for PYTHON/direction_router.py (stdlib unittest, no network).

Run: python3 -I PYTHON/test_direction_router.py -v
"""
from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import direction_router as dr  # noqa: E402

CAND_PATH = ROOT / "STRATEGY" / "direction_candidates_2026-12-27.json"
TOP5 = ["FIVE_SEVEN_IMPLICATION", "MODIFIED_MAP_REPAIR", "TRIPLING_PROPAGATION",
        "ALL_SHIFT_COPRIME_ROUTE", "CARD_A_INTEGER_WINDOWS"]  # after E105 (2026-12-28)
RUBRIC_PATH = ROOT / "STRATEGY" / "direction_rubric.json"
FRONTIER_PATH = ROOT / "RESEARCH" / "ACTIVE_FRONTIER.json"


class DirectionRouterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.cands = dr.load_json_object(CAND_PATH)
        cls.rubric = dr.load_json_object(RUBRIC_PATH)
        cls.frontier = dr.load_json_object(FRONTIER_PATH)
        cls.result = dr.route(cls.cands, cls.rubric, cls.frontier)
        cls.by_id = {e["id"]: e for e in cls.result["ranking"]}

    def test_goals_unchanged_open(self) -> None:
        self.assertEqual(self.result["goals_from_frontier"],
                         {"divergence": "OPEN", "nontrivial_cycles": "OPEN"})
        self.assertEqual(self.frontier["goals"],
                         {"divergence": "OPEN", "nontrivial_cycles": "OPEN"})

    def test_tier_definitions_hold_on_ranking(self) -> None:
        for entry in self.result["ranking"]:
            if entry["tier"] == 1:
                self.assertTrue(entry["gate_pass"])
                self.assertEqual(entry["pareto_layer"], 1)
            elif entry["tier"] in (2, 3):
                self.assertTrue(entry["gate_pass"])
                self.assertIsNotNone(entry["pareto_layer"])
            else:
                self.assertFalse(entry["gate_pass"])
                self.assertEqual(entry["tier"], 4)
                self.assertIsNone(entry["pareto_layer"])

    def test_tier2_requires_leverage(self) -> None:
        for entry in self.result["ranking"]:
            if entry["tier"] == 2:
                self.assertEqual(entry["pareto_layer"], 2)
                self.assertGreaterEqual(entry["axes"]["leverage"], 0.5)

    def test_e99_refuted_pinning_card_auto_demoted(self) -> None:
        entry = self.by_id["PINNING_RATIO_2_3D_REFUTED"]
        self.assertEqual(entry["tier"], 4)
        self.assertFalse(entry["gate_pass"])
        self.assertIn("REFUTED", entry["gate_failures"])
        self.assertIn("BARRIER_REAL_MAP_AGNOSTIC", entry["gate_failures"])
        self.assertIn("PINNING_RATIO_2_3D_REFUTED", self.result["auto_demoted"])

    def test_auto_demoted_matches_tier4_and_counts(self) -> None:
        tier4 = sorted(e["id"] for e in self.result["ranking"] if e["tier"] == 4)
        self.assertEqual(sorted(self.result["auto_demoted"]), tier4)
        self.assertEqual(sum(self.result["tier_counts"].values()), self.result["candidates_total"])

    def test_top5_follows_pareto_order(self) -> None:
        top5 = [e["id"] for e in self.result["ranking"][:5]]
        self.assertEqual(top5, TOP5)

    def test_e103_cycle_bw_mod_d_exhausted(self) -> None:
        entry = self.by_id["CYCLE_BW_MOD_D"]
        self.assertEqual(entry["tier"], 4)
        self.assertIn("EXHAUSTED_BARRIER", entry["gate_failures"])
        self.assertIn("CYCLE_BW_MOD_D", self.result["auto_demoted"])

    def test_e105_density_fourier_threshold_exhausted(self) -> None:
        entry = self.by_id["DENSITY_FOURIER_THRESHOLD"]
        self.assertEqual(entry["tier"], 4)
        self.assertIn("EXHAUSTED_BARRIER", entry["gate_failures"])
        self.assertIn("DENSITY_FOURIER_THRESHOLD", self.result["auto_demoted"])

    def test_e104_divergence_cards_exhausted(self) -> None:
        for cid in ("DIVERGENCE_Q_UPPER", "DIVERGENCE_SAME_ORBIT_COUPLING"):
            entry = self.by_id[cid]
            self.assertEqual(entry["tier"], 4)
            self.assertIn("EXHAUSTED_BARRIER", entry["gate_failures"])
            self.assertIn(cid, self.result["auto_demoted"])

    def test_e100_cycle_integer_m_lower_exhausted(self) -> None:
        entry = self.by_id["CYCLE_INTEGER_M_LOWER"]
        self.assertEqual(entry["tier"], 4)
        self.assertIn("EXHAUSTED_BARRIER", entry["gate_failures"])
        self.assertIn("CYCLE_INTEGER_M_LOWER", self.result["auto_demoted"])

    def test_no_compensatory_score_key_in_output(self) -> None:
        self.assertEqual(dr.forbidden_keys(self.result), [])
        self.assertEqual(self.result["aggregation"], "pareto_nondominated_sort")
        self.assertNotIn("weighted_score", json.dumps(self.result, ensure_ascii=False))

    def test_weighted_score_input_rejected(self) -> None:
        doc = copy.deepcopy(self.cands)
        doc["candidates"][0]["weighted_score"] = 0.99
        with self.assertRaises(ValueError):
            dr.route(doc, self.rubric, self.frontier)

    def test_unknown_claim_id_rejected(self) -> None:
        doc = copy.deepcopy(self.cands)
        doc["candidates"][0]["claim_ids"] = ["NO_SUCH_CLAIM"]
        with self.assertRaises(ValueError):
            dr.route(doc, self.rubric, self.frontier)

    def test_duplicate_id_rejected(self) -> None:
        doc = copy.deepcopy(self.cands)
        doc["candidates"].append(copy.deepcopy(doc["candidates"][0]))
        with self.assertRaises(ValueError):
            dr.route(doc, self.rubric, self.frontier)

    def test_missing_next_test_blocks_candidate(self) -> None:
        doc = copy.deepcopy(self.cands)
        target = next(c for c in doc["candidates"] if c["id"] == "CYCLE_BW_MOD_D")
        target["next_test"] = None
        res = dr.route(doc, self.rubric, self.frontier)
        entry = {e["id"]: e for e in res["ranking"]}["CYCLE_BW_MOD_D"]
        self.assertEqual(entry["tier"], 4)
        self.assertIn("NO_FALSIFIABLE_NEXT_TEST", entry["gate_failures"])

    def test_integrality_gate_blocks_real_map_agnostic_route(self) -> None:
        doc = copy.deepcopy(self.cands)
        target = next(c for c in doc["candidates"] if c["id"] == "CYCLE_BW_MOD_D")
        target["uses_integrality"] = False
        target["axes"]["integrality"] = 0
        res = dr.route(doc, self.rubric, self.frontier)
        entry = {e["id"]: e for e in res["ranking"]}["CYCLE_BW_MOD_D"]
        self.assertEqual(entry["tier"], 4)
        self.assertIn("BARRIER_REAL_MAP_AGNOSTIC", entry["gate_failures"])

    def test_pareto_layers_and_dominance(self) -> None:
        rubric = dr._fixture_rubric()
        doc = {"candidates": [dr._cand("GOOD", [1, 1, 1, 1, 1]), dr._cand("NEAR", [1, 1, 1, 0.5, 1]),
                              dr._cand("WEAK", [1, 0.5, 0.5, 0.5, 0])]}
        res = dr.route(doc, rubric, None)
        by_id = {e["id"]: e for e in res["ranking"]}
        self.assertEqual(by_id["GOOD"]["tier"], 1)
        self.assertEqual(by_id["NEAR"]["tier"], 2)
        self.assertEqual(by_id["WEAK"]["tier"], 3)
        self.assertIn("GOOD", by_id["NEAR"]["dominated_by"])

    def test_incomparable_vectors_both_on_frontier(self) -> None:
        rubric = dr._fixture_rubric()
        doc = {"candidates": [dr._cand("X", [1, 0.5, 0.5, 0.5, 0.5]),
                              dr._cand("Y", [0.5, 1, 0.5, 0.5, 0.5])]}
        res = dr.route(doc, rubric, None)
        for entry in res["ranking"]:
            self.assertEqual(entry["tier"], 1)
            self.assertEqual(entry["pareto_layer"], 1)

    def test_bad_rubric_rejected(self) -> None:
        bad = copy.deepcopy(self.rubric)
        bad["axis_order"] = bad["axis_order"][:4]
        with self.assertRaises(ValueError):
            dr.route(self.cands, bad, self.frontier)

    def test_markdown_and_determinism(self) -> None:
        md = dr.format_markdown(self.result)
        self.assertIn("Tier 1 - RUN_NOW", md)
        self.assertIn("PINNING_RATIO_2_3D_REFUTED", md)
        again = dr.route(self.cands, self.rubric, self.frontier)
        self.assertEqual(json.dumps(self.result, sort_keys=True), json.dumps(again, sort_keys=True))


if __name__ == "__main__":
    unittest.main(verbosity=2)
