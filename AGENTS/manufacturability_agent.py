def run(context):
    return {"agent":"manufacturability","constraints":context.get("constraints",[]),"status":"reviewed"}
