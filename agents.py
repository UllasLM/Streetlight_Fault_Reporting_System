"""Small, explainable agent workflow. No paid AI API or internet connection required."""

class TriageAgent:
    def analyse(self, description):
        text = description.lower()
        urgent_words = ["sparking", "electric shock", "fire", "smoke", "fallen", "hanging wire", "exposed wire"]
        medium_words = ["flickering", "dim", "blinking", "intermittent"]
        if any(word in text for word in urgent_words):
            return {"category": "Electrical safety risk", "priority": "Critical"}
        if any(word in text for word in medium_words):
            return {"category": "Flickering / dim light", "priority": "Medium"}
        if any(word in text for word in ["not working", "not lighting", "dark", "broken", "off"]):
            return {"category": "Streetlight not working", "priority": "High"}
        return {"category": "General streetlight issue", "priority": "Normal"}


class RoutingAgent:
    def route(self, category, priority):
        if priority == "Critical":
            return "Emergency Electrical Team", "Escalate immediately. Keep people away and arrange an urgent safety inspection."
        if priority == "High":
            return "Streetlight Maintenance Team", "Inspect the streetlight, wiring and power supply; repair or replace the faulty unit."
        if priority == "Medium":
            return "Electrical Maintenance Team", "Inspect the lamp, connector and supply for an intermittent fault."
        return "Ward Maintenance Team", "Verify the complaint during the next routine streetlight inspection."


class ResponseAgent:
    def create_acknowledgement(self, priority, department):
        return (f"Your complaint has been analysed as {priority} priority and routed to "
                f"{department}. The maintenance team can review the report from the dashboard.")


class FaultCoordinator:
    """Orchestrates specialist agents and returns one decision for the application."""
    def __init__(self):
        self.triage = TriageAgent()
        self.routing = RoutingAgent()
        self.response = ResponseAgent()

    def handle_report(self, description, location):
        triage_result = self.triage.analyse(description)
        department, action = self.routing.route(
            triage_result["category"], triage_result["priority"]
        )
        acknowledgement = self.response.create_acknowledgement(
            triage_result["priority"], department
        )
        return {
            **triage_result,
            "department": department,
            "recommended_action": action,
            "acknowledgement": acknowledgement,
            "location_received": location
        }
