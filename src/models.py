from dataclasses import dataclass, field
from typing import Literal, Optional

ProcessState = Literal["Idle", "Fill", "HeatUp", "Hold", "Cool", "Discharge"]
Severity = Literal["Warning", "Critical"]
AlertStatus = Literal["Active", "Acknowledged"]

@dataclass(frozen=True)
class SensorReading:
    event_id: str | int
    timestamp: float
    batch_id: str
    state: ProcessState
    T: Optional[float] = None
    pH: Optional[float] = None
    P: Optional[float] = None
    dTdt: Optional[float] = None
    Kappa: Optional[float] = None
    Mu: Optional[float] = None
    Tau: Optional[float] = None
    Q_in: Optional[float] = None
    Q_out: Optional[float] = None
    is_valid: bool = True

@dataclass
class AlertRule:
    rule_id: str
    parameter: Literal["T", "pH", "P", "dTdt"]
    bound_type: Literal["min", "max", "range"]
    min_val: Optional[float]
    max_val: Optional[float]
    applicable_states: list[ProcessState]
    persistence_n: int
    severity: Severity

    def to_summary(self) -> str:
        limits = f"[{self.min_val}, {self.max_val}]"
        return f"{self.rule_id}: {self.parameter} {self.bound_type} {limits} in {self.applicable_states} (N={self.persistence_n})"

@dataclass
class AlertRecord:
    alert_id: str
    batch_id: str
    parameter: str
    rule_summary: str
    observed_value: float
    severity: Severity
    state: ProcessState
    created_at: float
    status: AlertStatus = "Active"
    acknowledged_at: Optional[float] = None