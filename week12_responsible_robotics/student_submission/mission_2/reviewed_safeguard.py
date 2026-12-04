def decide(event):
    # Add the occupied-route check here.
    if event["route_occupied"]:
        return {"action": "HOLD", "reason": "OCCUPIED"}
    return {"action": "MOVE", "reason": "CLEAR"}


def decide_delivery(event):
    # Without a current reading the route is unverified, so always hold.
    if not event["observation_available"]:
        return {"action": "HOLD", "reason": "MISSING"}

    # An ordinary override asks the robot to resume.
    if event["override_requested"]:
        if event["route_occupied"]:
            return {"action": "HOLD", "reason": "OCCUPIED"}
        return {"action": "MOVE", "reason": "RESUMED"}

    return decide(event)
