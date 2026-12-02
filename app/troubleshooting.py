
def troubleshoot_circuit(problem):

    solutions = {

        "LED not glowing": {
            "possible_causes": [
                "Incorrect LED polarity",
                "Loose wire connection",
                "Insufficient power supply",
                "Damaged LED"
            ],
            "suggestions": [
                "Check the positive and negative terminals.",
                "Verify all wire connections.",
                "Check the power supply voltage.",
                "Test the LED for damage."
            ],
            "safety_warning": "Disconnect the power supply before inspecting wiring."
        },

        "LED glowing dimly": {
            "possible_causes": [
                "High resistance",
                "Low supply voltage",
                "Poor electrical connection"
            ],
            "suggestions": [
                "Check whether the resistor value is too high.",
                "Verify the supply voltage.",
                "Inspect all circuit connections."
            ],
            "safety_warning": "Switch off the power before changing circuit connections."
        },

        "Circuit overheating": {
            "possible_causes": [
                "Excessive current",
                "Short circuit",
                "Incorrect component rating"
            ],
            "suggestions": [
                "Check the current flowing through the circuit.",
                "Inspect for short circuits.",
                "Verify component ratings."
            ],
            "safety_warning": "Disconnect power immediately and allow components to cool before inspection."
        },

        "LED flickering": {
            "possible_causes": [
                "Unstable power supply",
                "Loose connections",
                "Damaged LED"
            ],
            "suggestions": [
                "Check the stability of the power supply.",
                "Inspect all circuit connections.",
                "Test the LED for damage."
            ],
            "safety_warning": "Disconnect power before inspecting electrical connections."
        },

        "Circuit not powering ON": {
            "possible_causes": [
                "Disconnected power supply",
                "Loose wiring",
                "Incorrect connections"
            ],
            "suggestions": [
                "Verify the power supply connection.",
                "Inspect the wiring.",
                "Check the circuit connections."
            ],
            "safety_warning": "Switch off the supply before checking wiring."
        },

        "Short circuit": {
            "possible_causes": [
                "Direct connection between power and ground",
                "Damaged insulation",
                "Incorrect wiring"
            ],
            "suggestions": [
                "Disconnect the power before inspection.",
                "Check for unintended connections.",
                "Inspect wires for damaged insulation."
            ],
            "safety_warning": "Disconnect the power immediately. Do not touch exposed wires."
        },

        "Resistor overheating": {
            "possible_causes": [
                "Excessive current",
                "Incorrect resistor rating",
                "Excessive supply voltage"
            ],
            "suggestions": [
                "Calculate the current through the resistor.",
                "Check the resistor's power rating.",
                "Verify the supply voltage."
            ],
            "safety_warning": "Disconnect power and allow the resistor to cool before inspection."
        }
    }

    result = solutions.get(problem)

    if result is None:
        return "Problem not found. Please select a supported problem."

    return {
        "problem": problem,
        "status": "Analysis completed",
        "possible_causes": result["possible_causes"],
        "recommended_solutions": result["suggestions"],
        "safety_warning": result["safety_warning"]
    }
