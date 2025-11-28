from datetime import date, timedelta, datetime

EMP = {
    "emp_001":{
        "CL":12,"SL":10,"PL":15,
        "CL_taken":2,"SL_taken":1,"PL_taken":0
    }
}

def parse(d): return datetime.strptime(d,"%Y-%m-%d").date()

def get_leave_balance(emp):
    e=EMP[emp]
    return {
        "CL":e["CL"]-e["CL_taken"],
        "SL":e["SL"]-e["SL_taken"],
        "PL":e["PL"]-e["PL_taken"],
    }

def working_days(start,end):
    c=0
    for i in range((end-start).days+1):
        d=start+timedelta(days=i)
        if d.weekday()<5: c+=1
    return c

def apply_leave(emp,start,end,typ):
    days=working_days(start,end)
    bal=get_leave_balance(emp)[typ]
    if days>bal:
        return False,f"Not enough balance. Need {days}, have {bal}"
    key=typ+"_taken"
    EMP[emp][key]+=days
    return True,f"Leave applied: {days} days"
