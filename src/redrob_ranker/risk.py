from __future__ import annotations

from .models import ScoredCandidate
from .schema import RiskSignal


def detect_risks(scored: ScoredCandidate) -> tuple[RiskSignal, ...]:
    risks: list[RiskSignal] = []
    for flag in scored.features.risk_flags:
        severity = "high" if flag in {"keyword-stuffed profile", "outside India and unwilling to relocate"} else "medium"
        risks.append(
            RiskSignal(
                risk_type=flag.replace(" ", "_"),
                severity=severity,
                evidence=flag,
                score_impact=-abs(scored.components.risk),
                explanation=f"Profile shows risk signal: {flag}. Recruiter should verify before shortlisting.",
            )
        )
    if scored.features.keyword_stuffing_risk:
        risks.append(
            RiskSignal(
                risk_type="keyword_stuffing",
                severity="high",
                evidence="High keyword volume with weaker proof evidence.",
                score_impact=-abs(scored.components.risk or 5.0),
                explanation="The system penalizes repeated terms when career/project proof is thin.",
            )
        )
    return tuple(risks)
