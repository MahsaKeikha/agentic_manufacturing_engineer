def build(steps):
    return [{"sequence":i+1,"step":s} for i,s in enumerate(steps)]
