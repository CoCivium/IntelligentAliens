#!/usr/bin/env python3
"""Deterministic synthetic living-edition recovery exercise (2026-12-17).
Python 3.10+, standard library only. Run: python3 -B living-edition-recovery-r0.py
No filesystem, network, clock, publication, FU or real personal data access.
The caller supplies a pinned manifest and eligible simulated sources. Hashes
show consistency with that manifest, not its authenticity or distribution rights.
"""
from hashlib import sha256
from dataclasses import dataclass
import json

def fingerprint(data):
    return sha256(data.encode("utf-8")).hexdigest()

@dataclass(frozen=True)
class Offer:
    edition: str
    part: str
    data: str
    source: str
    eligible: bool = True

def recover(edition, manifest, offers):
    """Select exact, eligible components; never substitute a newer edition."""
    if not edition or not manifest or any(
        not isinstance(k, str) or not k or not isinstance(v, str)
        or len(v) != 64 or any(c not in '0123456789abcdef' for c in v)
        for k, v in manifest.items()
    ):
        return {"status": "INVALID_MANIFEST", "selected": {}, "missing": [],
                "rejected": [], "publication": False}
    selected, rejected = {}, []
    for offer in sorted(offers, key=lambda o: (o.part, o.source, o.edition, fingerprint(o.data))):
        if not offer.eligible:
            why = "INELIGIBLE_SOURCE"
        elif offer.edition != edition:
            why = "OTHER_EDITION"
        elif offer.part not in manifest:
            why = "UNREQUESTED_PART"
        elif fingerprint(offer.data) != manifest[offer.part]:
            why = "HASH_MISMATCH"
        else:
            selected.setdefault(offer.part, {"sha256": fingerprint(offer.data),
                                               "source": offer.source})
            continue
        rejected.append({"part": offer.part, "source": offer.source, "reason": why})
    missing = sorted(set(manifest)-set(selected))
    return {"status": "INCOMPLETE" if missing else "EXACT_COMPONENT_MATCH",
            "selected": selected, "missing": missing, "rejected": rejected,
            "publication": False}

def exercise():
    part = {"intro": "A fictional library.", "chapter": "Read, question, leave.",
            "notes": "This edition is a synthetic fixture."}
    manifest = {k: fingerprint(v) for k,v in part.items()}
    e = "fictional-v1"
    a = [Offer(e,k,v,"A") for k,v in part.items()]
    b = [Offer(e,k,v,"B") for k,v in part.items()]
    next_version = [Offer("fictional-v2",k,v,"D") for k,v in part.items()]
    cases = [
        ("single intact source", manifest, a, "EXACT_COMPONENT_MATCH", [], set()),
        ("source A removed; B survives", manifest, b, "EXACT_COMPONENT_MATCH", [], set()),
        ("fragmented copies", manifest, [a[0], b[1], a[2]], "EXACT_COMPONENT_MATCH", [], set()),
        ("corrupt chapter; intact B", manifest, [a[0], a[2], Offer(e,"chapter","Changed","A"), b[1]],
         "EXACT_COMPONENT_MATCH", [], {"HASH_MISMATCH"}),
        ("only corrupt chapter", manifest, [a[0], a[2], Offer(e,"chapter","Changed","A")],
         "INCOMPLETE", ["chapter"], {"HASH_MISMATCH"}),
        ("no offers", manifest, [], "INCOMPLETE", sorted(part), set()),
        ("new edition not substitute", manifest, next_version, "INCOMPLETE", sorted(part), {"OTHER_EDITION"}),
        ("parallel legitimate editions", manifest, a+next_version, "EXACT_COMPONENT_MATCH", [], {"OTHER_EDITION"}),
        ("source ineligible despite matching bytes", manifest, [Offer(e,k,v,"C",False) for k,v in part.items()],
         "INCOMPLETE", sorted(part), {"INELIGIBLE_SOURCE"}),
        ("eligible alternative after source restriction", manifest, a+[Offer(e,"intro",part["intro"],"C",False)],
         "EXACT_COMPONENT_MATCH", [], {"INELIGIBLE_SOURCE"}),
        ("unrequested part not acquired", manifest, a+[Offer(e,"private","synthetic extra","A")],
         "EXACT_COMPONENT_MATCH", [], {"UNREQUESTED_PART"}),
        ("malformed manifest", {"intro":"bad"}, a, "INVALID_MANIFEST", [], set()),
        ("empty manifest", {}, a, "INVALID_MANIFEST", [], set()),
        ("duplicate exact offers", manifest, a+b+a, "EXACT_COMPONENT_MATCH", [], set()),
    ]
    results = []
    for name,m,offers,status,missing,reasons in cases:
        out = recover(e,m,offers)
        assert out["status"] == status, (name,out)
        assert out["missing"] == missing, (name,out)
        assert {x["reason"] for x in out["rejected"]} == reasons, (name,out)
        assert not out["publication"], (name,out)
        assert out == recover(e,m,list(reversed(offers))), (name,"order sensitivity")
        for k,v in out["selected"].items():
            assert v["sha256"] == m[k], (name,k)
        results.append({"case": name, "status": status, "missing": missing,
                        "rejection_reasons": sorted(reasons), "passed": True})
    # Matching component hashes tell us nothing about authority or readable rendering.
    return {"schema": "IA.living-edition-recovery.fixture.r0",
            "passed": len(results), "total": len(cases), "cases": results,
            "nonclaims": ["SYNTHETIC_IN_MEMORY_ONLY", "NO_REAL_FEDERATION",
                          "NO_READABILITY_OR_ACCESSIBILITY_PROOF",
                          "NO_AUTHENTICATED_MANIFEST_OR_SOURCE_AUTHORITY",
                          "NO_RIGHTS_OR_WITHDRAWAL_ENFORCEMENT",
                          "NO_FU_RUNTIME_OR_INDEPENDENT_REPRODUCTION"]}

if __name__ == "__main__":
    print(json.dumps(exercise(), indent=2, sort_keys=True))
