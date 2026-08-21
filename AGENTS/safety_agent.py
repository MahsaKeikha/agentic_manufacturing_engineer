def run(context):
    return {"agent":"safety","hazards":context.get("hazards",[]),"status":"reviewed"}
