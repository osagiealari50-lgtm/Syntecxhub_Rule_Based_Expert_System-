
# SYNTECXHUB PROJECT 2
# RULE-BASED EXPERT SYSTEM

# 1. FACT BASE
facts = set()

# 2. RULE BASE
# Each rule contains conditions and a conclusion.

rules = [
    {
        "conditions": ["fever", "cough"],
        "conclusion": "respiratory_symptoms",
        "explanation": "Fever and cough indicate a respiratory symptom pattern."
    },
    {
        "conditions": ["cough", "sore_throat"],
        "conclusion": "throat_and_cough_pattern",
        "explanation": "Cough and sore throat indicate a throat-related symptom pattern."
    },
    {
        "conditions": ["respiratory_symptoms", "headache"],
        "conclusion": "medical_assessment_recommended",
        "explanation": "Multiple symptoms are present; professional medical assessment is recommended."
    },
    {
        "conditions": ["throat_and_cough_pattern", "fever"],
        "conclusion": "medical_assessment_recommended",
        "explanation": "The combination of symptoms warrants professional assessment."
    }
]

# 3. FORWARD CHAINING ENGINE

def forward_chaining(facts, rules):

    inference_log = []
    fired_rules = set()

    new_fact_found = True

    while new_fact_found:

        new_fact_found = False

        for index, rule in enumerate(rules):

            conditions = set(rule["conditions"])
            conclusion = rule["conclusion"]

            # Check whether all conditions are satisfied
            if conditions.issubset(facts):

                # Avoid firing the same rule repeatedly
                if index not in fired_rules:

                    fired_rules.add(index)

                    if conclusion not in facts:

                        facts.add(conclusion)
                        new_fact_found = True

                        inference_log.append(
                            f"Rule {index + 1} activated: "
                            f"{rule['explanation']}"
                        )

                        inference_log.append(
                            f"New fact inferred: {conclusion}"
                        )

    return facts, inference_log


# 4. USER INPUT

def main():

    print("====================================")
    print("   RULE-BASED EXPERT SYSTEM")
    print("====================================")

    print("\nEnter your symptoms separated by commas.")

    print("Example: fever, cough, headache")

    user_input = input("\nEnter symptoms: ")

    # Convert input into lowercase facts
    facts.update(
        symptom.strip().lower()
        for symptom in user_input.split(",")
        if symptom.strip()
    )

     # Save the original facts entered by the user
    initial_facts = facts.copy()

    print("\nInitial Facts:")
    for fact in sorted(facts):
        print("-", fact)

    # Run inference engine
    final_facts, log = forward_chaining(facts, rules)

    # 5. DISPLAY CONCLUSIONS

    print("\n====================================")
    print("          CONCLUSIONS")
    print("====================================")

    conclusions = final_facts - initial_facts- {
        "fever",
        "cough",
        "headache",
        "sore_throat"
    }

    if conclusions:
        for conclusion in sorted(conclusions):
            print("-", conclusion.replace("_", " ").title())
    else:
        print("No conclusion could be inferred from the supplied facts.")

    # 6. DISPLAY INFERENCE LOG

    print("\n====================================")
    print("          INFERENCE LOG")
    print("====================================")

    if log:
        for step, message in enumerate(log, start=1):
            print(f"Step {step}: {message}")
    else:
        print("No rules were activated.")

    print("\nNote: This is an educational demonstration,")
    print("not a medical diagnosis.")

    print("\nSystem execution completed.")


# Run the program
if __name__ == "__main__":
    main()
