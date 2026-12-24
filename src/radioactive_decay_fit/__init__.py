from __future__ import annotations

import math
def solve(t1,count1,t2,count2):
    if count1<=0 or count2<=0 or t2<=t1 or count2>=count1: raise ValueError("decaying positive measurements at increasing times required")
    return (t2-t1)*math.log(2)/math.log(count1/count2)
