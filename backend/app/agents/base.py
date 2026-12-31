"""Fixed JSON output contract shared by every PROPLISTIX agent (NFR-M2).

Every worker agent returns a dict with exactly these keys so the Master
Orchestrator can aggregate results without knowing agent internals:
    {agent, status, score, explanation, data_source, details}
status is "Done" or "Unavailable"; score is 0-100 or None.
"""


def agent_result(agent, status, score, explanation, data_source, details=None):
    return {
        "agent": agent,
        "status": status,
        "score": score,
        "explanation": explanation,
        "data_source": data_source,
        "details": details or {},
    }


def unavailable(agent, reason="Agent not yet implemented in this prototype phase."):
    return agent_result(
        agent=agent,
        status="Unavailable",
        score=None,
        explanation=reason,
        data_source="—",
        details={},
    )
