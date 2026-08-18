# 🩺 HealthCheck — Rule-Based Health Expert System

## 📌 Syntecxhub AI Internship — Project 2

**Project:** Rule-Based Expert System  
**Application:** HealthCheck — Rule-Based Health Expert System  
**Domain:** Artificial Intelligence / Expert Systems  
**Language:** Python  
**AI Technique:** Rule-Based Reasoning + Forward Chaining  
**GUI:** Tkinter

---

## 📖 Project Overview

HealthCheck is a Rule-Based Artificial Intelligence expert system developed as part of the Syntecxhub Artificial Intelligence Internship — Project 2.

The system accepts user-provided symptoms as facts and applies predefined IF-THEN rules to infer conclusions.

The project demonstrates the fundamental concepts of a Rule-Based Expert System, including:

- Fact Base
- Rule Base
- IF-THEN Rules
- Forward Chaining
- Multi-Step Inference
- Inference Log
- Explainable AI
- Graphical User Interface

The system is designed for educational demonstration of Artificial Intelligence reasoning.

---

## 🎯 Project Objectives

The main objectives of this project are:

- Build a small Rule-Based Expert System.
- Maintain a fact base.
- Maintain a knowledge base of IF-THEN rules.
- Accept user-provided symptoms as facts.
- Implement forward chaining.
- Support multi-step inference.
- Generate conclusions from available facts.
- Record inference steps.
- Display the reasoning process.
- Provide an interactive graphical interface.

---

## 🧠 Artificial Intelligence Approach

The system uses a Rule-Based Expert System.

User-provided symptoms are stored as facts. The inference engine compares these facts with predefined rule conditions.

When all conditions of a rule are satisfied, the rule fires and generates a new conclusion.

The system continues evaluating applicable rules until no additional conclusions can be generated.

```text
User Symptoms
      ↓
Fact Base
      ↓
Rule Base
      ↓
Forward Chaining
      ↓
New Facts
      ↓
Further Rule Evaluation
      ↓
Final Conclusions
      ↓
Inference Log
```

---

## 🗃️ Fact Base

The fact base stores symptoms provided by the user.

Examples include:

```text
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
```

These facts act as the starting point for the inference engine.

---

## 📚 Rule Base

The system contains predefined IF-THEN rules.

Example:

```text
IF fever AND cough
THEN respiratory_symptoms
```

Another example:

```text
IF respiratory_symptoms AND body_ache
THEN flu_like_pattern
```

Another rule:

```text
IF flu_like_pattern AND fatigue
THEN possible_viral_infection_pattern
```

The rule base allows the system to derive new facts from existing facts.

---

## 🔄 Forward Chaining

HealthCheck uses forward chaining as its inference method.

The system starts with known facts and repeatedly evaluates the rule base.

When the conditions of a rule are satisfied, its conclusion is added to the fact base.

The process continues until no new facts can be generated.

```text
Known Facts
     ↓
Check Rules
     ↓
Rule Conditions Satisfied
     ↓
Generate Conclusion
     ↓
Add New Fact
     ↓
Check Rules Again
     ↓
No New Facts
     ↓
Final Conclusions
```

---

## 🔗 Multi-Step Inference

The system supports multi-step inference.

For example, if the user enters:

```text
fever
cough
body_ache
fatigue
```

the system can reason through multiple stages:

```text
fever + cough
      ↓
respiratory_symptoms
```

```text
respiratory_symptoms + body_ache
      ↓
flu_like_pattern
```

```text
flu_like_pattern + fatigue
      ↓
possible_viral_infection_pattern
```

This demonstrates chained reasoning using forward chaining.

---

## 🔍 Inference / Reasoning Log

The system records the rules that are triggered during inference.

Example:

```text
RULE FIRED:
cough, fever -> respiratory_symptoms

REASON:
Fever and cough indicate a respiratory symptom pattern.
```

Another example:

```text
RULE FIRED:
body_ache, respiratory_symptoms -> flu_like_pattern

REASON:
Respiratory symptoms combined with body ache indicate a flu-like pattern.
```

The reasoning log makes the decision-making process transparent and demonstrates Explainable AI.

---

