"""Simulated access routing. Every request stays pending."""

def route(request):
    if not isinstance(request, dict):
        return "CLARIFY", "Invalid request"
    system = request.get("system")
    role = request.get("role")
    hours = request.get("hours")
    if (system not in ("sandbox", "production")
            or role not in ("reader", "admin")
            or type(hours) is not int or hours < 1):
        return "CLARIFY", "Check system, role and duration"
    if system == "production" or role == "admin" or hours > 8:
        return "SECURITY", "Sensitive access or extended duration"
    return "MANAGER", "Standard sandbox request"
