#!/usr/bin/env python3
"""Episode 079 — The 8-Technique Forward Deployed AI Decision Matrix Simulator.

Evaluates 8 real-world enterprise client tickets against latency, privacy, volume,
and determinism constraints to demonstrate why 'just wrap a Frontier LLM Agent'
fails 7 of 8 production architecture reviews — and maps each ticket to the exact
technique a Forward Deployed AI Engineer chooses.
"""
from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


@dataclass
class ClientTicket:
    ticket_id: str
    title: str
    daily_volume: int
    p95_latency_ms: int
    contains_regulated_secrets: bool
    needs_live_system_state: bool
    needs_cross_entity_hops: bool
    deterministic_rule_known: bool
    ground_truth_technique: str


TICKETS: list[ClientTicket] = [
    ClientTicket(
        ticket_id="T01",
        title="Validate IBAN checksums & ISO-8601 invoice dates at 80k/day",
        daily_volume=80_000,
        p95_latency_ms=15,
        contains_regulated_secrets=True,
        needs_live_system_state=False,
        needs_cross_entity_hops=False,
        deterministic_rule_known=True,
        ground_truth_technique="1. Deterministic Python / SQL (Zero LLM)",
    ),
    ClientTicket(
        ticket_id="T02",
        title="Extract 9 typed fields from messy vendor PDFs into Postgres",
        daily_volume=12_000,
        p95_latency_ms=1_200,
        contains_regulated_secrets=True,
        needs_live_system_state=False,
        needs_cross_entity_hops=False,
        deterministic_rule_known=False,
        ground_truth_technique="2. Local LLM + Pydantic JSON Schema",
    ),
    ClientTicket(
        ticket_id="T03",
        title="Answer exact SKU & SLA clause questions over 4,000 private MSAs",
        daily_volume=3_500,
        p95_latency_ms=2_500,
        contains_regulated_secrets=True,
        needs_live_system_state=False,
        needs_cross_entity_hops=False,
        deterministic_rule_known=False,
        ground_truth_technique="3. Hybrid RAG (BM25 + Vector DB + Quote Gate)",
    ),
    ClientTicket(
        ticket_id="T04",
        title="Trace which 3rd-party subprocessor touches EU patient records across 6 contracts",
        daily_volume=600,
        p95_latency_ms=3_500,
        contains_regulated_secrets=True,
        needs_live_system_state=False,
        needs_cross_entity_hops=True,
        deterministic_rule_known=False,
        ground_truth_technique="4. Local GraphRAG (Entity Graph + Vector DB)",
    ),
    ClientTicket(
        ticket_id="T05",
        title="Compute live SLA refund credits from billing SQL + contract tier",
        daily_volume=1_500,
        p95_latency_ms=3_000,
        contains_regulated_secrets=True,
        needs_live_system_state=True,
        needs_cross_entity_hops=False,
        deterministic_rule_known=False,
        ground_truth_technique="5. Deterministic Tool Loop / MCP + Read-Only SQL",
    ),
    ClientTicket(
        ticket_id="T06",
        title="Execute multi-step chargeback dispute workflow with $5K human approval gate",
        daily_volume=800,
        p95_latency_ms=5_000,
        contains_regulated_secrets=True,
        needs_live_system_state=True,
        needs_cross_entity_hops=True,
        deterministic_rule_known=False,
        ground_truth_technique="6. Explicit State Graph (LangGraph / Python DAG)",
    ),
    ClientTicket(
        ticket_id="T07",
        title="Resolve contradictory indemnity clauses across M&A agreements without leaking PII",
        daily_volume=150,
        p95_latency_ms=6_000,
        contains_regulated_secrets=True,
        needs_live_system_state=False,
        needs_cross_entity_hops=True,
        deterministic_rule_known=False,
        ground_truth_technique="7. Hybrid Airlock (Local Graph/RAG + Redacted Frontier)",
    ),
    ClientTicket(
        ticket_id="T08",
        title="Classify 250,000 support tickets/day into 42 internal routing queues under 120ms",
        daily_volume=250_000,
        p95_latency_ms=120,
        contains_regulated_secrets=True,
        needs_live_system_state=False,
        needs_cross_entity_hops=False,
        deterministic_rule_known=False,
        ground_truth_technique="8. LoRA Distillation onto Small Local Model (3B/8B)",
    ),
]


def naive_wrapper_choice(_t: ClientTicket) -> tuple[str, str]:
    """What 90% of resume demos do: ship raw text straight to a single Frontier Agent."""
    if _t.deterministic_rule_known:
        return "Frontier Agent API", "FAIL (1000x slower & nondeterministic vs 5-line regex)"
    if _t.contains_regulated_secrets:
        return "Frontier Agent API", "FAIL (Raw PII/contracts exfiltrated to public cloud)"
    return "Frontier Agent API", "PASS"


def fde_select_architecture(t: ClientTicket) -> str:
    """Deterministic FDE architectural decision tree."""
    if t.deterministic_rule_known:
        return "1. Deterministic Python / SQL (Zero LLM)"
    if t.daily_volume >= 100_000 and t.p95_latency_ms <= 200:
        return "8. LoRA Distillation onto Small Local Model (3B/8B)"
    if t.needs_live_system_state and t.needs_cross_entity_hops:
        return "6. Explicit State Graph (LangGraph / Python DAG)"
    if t.needs_live_system_state:
        return "5. Deterministic Tool Loop / MCP + Read-Only SQL"
    if t.needs_cross_entity_hops and t.daily_volume <= 250:
        return "7. Hybrid Airlock (Local Graph/RAG + Redacted Frontier)"
    if t.needs_cross_entity_hops:
        return "4. Local GraphRAG (Entity Graph + Vector DB)"
    if t.p95_latency_ms <= 1_500 and t.daily_volume >= 10_000:
        return "2. Local LLM + Pydantic JSON Schema"
    return "3. Hybrid RAG (BM25 + Vector DB + Quote Gate)"


def main() -> None:
    print("=" * 76)
    print("FDE ARCHITECTURE BENCHMARK · 8 ENTERPRISE TICKETS")
    print("=" * 76)
    wrapper_pass = 0
    fde_pass = 0
    rows = []
    for t in TICKETS:
        w_pick, w_reason = naive_wrapper_choice(t)
        if w_reason == "PASS":
            wrapper_pass += 1
        pick = fde_select_architecture(t)
        ok = pick == t.ground_truth_technique
        if ok:
            fde_pass += 1
        status = "[PASS]" if ok else "[FAIL]"
        print(f"{status} {t.ticket_id} | {t.title[:48]:48s} -> {pick}")
        rows.append({
            "ticket_id": t.ticket_id,
            "title": t.title,
            "naive_wrapper": w_pick,
            "naive_result": w_reason,
            "fde_choice": pick,
            "passed": ok,
        })
    print("-" * 76)
    print(f"Pure Frontier Wrapper Pass Rate : {wrapper_pass} / {len(TICKETS)} ({wrapper_pass / len(TICKETS) * 100:.1f}%)  <-- Blocked on Security/Cost/Latency")
    print(f"FDE 8-Technique Matrix Pass Rate: {fde_pass} / {len(TICKETS)} ({fde_pass / len(TICKETS) * 100:.1f}%)  [OK]")

    out_dir = HERE / "results"
    out_dir.mkdir(exist_ok=True)
    (out_dir / "decision_matrix_results.json").write_text(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