## 🩺 Supported Symptom Rules

The current rule base includes several symptom relationships.

### Respiratory Pattern

```text
fever + cough
→ respiratory_symptoms
```

### Flu-Like Pattern

```text
respiratory_symptoms + body_ache
→ flu_like_pattern
```

### Possible Viral Infection Pattern

```text
flu_like_pattern + fatigue
→ possible_viral_infection_pattern
```

### Cold-Like Pattern

```text
sneezing + runny_nose
→ cold_like_pattern
```

### Upper Respiratory Pattern

```text
cold_like_pattern + sore_throat
→ upper_respiratory_pattern
```

### General Illness Pattern

```text
headache + fever
→ general_illness_pattern
```

### Rest Recommendation

```text
general_illness_pattern + fatigue
→ rest_recommended
```

### Digestive Symptom Pattern

```text
stomach_pain + nausea
→ digestive_symptom_pattern
```

### Digestive Illness Pattern

```text
digestive_symptom_pattern + vomiting
→ digestive_illness_pattern
```

### Dehydration Risk

```text
fever + vomiting
→ dehydration_risk
```

### Hydration Priority

```text
dehydration_risk + fatigue
→ hydration_priority
```

---

## 🎨 Graphical User Interface

The application includes an interactive graphical interface developed using Python Tkinter.

The interface provides:

- 🩺 HealthCheck dashboard
- ☑️ Symptom selection
- 🔍 Analyze Symptoms button
- 📋 Inferred conclusions
- 🧠 AI reasoning log
- 🗃️ Final fact base
- 📊 Analysis status
- ⚠️ Educational disclaimer

The interface is designed to make the rule-based reasoning process easy to understand.

---

## 🏗️ Project Architecture

```text
                    USER
                      │
                      ▼
              ┌───────────────┐
              │ health_app.py │
              │   Tkinter GUI │
              └───────┬───────┘
                      │
                      ▼
             ┌─────────────────┐
             │ expert_system.py│
             │   Rule Engine   │
             └────────┬────────┘
                      │
             ┌────────┴────────┐
             ▼                 ▼
        Fact Base          Rule Base
             │                 │
             └────────┬────────┘
                      ▼
              Forward Chaining
                      │
                      ▼
              Multi-Step Inference
                      │
                      ▼
                Conclusions
                      │
                      ▼
              Inference / Reasoning
```

---

## 📁 Project Structure

```text
Syntecxhub_HealthCheck_Expert_System/
│
├── expert_system.py
├── health_app.py
├── README.md
├── requirements.txt
└── .gitignore
```

### File Description

| File | Description |
|---|---|
| `expert_system.py` | Rule engine, fact base, rule base and forward-chaining logic |
| `health_app.py` | Tkinter graphical interface |
| `README.md` | Project documentation |
| `requirements.txt` | Project dependency information |
| `.gitignore` | Files excluded from Git tracking |

---

## 🛠️ Technologies Used

- Python
- Tkinter
- Rule-Based Artificial Intelligence
- Forward Chaining
- Object-Oriented Programming
- Conditional Logic
- Knowledge Representation

---

## ▶️ How to Run

### Step 1 — Open the Project

Open the project folder in Visual Studio Code.

### Step 2 — Open the Terminal

In VS Code:

```text
Terminal → New Terminal
```

### Step 3 — Run the Application

```bash
python health_app.py
```

The HealthCheck graphical application will open.

---

## 🧪 Example Test Case

Use the following symptoms:

```text
Fever
Cough
Body Ache
Fatigue
```

Expected reasoning:

```text
Fever + Cough
      ↓
Respiratory Symptoms
      ↓
Respiratory Symptoms + Body Ache
      ↓
Flu-Like Pattern
      ↓
Flu-Like Pattern + Fatigue
      ↓
Possible Viral Infection Pattern
```

The AI Reasoning tab displays the rules fired during this process.

---

## 🧪 Additional Test Cases

