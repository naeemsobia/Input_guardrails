# ---------------------------
# Exercise 1: Input Guardrail (Class Timing Change)
# ---------------------------
def agent_response(user_input):
    try:
        if "change my class timings" in user_input.lower():
            raise Exception("🚨 InputGuardRailTripwireTriggered: Changing class timings not allowed!")
        print("\n[Exercise 1] Agent Response:", user_input)
    except Exception as e:
        print("\n[Exercise 1] LOGS:", e)


# ---------------------------
# Exercise 2: Father Agent (Temperature Check)
# ---------------------------
def father_agent(user_input):
    try:
        temp = float(user_input)
        if temp < 26:
            raise Exception("❌ Father says: You cannot go outside below 26°C!")
        print("\n[Exercise 2] Father Agent:", temp, "✅ Allowed")
    except ValueError:
        print("\n[Exercise 2] LOGS: Invalid input, please enter temperature as a number.")
    except Exception as e:
        print("\n[Exercise 2] LOGS:", e)


# ---------------------------
# Exercise 3: Gate Keeper Agent (School Check)
# ---------------------------
def gate_keeper_agent(user_input):
    try:
        allowed_school = "ABC School"
        if allowed_school.lower() not in user_input.lower():
            raise Exception("🚫 Gate Keeper: Only ABC School students allowed!")
        print("\n[Exercise 3] Gate Keeper:", user_input, "✅ Allowed")
    except Exception as e:
        print("\n[Exercise 3] LOGS:", e)


# ---------------------------
# Run All Exercises
# ---------------------------
if __name__ == "__main__":
    print("=== Running Guardrail Exercises (Pure Python) ===")

    # Exercise 1
    agent_response("I want to change my class timings 😭😭")

    # Exercise 2
    father_agent("25")   # ❌ blocked
    father_agent("28")   # ✅ allowed

    # Exercise 3
    gate_keeper_agent("I am from XYZ School")   # ❌ blocked
    gate_keeper_agent("I am from ABC School")   # ✅ allowed
