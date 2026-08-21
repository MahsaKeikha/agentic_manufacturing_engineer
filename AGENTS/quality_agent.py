def run(context):
    return {"agent":"quality","quality_risks":context.get("quality_risks",[]),"status":"reviewed"}
