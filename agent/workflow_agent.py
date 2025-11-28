from datetime import datetime
from . import leave_rules

class WorkflowAgent:
    def __init__(self):
        self.emp = "emp_001"

    def handle_request(self, t: str):
        t = t.lower()

        if "balance" in t:
            return str(leave_rules.get_leave_balance(self.emp))

        import re
        m = re.search(r"from (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2})", t)
        leave_type = "CL"
        if "sick" in t: leave_type="SL"
        if "privilege" in t or "pl" in t: leave_type="PL"

        if m:
            s, e = m.group(1), m.group(2)
            s = datetime.strptime(s,"%Y-%m-%d").date()
            e = datetime.strptime(e,"%Y-%m-%d").date()
            ok,msg = leave_rules.apply_leave(self.emp,s,e,leave_type)
            return msg

        return "Try: leave balance or apply leave from 2025-01-01 to 2025-01-02"
