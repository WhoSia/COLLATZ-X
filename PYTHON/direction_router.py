#!/usr/bin/env python3
"""Deterministic direction and priority router for COLLATZ-X attack candidates.

The router implements the rubric in STRATEGY/direction_rubric.json:

1. Five non-compensating hard gates run first: OBLIGATION_TARGET, USES_INTEGRALITY,
   NOT_REFUTED, NOT_EXHAUSTED_BARRIER, HAS_FALSIFIABLE_NEXT_TEST. A candidate that
   fails any gate is Tier 4 (BLOCKED) and no axis value can lift it.
2. Eligible candidates get a five-axis ordinal vector: integrality, escape,
   falsifiability, model_test, leverage (values 0, 0.5 or 1).
3. Pareto non-dominated sorting assigns layers: layer 1 is the Pareto frontier,
   layer 2 the frontier of the rest, and so on. No axis is weighted, added or
   averaged. Tier = layer for layers 1-3; Tier 4 = blocked.
4. Every ranked candidate carries a one-line reason, its falsifier, stop rule and
   next_command.

Usage:
  python3 -I PYTHON/direction_router.py --candidates STRATEGY/direction_candidates_2026-12-27.json --format md
  python3 -I PYTHON/direction_router.py --candidates STRATEGY/direction_candidates_2026-12-27.json --format json --out EVIDENCE/direction_ranking_2026-12-27.json
  python3 -I PYTHON/direction_router.py --self-test

The router is guidance only. It changes no proof status; both universal
obligations remain OPEN.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RUBRIC = ROOT / "STRATEGY" / "direction_rubric.json"
DEFAULT_FRONTIER = ROOT / "RESEARCH" / "ACTIVE_FRONTIER.json"
GATE_ORDER = ("OBLIGATION_TARGET", "USES_INTEGRALITY", "NOT_REFUTED",
              "NOT_EXHAUSTED_BARRIER", "HAS_FALSIFIABLE_NEXT_TEST")
GATE_IDS = frozenset(GATE_ORDER)
NEXT_TEST_KEYS = ("test", "falsifier", "stop_rule")
AXIS_NAMES = ("integrality", "escape", "falsifiability", "model_test", "leverage")
BARRIER_STATES = frozenset(("none", "exhausted"))
TIER_LABELS = {1: "RUN_NOW", 2: "NEAR_FRONTIER", 3: "WEAK_OR_EQUIVALENT", 4: "BLOCKED"}


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def _valid_axis_value(value: Any) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    return value == 0 or value == 0.5 or value == 1


def load_json_object(path: Path) -> dict[str, Any]:
    """Load one JSON object from *path*; raise ValueError on I/O or syntax errors."""
    _require(str(path).endswith(".json"), f"{path}: expected a .json path")
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ValueError(f"cannot read {path}: {exc}") from exc
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON in {path}: {exc}") from exc
    _require(isinstance(data, dict), f"{path}: top-level JSON must be an object")
    return data


def forbidden_keys(obj: Any, prefix: str = "") -> list[str]:
    """Return JSON paths whose key name looks like a single weighted-sum score."""
    _require(isinstance(prefix, str), "prefix must be a string")
    hits: list[str] = []
    if isinstance(obj, dict):
        for key, value in obj.items():
            norm = str(key).lower().replace("_", "").replace("-", "")
            path = f"{prefix}.{key}" if prefix else str(key)
            if norm.find("score") >= 0 or norm.startswith("weighted"):
                hits.append(path)
            hits.extend(forbidden_keys(value, path))
    elif isinstance(obj, list):
        for index, item in enumerate(obj):
            hits.extend(forbidden_keys(item, f"{prefix}[{index}]"))
    return hits


def validate_rubric(rubric: dict[str, Any]) -> None:
    """Validate the rubric structure; raise ValueError on the first violation."""
    _require(isinstance(rubric, dict), "rubric must be an object")
    _require(rubric.get("schema_version") == 1, "rubric schema_version must be 1")
    agg = rubric.get("aggregation")
    _require(isinstance(agg, dict) and agg.get("method") == "pareto_nondominated_sort",
             "rubric aggregation.method must be pareto_nondominated_sort")
    _require(agg.get("compensatory") is False, "rubric must forbid compensatory aggregation")
    axes = rubric.get("axis_order")
    _require(isinstance(axes, list) and len(axes) == 5, "rubric axis_order must have five axes")
    axis_defs = rubric.get("axes")
    _require(isinstance(axis_defs, dict), "rubric axes must be an object")
    for name in axes:
        axis_def = axis_defs.get(name)
        anchors = axis_def.get("anchors") if isinstance(axis_def, dict) else None
        _require(isinstance(anchors, dict) and bool(anchors.get("0")) and bool(anchors.get("0.5"))
                 and bool(anchors.get("1")), f"rubric axis {name} needs anchors 0, 0.5, 1")
    gates = rubric.get("hard_gates")
    _require(isinstance(gates, list) and len(gates) == len(GATE_IDS),
             "rubric hard_gates must list the five gates")
    gate_ids = frozenset(g.get("id") for g in gates if isinstance(g, dict))
    _require(gate_ids == GATE_IDS, "rubric hard_gates must be the five registered gates")
    tiers = rubric.get("tiers")
    _require(isinstance(tiers, dict) and all(str(i) in tiers for i in (1, 2, 3, 4)),
             "rubric tiers 1-4 are required")
    allowed = rubric.get("obligations_allowed")
    _require(isinstance(allowed, list) and len(allowed) > 0,
             "rubric obligations_allowed must be a non-empty list")


def validate_candidate(cand: Any, rubric: dict[str, Any],
                       known_claims: set[str] | None = None) -> list[str]:
    """Return validation errors for one candidate record; empty list means valid."""
    _require(isinstance(rubric, dict), "rubric must be a dict")
    if not isinstance(cand, dict):
        return ["candidate must be an object"]
    errs: list[str] = []
    for field in ("id", "title", "obligation", "line", "why", "status"):
        value = cand.get(field)
        if not isinstance(value, str) or not value.strip():
            errs.append(f"missing non-empty string field {field}")
    if not isinstance(cand.get("uses_integrality"), bool):
        errs.append("uses_integrality must be a boolean")
    if not isinstance(cand.get("refuted"), bool):
        errs.append("refuted must be a boolean")
    if cand.get("barrier_state") not in BARRIER_STATES:
        errs.append("barrier_state must be none or exhausted")
    axes = cand.get("axes")
    order = rubric.get("axis_order", [])
    if not isinstance(axes, dict) or set(axes.keys()) != set(order):
        errs.append("axes must have exactly the five rubric axes")
    else:
        for name in order:
            if not _valid_axis_value(axes.get(name)):
                errs.append(f"axis {name} must be 0, 0.5 or 1")
        if cand.get("uses_integrality") is False and axes.get("integrality", 0) > 0:
            errs.append("uses_integrality false requires integrality axis 0")
    claim_ids = cand.get("claim_ids", [])
    if not isinstance(claim_ids, list) or not all(isinstance(c, str) for c in claim_ids):
        errs.append("claim_ids must be a list of strings")
    elif known_claims is not None:
        for cid in claim_ids:
            if cid not in known_claims:
                errs.append(f"unknown claim id {cid}")
    nt = cand.get("next_test")
    if nt is not None:
        if not isinstance(nt, dict):
            errs.append("next_test must be an object or null")
        else:
            for key in NEXT_TEST_KEYS:
                val = nt.get(key)
                if not isinstance(val, str) or not val.strip():
                    errs.append(f"next_test.{key} must be a non-empty string")
            if not isinstance(nt.get("preregisterable"), bool):
                errs.append("next_test.preregisterable must be a boolean")
            elif nt.get("preregisterable") is False and isinstance(axes, dict) and axes.get("falsifiability") == 1:
                errs.append("falsifiability=1 requires next_test.preregisterable=true")
    return errs


def evaluate_gates(cand: dict[str, Any], obligations_allowed: list[str]) -> dict[str, dict[str, Any]]:
    """Evaluate the five non-compensating hard gates for one candidate."""
    _require(isinstance(cand, dict) and isinstance(cand.get("id"), str), "candidate needs a string id")
    nt = cand.get("next_test")
    has_next = isinstance(nt, dict) and all(
        isinstance(nt.get(k), str) and bool(nt.get(k).strip()) for k in NEXT_TEST_KEYS)
    checks = {
        "OBLIGATION_TARGET": (cand.get("obligation") in obligations_allowed, "OBLIGATION_TARGET_MISSING"),
        "USES_INTEGRALITY": (cand.get("uses_integrality") is True, "BARRIER_REAL_MAP_AGNOSTIC"),
        "NOT_REFUTED": (cand.get("refuted") is not True and cand.get("status") != "REFUTED", "REFUTED"),
        "NOT_EXHAUSTED_BARRIER": (cand.get("barrier_state") != "exhausted"
                                  and cand.get("status") != "EXHAUSTED_BARRIER", "EXHAUSTED_BARRIER"),
        "HAS_FALSIFIABLE_NEXT_TEST": (has_next, "NO_FALSIFIABLE_NEXT_TEST"),
    }
    out: dict[str, dict[str, Any]] = {}
    for gid in GATE_ORDER:
        ok, code = checks[gid]
        out[gid] = {"pass": ok, "fail_code": code}
    return out


def dominates(a: dict[str, float], b: dict[str, float], axis_order: list[str]) -> bool:
    """Return True iff vector a is >= b on every axis and strictly larger on one."""
    _require(len(axis_order) > 0, "axis_order must be non-empty")
    ge = all(a[k] >= b[k] for k in axis_order)
    gt = any(a[k] > b[k] for k in axis_order)
    return ge and gt


def compute_layers(eligible: list[dict[str, Any]], axis_order: list[str]) -> dict[str, dict[str, Any]]:
    """Assign Pareto non-dominated layers to eligible candidates (O(n^2), n small)."""
    _require(all(isinstance(c, dict) and "id" in c and "axes" in c for c in eligible),
             "eligible candidates need id and axes")
    layers: list[list[dict[str, Any]]] = []
    remaining = list(eligible)
    while remaining:
        front = [c for c in remaining
                 if not any(dominates(o["axes"], c["axes"], axis_order)
                            for o in remaining if o["id"] != c["id"])]
        _require(bool(front), "non-dominated front must be non-empty for a finite set")
        layers.append(front)
        front_ids = set(c["id"] for c in front)
        remaining = [c for c in remaining if c["id"] not in front_ids]
    out: dict[str, dict[str, Any]] = {}
    for index, front in enumerate(layers, start=1):
        for c in front:
            dom = sorted(o["id"] for o in eligible if dominates(o["axes"], c["axes"], axis_order))
            out[c["id"]] = {"layer": index, "dominated_by": dom}
    return out


def build_entry(cand: dict[str, Any], gates: dict[str, dict[str, Any]], failures: list[str],
                layer_info: dict[str, dict[str, Any]], axis_order: list[str],
                claim_status: dict[str, str]) -> dict[str, Any]:
    """Build one ranking entry: tier, Pareto layer, reason, falsifier and command."""
    _require(isinstance(cand, dict) and "id" in cand and "axes" in cand, "candidate needs id and axes")
    vector = [cand["axes"][k] for k in axis_order]
    dom: list[str] = []
    if failures:
        tier, layer = 4, None
        reason = "BLOCKED by non-compensating hard gate(s): " + ", ".join(failures)
    else:
        info = layer_info[cand["id"]]
        layer = info["layer"]
        dom = info["dominated_by"]
        leverage = cand["axes"].get("leverage", 0)
        if layer == 1:
            tier = 1
            reason = "Tier 1: all hard gates PASS and the five-axis vector is on the Pareto frontier (nondominated)."
        elif layer == 2 and leverage >= 0.5:
            tier = 2
            reason = f"Tier 2: all hard gates PASS; Pareto layer 2 with leverage {leverage} (dominated by {', '.join(dom)})."
        elif layer == 2:
            tier = 3
            reason = f"Tier 3: all hard gates PASS; Pareto layer 2 but leverage {leverage} < 0.5 (dominated by {', '.join(dom)})."
        else:
            tier = 3
            reason = f"Tier 3: all hard gates PASS; Pareto layer {layer} (dominated by {', '.join(dom)})."
    nt = cand.get("next_test") if isinstance(cand.get("next_test"), dict) else {}
    return {
        "id": cand["id"], "title": cand.get("title"), "obligation": cand.get("obligation"),
        "line": cand.get("line"), "tier": tier, "tier_label": TIER_LABELS[tier],
        "pareto_layer": layer, "gate_pass": not failures, "gate_failures": list(failures),
        "hard_gates": {gid: ("PASS" if gates[gid]["pass"] else "FAIL:" + gates[gid]["fail_code"])
                       for gid in GATE_ORDER},
        "vector": vector, "axes": dict(cand["axes"]), "dominated_by": dom, "reason": reason,
        "why": cand.get("why"), "falsifier": nt.get("falsifier"), "stop_rule": nt.get("stop_rule"),
        "preregisterable": nt.get("preregisterable"), "next_command": cand.get("next_command"),
        "claim_status": {cid: claim_status.get(cid) for cid in cand.get("claim_ids", [])},
        "sources": list(cand.get("source", [])),
    }


def _collect_claim_status(frontier_doc: dict[str, Any] | None) -> tuple[dict[str, str], set[str] | None]:
    status: dict[str, str] = {}
    if not isinstance(frontier_doc, dict):
        return status, None
    for claim in frontier_doc.get("claims", []):
        if isinstance(claim, dict) and isinstance(claim.get("id"), str):
            status[claim["id"]] = str(claim.get("status", ""))
    return status, set(status)


def _validate_all(cands: list[Any], rubric_doc: dict[str, Any],
                  known: set[str] | None) -> None:
    seen: set[str] = set()
    ids = [cand.get("id") if isinstance(cand, dict) else None for cand in cands]
    for cid in ids:
        _require(isinstance(cid, str) and bool(cid.strip()), "every candidate needs a non-empty string id")
        _require(cid not in seen, f"duplicate candidate id {cid}")
        seen.add(cid)
    errors = [f"{cand.get('id')}: {err}" for cand in cands
              for err in validate_candidate(cand, rubric_doc, known)]
    _require(not errors, "candidate validation failed: " + "; ".join(errors))


def route(candidates_doc: dict[str, Any], rubric_doc: dict[str, Any],
          frontier_doc: dict[str, Any] | None = None) -> dict[str, Any]:
    """Route every candidate; return the ranking document (no compensatory score)."""
    _require(isinstance(candidates_doc, dict) and isinstance(rubric_doc, dict),
             "candidates and rubric must be objects")
    validate_rubric(rubric_doc)
    bad_keys = forbidden_keys(candidates_doc)
    _require(not bad_keys, "forbidden single-score key(s): " + ", ".join(bad_keys))
    cands = candidates_doc.get("candidates")
    _require(isinstance(cands, list) and len(cands) > 0, "candidates must be a non-empty list")
    axis_order = rubric_doc["axis_order"]
    allowed = rubric_doc["obligations_allowed"]
    claim_status, known = _collect_claim_status(frontier_doc)
    _validate_all(cands, rubric_doc, known)
    gates_by_id = {c["id"]: evaluate_gates(c, allowed) for c in cands}
    failures_by_id = {cid: [g["fail_code"] for gid, g in gates.items() if not g["pass"]]
                      for cid, gates in gates_by_id.items()}
    eligible = [c for c in cands if not failures_by_id[c["id"]]]
    layer_info = compute_layers(eligible, axis_order)
    entries = [build_entry(c, gates_by_id[c["id"]], failures_by_id[c["id"]], layer_info,
                           axis_order, claim_status) for c in cands]
    entries.sort(key=lambda e: (e["tier"], e["pareto_layer"] if e["pareto_layer"] is not None else 99, e["id"]))
    for index, entry in enumerate(entries, start=1):
        entry["rank"] = index
    tier_counts = {str(t): sum(1 for e in entries if e["tier"] == t) for t in (1, 2, 3, 4)}
    goals = frontier_doc.get("goals") if isinstance(frontier_doc, dict) else None
    rubric_digest = hashlib.sha256(
        json.dumps(rubric_doc, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
    return {
        "tool": "direction_router", "schema_version": 1,
        "as_of": candidates_doc.get("as_of"), "base_commit": candidates_doc.get("base_commit"),
        "dataset_id": candidates_doc.get("dataset_id"), "rubric_id": rubric_doc.get("rubric_id"),
        "rubric_sha256": rubric_digest, "aggregation": "pareto_nondominated_sort",
        "axis_order": axis_order, "scale": rubric_doc["aggregation"]["scale"],
        "hard_gates": [g["id"] for g in rubric_doc["hard_gates"]],
        "goals_from_frontier": goals, "candidates_total": len(entries), "tier_counts": tier_counts,
        "tier_labels": {str(t): rubric_doc["tiers"][str(t)]["label"] for t in (1, 2, 3, 4)},
        "ranking": entries, "auto_demoted": [e["id"] for e in entries if e["tier"] == 4],
    }


def _md_cell(value: Any) -> str:
    text = "" if value is None else str(value)
    return " ".join(text.replace("|", "\\|").split())


def _format_candidate_block(entry: dict[str, Any], result: dict[str, Any]) -> list[str]:
    order = result["axis_order"]
    axes = ", ".join(f"{k}={entry['axes'][k]}" for k in order)
    gates = ", ".join(f"{gid}={entry['hard_gates'][gid]}" for gid in GATE_ORDER)
    cmd = f"`{entry['next_command']}`" if entry.get("next_command") else "none (define the next test first)"
    return [
        f"### {entry['id']} - {entry['title']}",
        f"- Line: {entry['line']}",
        f"- Gates: {gates}",
        f"- Axes: {axes} -> Pareto layer {entry['pareto_layer']}",
        f"- Why this tier: {entry['reason']}",
        f"- Why: {entry['why']}",
        f"- Falsifier: {_md_cell(entry['falsifier'])}",
        f"- Stop rule: {_md_cell(entry['stop_rule'])}",
        f"- Next command: {cmd}",
        "",
    ]


def format_markdown(result: dict[str, Any]) -> str:
    """Render a routing result as a Markdown report."""
    _require(isinstance(result, dict) and isinstance(result.get("ranking"), list), "result needs ranking")
    lines = [f"# COLLATZ-X direction ranking - {result.get('as_of')}", ""]
    lines.append(f"Base commit `{result.get('base_commit')}`; dataset `{result.get('dataset_id')}`; "
                 f"rubric `{result.get('rubric_id')}` with sha256 `{str(result.get('rubric_sha256', ''))[:16]}`.")
    lines.append("")
    lines.append("Aggregation is Pareto non-dominated sorting on five ordinal axes (integrality, escape, "
                 "falsifiability, model_test, leverage; scale 0, 0.5, 1), with no weighted sum and no proof status changed.")
    lines.append("")
    goals = result.get("goals_from_frontier")
    if isinstance(goals, dict):
        goal_text = ", ".join(f"{k}={v}" for k, v in sorted(goals.items()))
        lines.append(f"Frontier goals after routing remain unchanged at {goal_text}.")
        lines.append("")
    counts = result.get("tier_counts", {})
    labels = result.get("tier_labels", {})
    summary = " | ".join(f"Tier {t} {labels.get(str(t), '')}: {counts.get(str(t), 0)}" for t in (1, 2, 3, 4))
    lines += [f"Summary: {summary} | total: {result.get('candidates_total')}", ""]
    lines.append("| Rank | Tier | ID | Obligation | Gates | Vector | Layer | Why this tier |")
    lines.append("|---:|---:|---|---|---|---|---:|---|")
    for e in result["ranking"]:
        gate_text = "PASS" if e["gate_pass"] else "FAIL: " + ", ".join(e["gate_failures"])
        vec = "/".join(str(v) for v in e["vector"])
        layer = "-" if e["pareto_layer"] is None else str(e["pareto_layer"])
        lines.append(f"| {e['rank']} | {e['tier']} | `{e['id']}` | {_md_cell(e['obligation'])} | {gate_text} | "
                     f"{vec} | {layer} | {_md_cell(e['reason'] + ' ' + str(e['why']))} |")
    lines.append("")
    for tier in (1, 2, 3):
        subset = [e for e in result["ranking"] if e["tier"] == tier]
        if not subset:
            continue
        lines += [f"## Tier {tier} - {labels.get(str(tier), '')}", ""]
        for entry in subset:
            lines += _format_candidate_block(entry, result)
    blocked = [e for e in result["ranking"] if e["tier"] == 4]
    if blocked:
        lines += ["## Tier 4 - BLOCKED (auto-demoted, non-compensating)", "",
                  "| ID | Obligation | Failed hard gates | Why |", "|---|---|---|---|"]
        for e in blocked:
            lines.append(f"| `{e['id']}` | {_md_cell(e['obligation'])} | {', '.join(e['gate_failures'])} | "
                         f"{_md_cell(e['why'])} |")
        lines.append("")
    lines += ["This ranking is guidance only; it changes no proof status and both universal obligations remain OPEN.", ""]
    return "\n".join(lines)


def _fixture_rubric() -> dict[str, Any]:
    return {
        "schema_version": 1, "rubric_id": "FIXTURE",
        "aggregation": {"method": "pareto_nondominated_sort", "compensatory": False, "scale": [0, 0.5, 1]},
        "obligations_allowed": ["divergence", "nontrivial_cycles", "both"],
        "hard_gates": [{"id": gid, "fail_code": gid, "rule": "fixture"} for gid in GATE_ORDER],
        "axis_order": list(AXIS_NAMES),
        "axes": {name: {"anchors": {"0": "a", "0.5": "b", "1": "c"}} for name in AXIS_NAMES},
        "tiers": {str(t): {"label": TIER_LABELS[t]} for t in (1, 2, 3, 4)},
    }


def _cand(cid: str, vector: list[float], **overrides: Any) -> dict[str, Any]:
    base: dict[str, Any] = {
        "id": cid, "title": f"fixture {cid}", "obligation": "divergence", "line": "fixture",
        "source": ["fixture"], "claim_ids": [], "uses_integrality": True, "integrality_note": "fixture",
        "status": "OPEN", "refuted": False, "barrier_state": "none",
        "axes": dict(zip(AXIS_NAMES, vector)),
        "next_test": {"test": "fixture test", "falsifier": "fixture falsifier",
                      "stop_rule": "fixture stop", "preregisterable": True},
        "next_command": "true", "why": "fixture candidate",
    }
    base.update(overrides)
    return base


def _self_test_controls() -> int:
    rubric = _fixture_rubric()
    frontier = {"goals": {"divergence": "OPEN", "nontrivial_cycles": "OPEN"},
                "claims": [{"id": "CLAIM_A", "status": "OPEN"}]}
    res = route({"candidates": [_cand("GOOD", [1, 1, 1, 1, 1]), _cand("NEAR", [1, 1, 1, 0.5, 1]),
                                _cand("WEAK", [1, 0.5, 0.5, 0.5, 0])]}, rubric, frontier)
    by_id = {e["id"]: e for e in res["ranking"]}
    assert by_id["GOOD"]["tier"] == 1 and by_id["GOOD"]["pareto_layer"] == 1
    assert by_id["NEAR"]["tier"] == 2 and "GOOD" in by_id["NEAR"]["dominated_by"]
    assert by_id["WEAK"]["tier"] == 3
    assert res["goals_from_frontier"] == {"divergence": "OPEN", "nontrivial_cycles": "OPEN"}
    pair = route({"candidates": [_cand("X", [1, 0.5, 0.5, 0.5, 0.5]),
                                 _cand("Y", [0.5, 1, 0.5, 0.5, 0.5])]}, rubric, frontier)
    assert all(e["tier"] == 1 and e["pareto_layer"] == 1 for e in pair["ranking"])
    blocked = [
        _cand("NO_OBLIGATION", [1, 1, 1, 1, 1], obligation="control"),
        _cand("REAL_AGNOSTIC", [0, 1, 1, 1, 1], uses_integrality=False),
        _cand("REFUTED_CARD", [1, 1, 1, 1, 1], refuted=True, status="REFUTED"),
        _cand("EXHAUSTED_CARD", [1, 1, 1, 1, 1], barrier_state="exhausted", status="EXHAUSTED_BARRIER"),
        _cand("NO_TEST", [1, 1, 0, 1, 1], next_test=None),
    ]
    res2 = route({"candidates": blocked}, rubric, frontier)
    codes = {e["id"]: e["gate_failures"] for e in res2["ranking"]}
    assert all(e["tier"] == 4 and not e["gate_pass"] for e in res2["ranking"])
    assert "OBLIGATION_TARGET_MISSING" in codes["NO_OBLIGATION"]
    assert "BARRIER_REAL_MAP_AGNOSTIC" in codes["REAL_AGNOSTIC"]
    assert "REFUTED" in codes["REFUTED_CARD"]
    assert "EXHAUSTED_BARRIER" in codes["EXHAUSTED_CARD"]
    assert "NO_FALSIFIABLE_NEXT_TEST" in codes["NO_TEST"]
    e99 = _cand("PINNING_RATIO_2_3D", [0, 0, 0, 0, 0], uses_integrality=False,
                refuted=True, status="REFUTED", next_test=None)
    res3 = route({"candidates": [e99]}, rubric, frontier)
    fails = res3["ranking"][0]["gate_failures"]
    assert res3["ranking"][0]["tier"] == 4 and "REFUTED" in fails and "BARRIER_REAL_MAP_AGNOSTIC" in fails
    return 12


def _self_test_rejections() -> int:
    rubric = _fixture_rubric()
    frontier = {"goals": {"divergence": "OPEN", "nontrivial_cycles": "OPEN"},
                "claims": [{"id": "CLAIM_A", "status": "OPEN"}]}
    bad_doc = {"candidates": [_cand("BAD", [1, 1, 1, 1, 1], weighted_score=0.9)]}
    try:
        route(bad_doc, rubric, frontier)
    except ValueError as exc:
        assert "forbidden" in str(exc)
    else:
        raise AssertionError("weighted_score input was not rejected")
    for bad in ({"candidates": [_cand("DUP", [1, 1, 1, 1, 1]), _cand("DUP", [1, 1, 1, 1, 1])]},
                {"candidates": [_cand("BADCLAIM", [1, 1, 1, 1, 1], claim_ids=["NOPE"])]}):
        try:
            route(bad, rubric, frontier)
        except ValueError as exc:
            assert str(exc)
        else:
            raise AssertionError("invalid candidate document was not rejected")
    doc = {"candidates": [_cand("A", [1, 1, 1, 1, 1]), _cand("B", [0.5, 0.5, 1, 0.5, 0.5])]}
    first = json.dumps(route(doc, rubric, frontier), sort_keys=True)
    second = json.dumps(route(doc, rubric, frontier), sort_keys=True)
    assert first == second
    assert forbidden_keys(route(doc, rubric, frontier)) == []
    return 5


def _self_test_dataset() -> int:
    cand_path = ROOT / "STRATEGY" / "direction_candidates_2026-12-27.json"
    _require(cand_path.exists() and DEFAULT_RUBRIC.exists() and DEFAULT_FRONTIER.exists(),
             "direction dataset files are missing for the E99 regression self-test")
    result = route(load_json_object(cand_path), load_json_object(DEFAULT_RUBRIC), load_json_object(DEFAULT_FRONTIER))
    by_id = {e["id"]: e for e in result["ranking"]}
    e99 = by_id.get("PINNING_RATIO_2_3D_REFUTED")
    assert e99 is not None and e99["tier"] == 4 and not e99["gate_pass"]
    assert "REFUTED" in e99["gate_failures"] and "BARRIER_REAL_MAP_AGNOSTIC" in e99["gate_failures"]
    assert all(e["gate_pass"] and e["pareto_layer"] == 1 for e in result["ranking"] if e["tier"] == 1)
    assert all(not e["gate_pass"] for e in result["ranking"] if e["tier"] == 4)
    assert result["goals_from_frontier"] == {"divergence": "OPEN", "nontrivial_cycles": "OPEN"}
    assert sorted(result["auto_demoted"]) == sorted(e["id"] for e in result["ranking"] if e["tier"] == 4)
    assert forbidden_keys(result) == []
    md = format_markdown(result)
    assert "Tier 4" in md and "PINNING_RATIO_2_3D_REFUTED" in md
    return 7


def self_test() -> None:
    """Run synthetic positive/negative controls and the real E99 regression."""
    checks = _self_test_controls() + _self_test_rejections() + _self_test_dataset()
    print(f"PASS: {checks} direction-router controls; no proof status evaluated.")


def main(argv: list[str] | None = None) -> int:
    """CLI entry point: route candidates to Markdown or JSON, or run the self-test."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--candidates", type=Path)
    parser.add_argument("--rubric", type=Path, default=DEFAULT_RUBRIC)
    parser.add_argument("--frontier", type=Path, default=DEFAULT_FRONTIER)
    parser.add_argument("--format", choices=("md", "json"), default="md")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)
    if args.self_test:
        self_test()
        return 0
    if args.candidates is None:
        parser.error("--candidates is required unless --self-test is given")
    try:
        result = route(load_json_object(args.candidates), load_json_object(args.rubric),
                       load_json_object(args.frontier))
    except ValueError as exc:
        print(f"direction_router: error: {exc}", file=sys.stderr)
        return 2
    if args.format == "json":
        output = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    else:
        output = format_markdown(result)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(output, encoding="utf-8")
    else:
        sys.stdout.write(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
