def troubleshoot_circuit(problem):

    # ---------- Normalize User Input ----------

    normalized_problem = " ".join(
        problem.lower().strip().split()
    )

    # ---------- Troubleshooting Database ----------

    solutions = {

        "led not glowing": {
            "causes": [
                "Incorrect LED polarity",
                "Loose wire connection",
                "Insufficient power supply",
                "Damaged LED"
            ],
            "solutions": [
                "Check the positive and negative terminals.",
                "Verify all wire connections.",
                "Check the power supply voltage.",
                "Test the LED for damage."
            ],
            "safety_warning": "Disconnect the power supply before inspecting wiring."
        },

        "led glowing dimly": {
            "causes": [
                "High resistance",
                "Low supply voltage",
                "Poor electrical connection"
            ],
            "solutions": [
                "Check whether the resistor value is too high.",
                "Verify the supply voltage.",
                "Inspect all circuit connections."
            ],
            "safety_warning": "Switch off the power before changing circuit connections."
        },

        "circuit overheating": {
            "causes": [
                "Excessive current",
                "Short circuit",
                "Incorrect component rating"
            ],
            "solutions": [
                "Check the current flowing through the circuit.",
                "Inspect for short circuits.",
                "Verify component ratings."
            ],
            "safety_warning": "Disconnect power immediately and allow components to cool before inspection."
        },

        "led flickering": {
            "causes": [
                "Unstable power supply",
                "Loose connections",
                "Damaged LED"
            ],
            "solutions": [
                "Check the stability of the power supply.",
                "Inspect all circuit connections.",
                "Test the LED for damage."
            ],
            "safety_warning": "Disconnect power before inspecting electrical connections."
        },

        "circuit not powering on": {
            "causes": [
                "Disconnected power supply",
                "Loose wiring",
                "Incorrect connections"
            ],
            "solutions": [
                "Verify the power supply connection.",
                "Inspect the wiring.",
                "Check the circuit connections."
            ],
            "safety_warning": "Switch off the supply before checking wiring."
        },

        "short circuit": {
            "causes": [
                "Direct connection between power and ground",
                "Damaged insulation",
                "Incorrect wiring"
            ],
            "solutions": [
                "Disconnect the power before inspection.",
                "Check for unintended connections.",
                "Inspect wires for damaged insulation."
            ],
            "safety_warning": "Disconnect the power immediately. Do not touch exposed wires."
        },

        "resistor overheating": {
            "causes": [
                "Excessive current",
                "Incorrect resistor rating",
                "Excessive supply voltage"
            ],
            "solutions": [
                "Calculate the current through the resistor.",
                "Check the resistor's power rating.",
                "Verify the supply voltage."
            ],
            "safety_warning": "Disconnect power and allow the resistor to cool before inspection."
        },

        "motor not rotating": {
            "causes": [
                "Insufficient power supply",
                "Loose motor connections",
                "Damaged motor winding",
                "Excessive mechanical load",
                "Faulty motor driver"
            ],
            "solutions": [
                "Verify that the motor receives the required supply voltage.",
                "Inspect the motor wiring and connections.",
                "Check the motor winding for damage.",
                "Check whether the motor shaft is mechanically blocked.",
                "Inspect the motor driver circuit."
            ],
            "safety_warning": "Disconnect the power supply before inspecting motor wiring or mechanical components."
        }
    }

    # ---------- Match User Problem ----------

    aliases = {
        "led not glowing": "led not glowing",
        "led is not glowing": "led not glowing",
        "led not working": "led not glowing",

        "led glowing dimly": "led glowing dimly",
        "led dim": "led glowing dimly",

        "circuit overheating": "circuit overheating",
        "circuit is overheating": "circuit overheating",

        "led flickering": "led flickering",
        "led is flickering": "led flickering",

        "circuit not powering on": "circuit not powering on",
        "circuit not turning on": "circuit not powering on",
        "circuit not working": "circuit not powering on",

        "short circuit": "short circuit",
        "there is a short circuit": "short circuit",

        "resistor overheating": "resistor overheating",

        "motor not rotating": "motor not rotating",
        "motor is not rotating": "motor not rotating",
        "motor not running": "motor not rotating",
        "motor is not running": "motor not rotating",
        "motor not working": "motor not rotating"
    }

    matched_problem = aliases.get(normalized_problem)

    if matched_problem is None:
        return (
            "Problem not found. Please select a supported problem."
        )

    result = solutions[matched_problem]

    # ---------- Return Structured Analysis ----------

    return {
        "status": "Analysis completed",
        "causes": result["causes"],
        "solutions": result["solutions"],
        "safety_warning": result["safety_warning"]
    }
