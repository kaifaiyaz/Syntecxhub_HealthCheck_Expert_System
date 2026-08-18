# 🏋️ FitAI — AI Fitness & Nutrition Assistant

## 📌 Syntecxhub AI Internship — Project 2

**Project:** Rule-Based Expert System  
**Application:** FitAI — AI Fitness & Nutrition Assistant  
**Domain:** Artificial Intelligence / Expert Systems  
**Language:** Python  
**AI Technique:** Rule-Based Reasoning + Forward Chaining  
**GUI:** Tkinter  

---

## 📖 Project Overview

FitAI is a Rule-Based Artificial Intelligence fitness and nutrition assistant developed as part of the **Syntecxhub Artificial Intelligence Internship — Project 2**.

The system accepts user-provided fitness information as facts and applies predefined **IF-THEN rules** to derive conclusions and personalized recommendations.

The project demonstrates the core concepts of a Rule-Based Expert System, including:

- Fact Base
- Rule Base
- IF-THEN Rules
- Forward Chaining
- Multi-Step Inference
- Inference / Reasoning Log
- Explainable AI
- Fitness Calculations
- Nutrition Recommendations
- Workout Planning

The fitness domain is used as a practical application of the required rule-based AI concepts.

---

# 🎯 Project 2 Requirements

The project implements the major components required for a Rule-Based Expert System.

| Requirement | Implementation |
|---|---|
| Rule Engine | `Rule` and `ExpertSystem` classes |
| Fact Base | User fitness information stored as facts |
| Rule Base | Predefined IF-THEN fitness rules |
| User Input | Interactive Tkinter interface |
| Forward Chaining | Repeated rule evaluation |
| Multi-Step Inference | Derived facts can trigger additional rules |
| Inference Log | Fired rules and reasoning are recorded |
| Conclusions | Personalized fitness and nutrition recommendations |
| Explainability | Reasoning path is displayed to the user |

---

# 🧠 Artificial Intelligence Approach

FitAI uses a **Rule-Based Expert System**.

The system starts with facts obtained from the user's profile and checks them against a predefined rule base.

```text
USER INPUT
    ↓
FACT BASE
    ↓
RULE BASE
    ↓
FORWARD CHAINING
    ↓
NEW FACTS / CONCLUSIONS
    ↓
PERSONALIZED RECOMMENDATIONS
    ↓
INFERENCE / REASONING LOG