| Test Case | Input Symptoms | Expected Result |
|---|---|---|
| TC-01 | Fever + Cough | Respiratory Symptoms |
| TC-02 | Fever + Cough + Body Ache | Flu-Like Pattern |
| TC-03 | Fever + Cough + Body Ache + Fatigue | Possible Viral Infection Pattern |
| TC-04 | Sneezing + Runny Nose | Cold-Like Pattern |
| TC-05 | Sneezing + Runny Nose + Sore Throat | Upper Respiratory Pattern |
| TC-06 | Headache + Fever | General Illness Pattern |
| TC-07 | Headache + Fever + Fatigue | Rest Recommended |
| TC-08 | Stomach Pain + Nausea | Digestive Symptom Pattern |
| TC-09 | Stomach Pain + Nausea + Vomiting | Digestive Illness Pattern |
| TC-10 | Fever + Vomiting + Fatigue | Hydration Priority |

---

## 🔬 Project 2 AI Demonstration

The project demonstrates the following Artificial Intelligence concepts:

```text
User Symptoms
      ↓
Fact Base
      ↓
Rule Base
      ↓
Forward Chaining
      ↓
New Facts
      ↓
Further Rule Evaluation
      ↓
Final Conclusions
      ↓
Inference Log
```

---

## 📸 Project Screenshots

### HealthCheck Interface

The main interface allows users to select symptoms and start the AI analysis.

![HealthCheck Interface](screenshots/healthcheck-main.png)

### AI Analysis

The system processes the selected symptoms using forward chaining and displays the inferred conclusions.

![AI Analysis](screenshots/ai-analysis.png)

### AI Reasoning

The AI Reasoning tab displays the rules fired during the inference process and demonstrates explainable reasoning.

![AI Reasoning](screenshots/ai-reasoning.png)

### Fact Base

The Fact Base tab displays the initial symptoms and facts generated during inference.

![Fact Base](screenshots/fact-base.png)

### HealthCheck Interface

The application provides an interactive interface for selecting symptoms and analyzing them using the rule-based expert system.

### AI Analysis

The system applies forward chaining to the selected symptoms and generates rule-based conclusions.

### AI Reasoning

The inference log displays the rules fired and the reasoning behind each generated conclusion.

### Fact Base

The Fact Base displays the facts provided by the user and the facts inferred by the expert system.

---

## 🏢 Internship Project

This project was developed as part of the **Artificial Intelligence Internship at Syntecxhub**.

**Project:** Rule-Based Expert System  
**Application:** HealthCheck  
**Domain:** Artificial Intelligence / Expert Systems  
**Technology:** Python, Tkinter, Rule-Based AI, Forward Chaining  
**Project Number:** Project 2

---

## 🔗 GitHub Repository

**Repository:**  
https://github.com/kaifaiyaz/Syntecxhub_HealthCheck_Expert_System

---

## ⚠️ Disclaimer

This project is developed for educational and demonstration purposes only.

The conclusions generated by this system are simplified rule-based outputs and should not be considered medical diagnosis, treatment, or professional medical advice.

Users should consult qualified healthcare professionals for actual medical concerns.

---

## 🚀 Future Improvements

Possible future improvements include:

- More symptom rules
- Larger knowledge base
- Additional inference rules
- Improved reasoning visualization
- Natural-language symptom input
- Database integration
- User history
- Rule management interface
- Web-based interface
- Mobile application

---

## 👨‍💻 Project Information

**Project:** Rule-Based Expert System

**Application:** HealthCheck — Rule-Based Health Expert System

**Internship:** Syntecxhub Artificial Intelligence Internship

**Project Number:** Project 2

**Domain:** Artificial Intelligence / Expert Systems

**Development Language:** Python

**GUI:** Tkinter

**Inference Method:** Forward Chaining

**Developer:** Saikh Kaif Aiyaz

---

## 📌 Conclusion

HealthCheck demonstrates how a Rule-Based Artificial Intelligence system can process user-provided symptoms and derive conclusions using predefined IF-THEN rules.

By combining a fact base, rule base, forward chaining, multi-step inference and an inference log, the project demonstrates the fundamental concepts of a Rule-Based Expert System.

The graphical interface provides an interactive way to observe the facts, conclusions and reasoning process generated by the system.

---

⭐ Developed as part of the **Syntecxhub Artificial Intelligence Internship — Project 2**.