class Rule:
    def __init__(self, conditions, conclusion, description):
        self.conditions = set(conditions)
        self.conclusion = conclusion
        self.description = description


class ExpertSystem:
    def __init__(self):
        self.facts = set()
        self.inference_log = []

        self.rules = [
            Rule(
                ["fever", "cough"],
                "respiratory_symptoms",
                "Fever and cough indicate a respiratory symptom pattern."
            ),

            Rule(
                ["respiratory_symptoms", "body_ache"],
                "flu_like_pattern",
                "Respiratory symptoms combined with body ache indicate a flu-like pattern."
            ),

            Rule(
                ["flu_like_pattern", "fatigue"],
                "possible_viral_infection_pattern",
                "A flu-like pattern combined with fatigue indicates a possible viral infection pattern."
            ),

            Rule(
                ["sneezing", "runny_nose"],
                "cold_like_pattern",
                "Sneezing combined with a runny nose indicates a cold-like pattern."
            ),

            Rule(
                ["cold_like_pattern", "sore_throat"],
                "upper_respiratory_pattern",
                "A cold-like pattern combined with sore throat indicates an upper respiratory pattern."
            ),

            Rule(
                ["headache", "fever"],
                "general_illness_pattern",
                "Headache combined with fever indicates a general illness pattern."
            ),

            Rule(
                ["general_illness_pattern", "fatigue"],
                "rest_recommended",
                "General illness symptoms combined with fatigue suggest that rest may be appropriate."
            ),

            Rule(
                ["stomach_pain", "nausea"],
                "digestive_symptom_pattern",
                "Stomach pain combined with nausea indicates a digestive symptom pattern."
            ),

            Rule(
                ["digestive_symptom_pattern", "vomiting"],
                "digestive_illness_pattern",
                "Digestive symptoms combined with vomiting indicate a digestive illness pattern."
            ),

            Rule(
                ["fever", "vomiting"],
                "dehydration_risk",
                "Fever combined with vomiting may increase the risk of dehydration."
            ),

            Rule(
                ["dehydration_risk", "fatigue"],
                "hydration_priority",
                "Possible dehydration combined with fatigue suggests that hydration should be prioritized."
            )
        ]

    def add_fact(self, fact):
        fact = fact.lower().strip()
        fact = fact.replace(" ", "_")
        self.facts.add(fact)

    def forward_chain(self):
        changed = True

        while changed:
            changed = False

            for rule in self.rules:
                if rule.conditions.issubset(self.facts):
                    if rule.conclusion not in self.facts:
                        self.facts.add(rule.conclusion)

                        self.inference_log.append(
                            f"RULE FIRED: "
                            f"{', '.join(sorted(rule.conditions))} "
                            f"-> {rule.conclusion}"
                        )

                        self.inference_log.append(
                            f"REASON: {rule.description}"
                        )

                        changed = True

    def display_results(self):
        print("\n" + "=" * 65)
        print("              FINAL FACT BASE")
        print("=" * 65)

        for fact in sorted(self.facts):
            print("•", fact.replace("_", " ").title())

        print("\n" + "=" * 65)
        print("             AI INFERENCE / REASONING LOG")
        print("=" * 65)

        if not self.inference_log:
            print("No rules were triggered.")
        else:
            for i, step in enumerate(self.inference_log, start=1):
                print(f"{i}. {step}")


def main():
    print("=" * 65)
    print("        HEALTHCHECK - RULE-BASED EXPERT SYSTEM")
    print("=" * 65)

    print("\nEducational Artificial Intelligence Project")
    print("This system demonstrates rule-based reasoning")
    print("and forward chaining using user-provided symptoms.")

    print("\nIMPORTANT:")
    print("This project is for educational demonstration only.")
    print("It does not provide medical diagnosis or treatment.")

    print("\n" + "-" * 65)
    print("AVAILABLE SYMPTOMS")
    print("-" * 65)

    print("""
fever
cough
body_ache
fatigue
sneezing
runny_nose
sore_throat
headache
stomach_pain
nausea
vomiting
""")

    print("Enter symptoms one by one.")
    print("Type 'done' when you have finished.\n")

    system = ExpertSystem()

    while True:
        symptom = input("Enter symptom: ").lower().strip()

        if symptom == "done":
            break

        if symptom == "":
            print("Please enter a valid symptom.")
            continue

        system.add_fact(symptom)
        print(f"Added fact: {symptom.replace('_', ' ')}")

    system.forward_chain()
    system.display_results()

    print("\n" + "=" * 65)
    print("                 END OF EXPERT SYSTEM")
    print("=" * 65)


if __name__ == "__main__":
    main()