def authorize(action,human_approved=False):
    consequential={"release_process","change_machine_settings","approve_production","override_safety"}
    return human_approved if action in consequential else True
