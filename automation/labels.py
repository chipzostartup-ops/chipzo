"""Blogger labels for a post, derived from its draft tags.

The same rules were used to backfill the first 23 posts by hand, so the live
blog and every future post agree. Order matters only for display; a post gets
every label whose keywords overlap its tags, or "VLSI Basics" if none do.
"""

from __future__ import annotations

RULES: list[tuple[str, set[str]]] = [
    ("STA", {"sta", "timing", "ocv", "sdc", "setup", "hold", "wns", "tns", "timing-closure", "multicycle", "false-path", "skew", "jitter"}),
    ("CDC", {"cdc", "fifo", "metastability", "synchronizer", "gray-code"}),
    ("RTL", {"rtl", "verilog"}),
    ("Verification", {"verification", "uvm", "sva", "coverage", "assertions", "testbench"}),
    ("Physical Design", {"physical-design", "cts", "floorplanning", "ir-drop", "electromigration", "pnr", "antenna", "drc"}),
    ("DFT", {"dft", "atpg", "scan"}),
    ("Low Power", {"low-power", "clock-gating", "upf"}),
    ("Career", {"career", "resume", "jobs", "interview-prep"}),
]

DEFAULT_LABEL = "VLSI Basics"


def labels_for(tags: list[str] | None) -> list[str]:
    have = {str(t).strip().lower() for t in (tags or [])}
    found = [name for name, keys in RULES if have & keys]
    return found or [DEFAULT_LABEL]


if __name__ == "__main__":
    import sys

    print(", ".join(labels_for(sys.argv[1:])))
