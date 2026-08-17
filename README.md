# 🏋️ FitAI - AI Fitness & Nutrition Assistant

## 📌 Project Overview

FitAI is a rule-based Artificial Intelligence fitness and nutrition assistant developed as part of the Syntechxhub Artificial Intelligence Internship.

The system analyzes a user's personal fitness profile and applies predefined rules and calculations to generate personalized fitness recommendations.

The application combines a Python-based rule engine with a graphical user interface to provide an interactive fitness analysis experience.

---

## 🎯 Project Objectives

- Build a practical rule-based Artificial Intelligence system.
- Implement forward chaining for inference and reasoning.
- Analyze user fitness information.
- Calculate BMI, BMR and TDEE.
- Estimate daily calorie requirements.
- Calculate protein and macronutrient targets.
- Generate goal-based nutrition recommendations.
- Generate personalized workout plans.
- Provide a fitness profile score.
- Display explainable AI reasoning.
- Provide an interactive graphical interface.

---

## 🤖 Artificial Intelligence Approach

The project uses a **Rule-Based Expert System**.

The system stores user information as facts and applies predefined IF-THEN rules to derive conclusions and recommendations.

### Example

```text
IF goal = muscle_gain
AND experience = intermediate
THEN recommend structured muscle-building plan
```

Another example:

```text
IF goal = muscle_gain
AND gym = true
THEN recommend resistance training
```

The system uses **forward chaining**, meaning it starts with available facts and repeatedly applies applicable rules until no additional conclusions can be generated.

---

## 🧠 Core AI Features

### 1. Fact Base

The system stores user-related facts such as:

- Fitness goal
- Experience level
- Activity level
- Training environment
- Training frequency

### 2. Rule Base

The system contains IF-THEN rules that connect user facts to recommendations.

### 3. Forward Chaining

The inference engine checks the available facts against the rule conditions and derives new conclusions.

### 4. Inference Log

The system records which rules were triggered and explains why each conclusion was generated.

This makes the system more explainable and easier to understand.

---

## 📊 Fitness Analysis

The application calculates:

### BMI

Body Mass Index is calculated using:

```text
BMI = Weight / Height²
```

where height is converted into metres.

The system also provides a BMI category.

### BMR

The application estimates Basal Metabolic Rate based on:

- Age
- Gender
- Height
- Weight

### TDEE

Total Daily Energy Expenditure is estimated using:

```text
TDEE = BMR × Activity Factor
```

### Calorie Target

The system adjusts estimated maintenance calories according to the selected fitness goal:

- Muscle Gain
- Weight Loss
- Maintenance

---

## 🥗 Nutrition Analysis

The application provides estimated daily nutrition targets including:

- Calories
- Protein
- Carbohydrates
- Fat

It also generates food recommendations based on the selected fitness goal.

### Example Goals

```text
Muscle Gain
     ↓
Moderate Calorie Surplus
     ↓
Higher Protein Requirement
     ↓
Muscle-Building Food Recommendations
```

```text
Weight Loss
     ↓
Moderate Calorie Deficit
     ↓
Protein-Focused Nutrition
     ↓
Weight-Loss Food Recommendations
```

---

## 🏋️ Personalized Workout Planner

The workout planner generates recommendations based on:

- Fitness goal
- Experience level
- Training environment
- Training days per week

The system supports:

- Gym workouts
- Home workouts
- Beginner training
- Intermediate training
- Different fitness goals

The workout recommendations are generated dynamically from the user's selected profile.

---

## 🏆 Fitness Profile Score

FitAI calculates an educational fitness profile score out of 100.

The score considers multiple factors:

- BMI
- Activity level
- Training consistency
- Protein adequacy
- Goal alignment

### Example

```text
Fitness Score: 63/100
Profile Level: Developing
```

A more consistent profile can receive a higher score.

> **Note:** The fitness score is a project metric used to demonstrate rule-based decision logic. It is not a medical or clinical health score.

---

## 🎨 Graphical User Interface

The project includes a graphical interface built with Python Tkinter.

The interface provides:

- Personal profile input
- Fitness dashboard
- Color-coded metric cards
- Fitness score visualization
- Weekly activity visualization
- Achievement badges
- Nutrition results
- Workout plan
- Food guide
- AI reasoning log

### Main Dashboard

```text
FITAI
AI FITNESS & NUTRITION ASSISTANT

Personal Profile
        ↓
Fitness Analysis
        ↓
Nutrition + Workout + Food Guide
        ↓
Fitness Score + AI Reasoning
```

---

## 🧩 Project Architecture

```text
                 USER
                   │
                   ▼
          ┌─────────────────┐
          │  fitness_app.py │
          │   Graphical UI  │
          └────────┬────────┘
                   │
                   ▼
          ┌─────────────────┐
          │ expert_system.py│
          │  AI Rule Engine │
          └────────┬────────┘
                   │
          ┌────────┴─────────┐
          ▼                  ▼
   Calculations          Rule Base
          │                  │
          └────────┬─────────┘
                   ▼
        Personalized Results
```

---

## 📁 Project Structure

```text
Syntechxhub_Rule_Based_Expert_System/
│
├── expert_system.py
├── fitness_app.py
├── README.md
├── requirements.txt
│
└── __pycache__/
```

### File Description

| File | Description |
|------|-------------|
| `expert_system.py` | Core rule engine, calculations and inference logic |
| `fitness_app.py` | Graphical user interface |
| `README.md` | Project documentation |
| `requirements.txt` | Project dependency information |
| `__pycache__` | Automatically generated Python cache files |

---

## 🛠️ Technologies Used

- Python
- Tkinter
- Rule-Based Artificial Intelligence
- Forward Chaining
- Object-Oriented Programming
- Conditional Logic
- Mathematical Calculations

---

## ▶️ How to Run the Project

### Step 1 — Open the project

Open the project folder in Visual Studio Code.

### Step 2 — Open the terminal

In VS Code:

```text
Terminal → New Terminal
```

### Step 3 — Run the application

```bash
python fitness_app.py
```

The FitAI graphical application will open.

---

## 🧪 Example User Profile

A sample profile can be entered as:

```text
Age             : 22
Gender          : Male
Height          : 178 cm
Weight          : 66 kg
Activity        : Active
Goal            : Muscle Gain
Experience      : Intermediate
Environment     : Gym
Training Days   : 6 days/week
```

The system then generates:

- BMI
- BMR
- TDEE
- Calorie target
- Protein target
- Macronutrients
- Fitness score
- Workout recommendations
- Food recommendations
- AI reasoning

---

## 🔍 Explainable AI

One of the important features of the project is its reasoning log.

Instead of only showing a recommendation, the system records the rules that were triggered.

Example:

```text
RULE FIRED:
gym, muscle_gain -> resistance_training

REASON:
Muscle gain combined with gym access suggests resistance training.
```

This makes the decision-making process transparent and demonstrates the concept of **Explainable AI**.

---

## ⚠️ Disclaimer

This project is developed for educational and demonstration purposes.

The calculations and recommendations are general estimates and should not be considered medical diagnosis, medical treatment, or professional medical/nutritional advice.

Users should consult qualified professionals for personalized health, dietary or exercise guidance where appropriate.

---

## 👨‍💻 Project Information

**Project:** FitAI - AI Fitness & Nutrition Assistant

**Domain:** Artificial Intelligence / Expert Systems

**Development Language:** Python

**Internship:** Syntechxhub Artificial Intelligence Internship

**Architecture:** Rule-Based Expert System with Forward Chaining

---

## 🚀 Future Improvements

Possible future improvements include:

- User account and profile storage
- Workout history
- Progress tracking
- Weight tracking
- Interactive charts
- Database integration
- Mobile application
- Cloud deployment
- More advanced recommendation rules
- AI-based natural language interaction
- Personalized progress reports

---

## 📌 Conclusion

FitAI demonstrates how a rule-based Artificial Intelligence system can be applied to a practical fitness and nutrition use case.

By combining a knowledge base, IF-THEN rules, forward chaining, mathematical calculations and a graphical interface, the project provides an interactive and explainable fitness recommendation system.

The project demonstrates fundamental Artificial Intelligence concepts while providing a practical and user-friendly application.