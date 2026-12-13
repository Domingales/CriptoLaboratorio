"""Describe the actual review window without rewriting the registered protocol."""
import datetime as dt

def evaluation_window(registered_protocol, source_protocol, events):
    times = [e["time"] for e in events if e["period"] == "holdout"]
    def utc(value):
        return dt.datetime.fromtimestamp(value / 1000, dt.timezone.utc).isoformat()
    return {
        "registered_review_period": registered_protocol["review_period"],
        "holdout_start": source_protocol["holdout_start"],
        "source_end_exclusive": source_protocol["source_end_exclusive"],
        "first_holdout_decision_utc": utc(min(times)) if times else None,
        "last_holdout_decision_utc": utc(max(times)) if times else None,
        "holdout_events": len(times),
        "note": "Metrics use the supplied holdout events through the source cutoff; "
                "the registered review period is retained unchanged for provenance. "
                "Decision bounds do not assert continuous data coverage.",
    }
