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
            Rule(["muscle_gain", "intermediate"], "muscle_building_plan",
                 "Muscle gain with intermediate experience suggests a structured muscle-building plan."),
            Rule(["muscle_gain", "beginner"], "beginner_muscle_plan",
                 "Muscle gain with beginner experience suggests a beginner-friendly resistance training plan."),
            Rule(["weight_loss", "active"], "calorie_deficit_plan",
                 "Weight loss with an active lifestyle suggests a controlled calorie deficit."),
            Rule(["weight_loss", "beginner"], "beginner_fat_loss_plan",
                 "Weight loss with beginner experience suggests a gradual fat-loss approach."),
            Rule(["maintenance", "active"], "maintenance_calorie_plan",
                 "An active person choosing maintenance should aim to maintain approximately their energy balance."),
            Rule(["muscle_gain"], "high_protein_recommendation",
                 "Muscle gain requires adequate daily protein to support muscle growth and recovery."),
            Rule(["weight_loss"], "protein_preservation_recommendation",
                 "Adequate protein during weight loss can help support muscle retention."),
            Rule(["muscle_gain", "gym"], "resistance_training",
                 "Muscle gain combined with gym access suggests resistance training."),
            Rule(["weight_loss", "gym"], "strength_and_cardio",
                 "Weight loss with gym access suggests combining resistance training with cardiovascular activity."),
            Rule(["home_workout", "beginner"], "bodyweight_training",
                 "Home training with beginner experience suggests starting with bodyweight exercises."),
            Rule(["very_active"], "higher_calorie_requirement",
                 "A very active lifestyle generally requires more daily energy."),
            Rule(["sedentary"], "activity_improvement",
                 "A sedentary lifestyle suggests gradually increasing daily physical activity."),
            Rule(["muscle_gain", "six_days_training"], "recovery_priority",
                 "Training six days per week makes recovery, sleep, and rest management especially important."),
            Rule(["weight_loss", "six_days_training"], "recovery_and_fat_loss_balance",
                 "Frequent training during weight loss requires balancing exercise, nutrition, and recovery."),
        ]

    def add_fact(self, fact):
        self.facts.add(fact.lower().strip().replace(" ", "_"))

    def forward_chain(self):
        changed = True
        while changed:
            changed = False
            for rule in self.rules:
                if rule.conditions.issubset(self.facts) and rule.conclusion not in self.facts:
                    self.facts.add(rule.conclusion)
                    self.inference_log.append(
                        f"RULE FIRED: {', '.join(sorted(rule.conditions))} -> {rule.conclusion}"
                    )
                    self.inference_log.append(f"REASON: {rule.description}")
                    changed = True


# ============================================================
# FITNESS CALCULATIONS
# ============================================================

def calculate_bmi(weight, height):
    height_m = height / 100
    return weight / (height_m ** 2)


def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal Weight"
    elif bmi < 30:
        return "Overweight"
    return "Obesity"


def calculate_bmr(age, gender, weight, height):
    if gender == "male":
        return 10 * weight + 6.25 * height - 5 * age + 5
    return 10 * weight + 6.25 * height - 5 * age - 161


def calculate_tdee(bmr, activity_level):
    multipliers = {
        "sedentary": 1.20,
        "light": 1.375,
        "moderate": 1.55,
        "active": 1.725,
        "very_active": 1.90
    }
    return bmr * multipliers.get(activity_level, 1.20)


def calculate_goal_calories(tdee, goal):
    if goal == "muscle_gain":
        return tdee + 250
    if goal == "weight_loss":
        return max(tdee - 400, 1200)
    return tdee


def calculate_protein(weight, goal):
    rates = {
        "muscle_gain": 1.8,
        "weight_loss": 2.0,
        "maintenance": 1.6
    }
    return weight * rates[goal]


def calculate_macros(calorie_target, protein):
    fat_calories = calorie_target * 0.25
    fat = fat_calories / 9
    protein_calories = protein * 4
    remaining_calories = calorie_target - protein_calories - fat_calories
    carbohydrates = max(remaining_calories / 4, 0)
    return protein, carbohydrates, fat


# ============================================================
# WORKOUT GENERATOR
# ============================================================

def get_workout_plan(goal, experience, environment, training_days):
    gym_plans = {
        3: [
            ("DAY 1 - FULL BODY", [
                ("Squat", "3 x 8-10"), ("Bench Press", "3 x 8-10"),
                ("Lat Pulldown", "3 x 10-12"), ("Dumbbell Shoulder Press", "3 x 10"),
                ("Dumbbell Curl", "2 x 12"), ("Triceps Pushdown", "2 x 12")
            ]),
            ("DAY 2 - FULL BODY", [
                ("Romanian Deadlift", "3 x 8-10"), ("Incline Dumbbell Press", "3 x 10"),
                ("Seated Cable Row", "3 x 10-12"), ("Leg Press", "3 x 10"),
                ("Lateral Raise", "3 x 12-15"), ("Plank", "3 x 30-45 sec")
            ]),
            ("DAY 3 - FULL BODY", [
                ("Leg Press", "3 x 10"), ("Dumbbell Bench Press", "3 x 10"),
                ("Lat Pulldown", "3 x 10"), ("Leg Curl", "3 x 12"),
                ("Hammer Curl", "2 x 12"), ("Overhead Triceps Extension", "2 x 12")
            ])
        ],
        4: [
            ("DAY 1 - UPPER BODY", [
                ("Bench Press", "3 x 8-10"), ("Lat Pulldown", "3 x 10"),
                ("Incline Dumbbell Press", "3 x 10"), ("Seated Cable Row", "3 x 10"),
                ("Dumbbell Curl", "3 x 12"), ("Triceps Pushdown", "3 x 12")
            ]),
            ("DAY 2 - LOWER BODY", [
                ("Squat", "3 x 8-10"), ("Romanian Deadlift", "3 x 10"),
                ("Leg Press", "3 x 10"), ("Leg Curl", "3 x 12"),
                ("Calf Raise", "3 x 15"), ("Plank", "3 x 30-45 sec")
            ]),
            ("DAY 3 - UPPER BODY", [
                ("Incline Bench Press", "3 x 8-10"), ("Barbell Row", "3 x 8-10"),
                ("Cable Crossover", "3 x 12"), ("Lat Pulldown", "3 x 10"),
                ("Hammer Curl", "3 x 12"), ("Overhead Triceps Extension", "3 x 12")
            ]),
            ("DAY 4 - LOWER BODY", [
                ("Leg Press", "3 x 10"), ("Lunges", "3 x 10 each leg"),
                ("Leg Extension", "3 x 12"), ("Leg Curl", "3 x 12"),
                ("Calf Raise", "3 x 15"), ("Hanging Knee Raise", "3 x 12")
            ])
        ],
        5: [
            ("DAY 1 - CHEST + TRICEPS", [
                ("Bench Press", "4 x 8-10"), ("Incline Dumbbell Press", "3 x 10"),
                ("Cable Crossover", "3 x 12"), ("Triceps Pushdown", "3 x 12"),
                ("Overhead Triceps Extension", "3 x 12")
            ]),
            ("DAY 2 - BACK + BICEPS", [
                ("Lat Pulldown", "4 x 10"), ("Barbell Row", "3 x 8-10"),
                ("Seated Cable Row", "3 x 10"), ("Dumbbell Curl", "3 x 12"),
                ("Hammer Curl", "3 x 12")
            ]),
            ("DAY 3 - LEGS", [
                ("Squat", "4 x 8-10"), ("Leg Press", "3 x 10"),
                ("Romanian Deadlift", "3 x 10"), ("Leg Curl", "3 x 12"),
                ("Calf Raise", "4 x 15")
            ]),
            ("DAY 4 - SHOULDERS + ABS", [
                ("Overhead Press", "3 x 8-10"), ("Lateral Raise", "4 x 12-15"),
                ("Rear Delt Fly", "3 x 12"), ("Shrugs", "3 x 12"),
                ("Plank", "3 x 45 sec"), ("Hanging Knee Raise", "3 x 12")
            ]),
            ("DAY 5 - UPPER BODY", [
                ("Incline Bench Press", "3 x 10"), ("Pull-Ups / Lat Pulldown", "3 x 8-10"),
                ("Dumbbell Row", "3 x 10"), ("Cable Fly", "3 x 12"),
                ("Hammer Curl", "3 x 12"), ("Triceps Pushdown", "3 x 12")
            ])
        ],
        6: [
            ("MONDAY - CHEST + TRICEPS", [
                ("Barbell Bench Press", "4 x 8"), ("Incline Dumbbell Press", "3 x 10"),
                ("Cable Crossover", "3 x 12"), ("Dumbbell Pullover", "3 x 12"),
                ("Triceps Pushdown", "3 x 12"), ("Overhead Triceps Extension", "3 x 12")
            ]),
            ("TUESDAY - BACK + BICEPS", [
                ("Lat Pulldown", "4 x 10"), ("Barbell Row", "3 x 8"),
                ("Seated Cable Row", "3 x 10"), ("Face Pull", "3 x 12"),
                ("Dumbbell Curl", "3 x 12"), ("Hammer Curl", "3 x 12")
            ]),
            ("WEDNESDAY - SHOULDERS + LEGS", [
                ("Overhead Press", "3 x 8-10"), ("Lateral Raise", "3 x 12-15"),
                ("Squat", "4 x 8"), ("Leg Press", "3 x 10"),
                ("Leg Curl", "3 x 12"), ("Calf Raise", "3 x 15")
            ]),
            ("THURSDAY - CHEST + TRICEPS", [
                ("Incline Bench Press", "4 x 8-10"), ("Dumbbell Bench Press", "3 x 10"),
                ("Pec Deck", "3 x 12"), ("Cable Crossover", "3 x 12"),
                ("Skull Crushers", "3 x 10"), ("Triceps Pushdown", "3 x 12")
            ]),
            ("FRIDAY - BACK + BICEPS", [
                ("Pull-Ups / Lat Pulldown", "4 x 8-10"), ("Dumbbell Row", "3 x 10"),
                ("Seated Cable Row", "3 x 10"), ("Straight Arm Pulldown", "3 x 12"),
                ("Barbell Curl", "3 x 10"), ("Hammer Curl", "3 x 12")
            ]),
            ("SATURDAY - SHOULDERS + LEGS", [
                ("Dumbbell Shoulder Press", "3 x 10"), ("Lateral Raise", "4 x 12-15"),
                ("Rear Delt Fly", "3 x 12"), ("Leg Press", "4 x 10"),
                ("Romanian Deadlift", "3 x 10"), ("Leg Extension", "3 x 12"),
                ("Calf Raise", "3 x 15")
            ])
        ],
        7: [
            ("DAY 1 - CHEST + TRICEPS", [
                ("Bench Press", "4 x 8"), ("Incline Dumbbell Press", "3 x 10"),
                ("Cable Crossover", "3 x 12"), ("Triceps Pushdown", "3 x 12")
            ]),
            ("DAY 2 - BACK + BICEPS", [
                ("Lat Pulldown", "4 x 10"), ("Barbell Row", "3 x 8"),
                ("Seated Cable Row", "3 x 10"), ("Dumbbell Curl", "3 x 12")
            ]),
            ("DAY 3 - LEGS", [
                ("Squat", "4 x 8"), ("Leg Press", "3 x 10"),
                ("Leg Curl", "3 x 12"), ("Calf Raise", "3 x 15")
            ]),
            ("DAY 4 - SHOULDERS", [
                ("Overhead Press", "3 x 8-10"), ("Lateral Raise", "4 x 12"),
                ("Rear Delt Fly", "3 x 12"), ("Shrugs", "3 x 12")
            ]),
            ("DAY 5 - CHEST + BACK", [
                ("Incline Press", "3 x 10"), ("Cable Fly", "3 x 12"),
                ("Lat Pulldown", "3 x 10"), ("Seated Row", "3 x 10")
            ]),
            ("DAY 6 - ARMS + ABS", [
                ("Dumbbell Curl", "3 x 12"), ("Hammer Curl", "3 x 12"),
                ("Triceps Pushdown", "3 x 12"), ("Overhead Extension", "3 x 12"),
                ("Plank", "3 x 45 sec"), ("Hanging Knee Raise", "3 x 12")
            ]),
            ("DAY 7 - ACTIVE RECOVERY", [
                ("Walking", "20-30 min"), ("Light Mobility", "10-15 min"),
                ("Stretching", "10 min")
            ])
        ]
    }

    home_plans = {
        3: [
            ("DAY 1 - FULL BODY", [
                ("Bodyweight Squat", "3 x 15"), ("Push-Ups", "3 x 10-15"),
                ("Backpack Row", "3 x 12"), ("Glute Bridge", "3 x 15"),
                ("Plank", "3 x 30-45 sec")
            ]),
            ("DAY 2 - FULL BODY", [
                ("Reverse Lunges", "3 x 10 each leg"), ("Push-Ups", "3 x 10-15"),
                ("Backpack Row", "3 x 12"), ("Glute Bridge", "3 x 15"),
                ("Mountain Climbers", "3 x 20")
            ]),
            ("DAY 3 - FULL BODY", [
                ("Bodyweight Squat", "3 x 15"), ("Incline Push-Ups", "3 x 12"),
                ("Backpack Row", "3 x 12"), ("Lunges", "3 x 10 each leg"),
                ("Plank", "3 x 45 sec")
            ])
        ],
        4: [
            ("DAY 1 - UPPER BODY", [
                ("Push-Ups", "4 x 10-15"), ("Backpack Row", "4 x 12"),
                ("Pike Push-Ups", "3 x 8-12"), ("Backpack Curl", "3 x 12"),
                ("Chair Triceps Extension", "3 x 10")
            ]),
            ("DAY 2 - LOWER BODY", [
                ("Bodyweight Squat", "4 x 15"), ("Reverse Lunges", "3 x 10 each leg"),
                ("Glute Bridge", "3 x 15"), ("Calf Raise", "4 x 15"),
                ("Plank", "3 x 45 sec")
            ]),
            ("DAY 3 - UPPER BODY", [
                ("Incline Push-Ups", "4 x 12"), ("Backpack Row", "4 x 12"),
                ("Pike Push-Ups", "3 x 10"), ("Backpack Curl", "3 x 12"),
                ("Chair Triceps Extension", "3 x 10")
            ]),
            ("DAY 4 - LOWER BODY", [
                ("Squat", "4 x 15"), ("Walking Lunges", "3 x 12 each leg"),
                ("Single-Leg Glute Bridge", "3 x 10"), ("Calf Raise", "4 x 15"),
                ("Mountain Climbers", "3 x 20")
            ])
        ]
    }

    if environment == "home_workout":
        return home_plans.get(training_days, home_plans[4])
    return gym_plans.get(training_days, gym_plans[3])


def display_workout_plan(goal, experience, environment, training_days):
    workout_plan = get_workout_plan(goal, experience, environment, training_days)

    print("\n" + "=" * 60)
    print("             PERSONALIZED WORKOUT PLAN")
    print("=" * 60)
    print(f"Goal         : {goal.replace('_', ' ').title()}")
    print(f"Experience   : {experience.title()}")
    print(f"Environment  : {environment.replace('_', ' ').title()}")
    print(f"Training Days: {training_days} days/week")
    print("-" * 60)

    for day_name, exercises in workout_plan:
        print("\n" + day_name)
        print("-" * 40)
        for exercise, sets_reps in exercises:
            print(f"• {exercise:<30} {sets_reps}")

    print("\n" + "-" * 60)
    print("RECOVERY GUIDANCE")
    print("-" * 60)

    if training_days >= 6:
        print("• Prioritize adequate recovery and sleep.")
        print("• Avoid treating every session as maximum effort.")
        print("• Include lighter activity when needed.")
    elif training_days >= 4:
        print("• Allow recovery between demanding sessions.")
        print("• Focus on consistent training and progression.")
    else:
        print("• Focus on full-body movements and consistency.")
        print("• Allow recovery days between sessions.")

    print("\nNote: Exercise selection and training volume should be adjusted to individual ability.")


# ============================================================
# FOOD RECOMMENDATION ENGINE
# ============================================================

def get_food_recommendations(goal):
    food_database = {
        "muscle_gain": {
            "protein": ["Eggs", "Chicken", "Fish", "Milk", "Curd / Greek Yogurt", "Paneer", "Dal and Legumes"],
            "carbohydrates": ["Rice", "Roti", "Oats", "Banana", "Sweet Potato", "Potatoes", "Whole Grains"],
            "healthy_fats": ["Peanuts", "Peanut Butter", "Almonds", "Cashews", "Seeds"],
            "meal_structure": [
                "Breakfast: Oats + Milk + Banana + Eggs",
                "Lunch: Rice/Roti + Chicken/Fish + Vegetables",
                "Pre-Workout: Banana + Oats or Light Carb Meal",
                "Post-Workout: Protein-rich meal + Carbohydrates",
                "Dinner: Rice/Roti + Protein Source + Vegetables"
            ]
        },
        "weight_loss": {
            "protein": ["Eggs", "Chicken", "Fish", "Dal", "Low-fat Curd", "Paneer in controlled portions", "Legumes"],
            "carbohydrates": ["Oats", "Roti", "Brown Rice", "Sweet Potato", "Vegetables", "Fruits"],
            "healthy_fats": ["Almonds", "Walnuts", "Seeds", "Peanuts"],
            "meal_structure": [
                "Breakfast: Eggs + Oats + Fruit",
                "Lunch: Roti/Rice + Lean Protein + Vegetables",
                "Snack: Fruit + Curd",
                "Post-Workout: Protein-rich meal",
                "Dinner: Lean Protein + Vegetables + Controlled Carbohydrates"
            ]
        },
        "maintenance": {
            "protein": ["Eggs", "Chicken", "Fish", "Milk", "Curd", "Paneer", "Dal and Legumes"],
            "carbohydrates": ["Rice", "Roti", "Oats", "Fruits", "Sweet Potato", "Whole Grains"],
            "healthy_fats": ["Almonds", "Walnuts", "Peanuts", "Seeds", "Peanut Butter"],
            "meal_structure": [
                "Breakfast: Balanced protein + carbohydrates",
                "Lunch: Rice/Roti + Protein + Vegetables",
                "Snack: Fruit + Curd or Nuts",
                "Post-Workout: Protein-rich meal",
                "Dinner: Balanced protein + carbohydrates + vegetables"
            ]
        }
    }
    return food_database.get(goal, food_database["maintenance"])


def display_food_recommendations(goal, calorie_target, protein):
    foods = get_food_recommendations(goal)

    print("\n" + "=" * 60)
    print("             PERSONALIZED FOOD GUIDE")
    print("=" * 60)
    print(f"Goal              : {goal.replace('_', ' ').title()}")
    print(f"Daily Calories    : {calorie_target:.0f} kcal")
    print(f"Daily Protein     : {protein:.0f} g")

    print("\n" + "-" * 60)
    print("PROTEIN SOURCES")
    print("-" * 60)
    for food in foods["protein"]:
        print(f"• {food}")

    print("\n" + "-" * 60)
    print("CARBOHYDRATE SOURCES")
    print("-" * 60)
    for food in foods["carbohydrates"]:
        print(f"• {food}")

    print("\n" + "-" * 60)
    print("HEALTHY FAT SOURCES")
    print("-" * 60)
    for food in foods["healthy_fats"]:
        print(f"• {food}")

    print("\n" + "-" * 60)
    print("SUGGESTED MEAL STRUCTURE")
    print("-" * 60)
    for meal in foods["meal_structure"]:
        print(f"• {meal}")

    print("\n" + "-" * 60)
    print("NUTRITION GUIDANCE")
    print("-" * 60)

    if goal == "muscle_gain":
        print("• Maintain a moderate calorie surplus.")
        print("• Include a protein source in each major meal.")
        print("• Use carbohydrate-rich foods to support training.")
        print("• Focus on gradual, consistent weight gain.")
    elif goal == "weight_loss":
        print("• Maintain a moderate calorie deficit.")
        print("• Prioritize protein-rich foods.")
        print("• Include vegetables and high-fiber foods.")
        print("• Focus on gradual and sustainable fat loss.")
    else:
        print("• Keep calorie intake close to estimated maintenance.")
        print("• Maintain a balanced intake of protein, carbohydrates and fats.")
        print("• Focus on consistent training and recovery.")

    print("\nNote: Food recommendations are general guidance, not a personalized medical diet plan.")



# ============================================================
# FITNESS PROFILE SCORE
# ============================================================

def calculate_fitness_score(
    bmi,
    activity_level,
    training_days,
    protein,
    weight,
    goal
):
    """
    Calculate an educational fitness profile score out of 100.

    This is a project metric for demonstrating rule-based logic.
    It is not a medical or clinical health score.
    """

    score = 0

    # --------------------------------------------------------
    # 1. BMI CONTRIBUTION - 25 POINTS
    # --------------------------------------------------------

    if 18.5 <= bmi <= 24.9:
        score += 25
    elif 17.5 <= bmi < 18.5 or 25 <= bmi < 27:
        score += 20
    elif 16.5 <= bmi < 17.5 or 27 <= bmi < 30:
        score += 14
    else:
        score += 8

    # --------------------------------------------------------
    # 2. ACTIVITY CONTRIBUTION - 20 POINTS
    # --------------------------------------------------------

    activity_points = {
        "sedentary": 5,
        "light": 10,
        "moderate": 15,
        "active": 18,
        "very_active": 20
    }

    score += activity_points.get(activity_level, 10)

    # --------------------------------------------------------
    # 3. TRAINING CONSISTENCY - 20 POINTS
    # --------------------------------------------------------

    if training_days >= 6:
        score += 20
    elif training_days == 5:
        score += 18
    elif training_days == 4:
        score += 16
    elif training_days == 3:
        score += 13
    elif training_days == 2:
        score += 9
    elif training_days == 1:
        score += 5
    else:
        score += 0

    # --------------------------------------------------------
    # 4. PROTEIN ADEQUACY - 20 POINTS
    # --------------------------------------------------------

    protein_per_kg = protein / weight

    if protein_per_kg >= 1.6:
        score += 20
    elif protein_per_kg >= 1.4:
        score += 17
    elif protein_per_kg >= 1.2:
        score += 14
    elif protein_per_kg >= 1.0:
        score += 10
    else:
        score += 5

    # --------------------------------------------------------
    # 5. GOAL ALIGNMENT - 15 POINTS
    # --------------------------------------------------------

    goal = goal.lower().strip()

    if goal == "muscle_gain":
        if activity_level in ["active", "very_active"] and training_days >= 4:
            score += 15
        elif training_days >= 3:
            score += 12
        else:
            score += 8

    elif goal == "weight_loss":
        if activity_level in ["moderate", "active", "very_active"]:
            score += 15
        elif activity_level == "light":
            score += 11
        else:
            score += 7

    elif goal == "maintenance":
        if activity_level in ["moderate", "active", "very_active"]:
            score += 15
        elif activity_level == "light":
            score += 11
        else:
            score += 8

    else:
        score += 8

    # --------------------------------------------------------
    # FINAL SCORE
    # --------------------------------------------------------

    return min(score, 100)


def get_score_level(score):
    if score >= 85:
        return "Excellent"
    elif score >= 70:
        return "Good"
    elif score >= 50:
        return "Developing"
    return "Needs Improvement"


def display_fitness_score(
    score,
    bmi,
    activity_level,
    training_days,
    protein,
    weight
):
    print("\n" + "=" * 60)
    print("             FITNESS PROFILE SCORE")
    print("=" * 60)

    print(f"Overall Score       : {score}/100")
    print(f"Profile Level       : {get_score_level(score)}")

    print("\n" + "-" * 60)
    print("SCORE BREAKDOWN")
    print("-" * 60)

    print(f"BMI Indicator       : {bmi:.2f}")
    print(
        f"Activity Level      : "
        f"{activity_level.replace('_', ' ').title()}"
    )
    print(f"Training Frequency  : {training_days} days/week")
    print(f"Protein Intake      : {protein:.0f} g/day")

    print("\n" + "-" * 60)
    print("PROJECT INSIGHT")
    print("-" * 60)

    if score >= 85:
        print("• Your current profile shows strong consistency.")
        print("• Continue focusing on progressive improvement.")
    elif score >= 70:
        print("• Your profile is on a good track.")
        print("• Consistency can further improve your score.")
    elif score >= 50:
        print("• Your profile is developing.")
        print("• Focus on regular training and nutrition habits.")
    else:
        print("• There is room to improve your current profile.")
        print("• Start with small, sustainable changes.")

    print(
        "\nNote: This is an educational project score, "
        "not a medical or clinical health rating."
    )


# ============================================================
# INPUT FUNCTIONS
# ============================================================

def get_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Please enter a value greater than 0.")
        except ValueError:
            print("Please enter a valid number.")


def get_age():
    while True:
        try:
            age = int(input("Enter your age: "))
            if 13 <= age <= 100:
                return age
            print("Please enter an age between 13 and 100.")
        except ValueError:
            print("Please enter a valid age.")


def get_gender():
    while True:
        gender = input("Enter gender (male/female): ").lower().strip()
        if gender in ["male", "female"]:
            return gender
        print("Please enter male or female.")


def get_activity_level():
    print("""
Activity Levels:

1. Sedentary
2. Light
3. Moderate
4. Active
5. Very Active
""")
    while True:
        choice = input("Choose activity level (1-5): ").strip()
        activity_levels = {
            "1": "sedentary",
            "2": "light",
            "3": "moderate",
            "4": "active",
            "5": "very_active"
        }
        if choice in activity_levels:
            return activity_levels[choice]
        print("Please choose a number from 1 to 5.")


def get_goal():
    print("""
Fitness Goals:

1. Muscle Gain / Weight Gain
2. Weight Loss / Fat Loss
3. Maintenance
""")
    while True:
        choice = input("Choose your goal (1-3): ").strip()
        goals = {
            "1": "muscle_gain",
            "2": "weight_loss",
            "3": "maintenance"
        }
        if choice in goals:
            return goals[choice]
        print("Please choose 1, 2 or 3.")


def get_experience():
    print("""
Training Experience:

1. Beginner
2. Intermediate
""")
    while True:
        choice = input("Choose experience (1-2): ").strip()
        if choice == "1":
            return "beginner"
        if choice == "2":
            return "intermediate"
        print("Please choose 1 or 2.")


def get_training_environment():
    print("""
Training Environment:

1. Gym
2. Home Workout
""")
    while True:
        choice = input("Choose environment (1-2): ").strip()
        if choice == "1":
            return "gym"
        if choice == "2":
            return "home_workout"
        print("Please choose 1 or 2.")


def get_training_days():
    while True:
        try:
            days = int(input("How many days per week do you train? "))
            if 1 <= days <= 7:
                return days
            print("Enter a number between 1 and 7.")
        except ValueError:
            print("Please enter a valid number.")


# ============================================================
# DISPLAY FUNCTIONS
# ============================================================

def display_fitness_analysis(age, gender, height, weight, bmi, bmi_category, bmr, tdee, activity_level, goal):
    print("\n" + "=" * 60)
    print("              FITNESS ANALYSIS")
    print("=" * 60)
    print(f"Age              : {age}")
    print(f"Gender           : {gender.title()}")
    print(f"Height           : {height:.0f} cm")
    print(f"Weight           : {weight:.1f} kg")
    print(f"Activity Level   : {activity_level.replace('_', ' ').title()}")
    print(f"Fitness Goal     : {goal.replace('_', ' ').title()}")
    print("\n" + "-" * 60)
    print(f"BMI              : {bmi:.2f}")
    print(f"BMI Category     : {bmi_category}")
    print(f"BMR              : {bmr:.0f} kcal/day")
    print(f"TDEE             : {tdee:.0f} kcal/day")
    print("-" * 60)


def display_nutrition(tdee, calorie_target, protein, carbohydrates, fat, goal):
    print("\n" + "=" * 60)
    print("             DAILY NUTRITION TARGET")
    print("=" * 60)
    print(f"Maintenance Calories : {tdee:.0f} kcal/day")
    print(f"Goal Calories        : {calorie_target:.0f} kcal/day")
    print("-" * 60)
    print(f"Protein              : {protein:.0f} g/day")
    print(f"Carbohydrates        : {carbohydrates:.0f} g/day")
    print(f"Fat                  : {fat:.0f} g/day")
    print("-" * 60)

    if goal == "muscle_gain":
        print("Nutrition Strategy   : Moderate Calorie Surplus")
        print("Goal: Support gradual muscle and body-weight gain.")
    elif goal == "weight_loss":
        print("Nutrition Strategy   : Moderate Calorie Deficit")
        print("Goal: Support gradual fat loss while preserving muscle.")
    else:
        print("Nutrition Strategy   : Calorie Maintenance")
        print("Goal: Maintain approximately current body weight.")


def display_recommendations(system):
    print("\n" + "=" * 60)
    print("          AI FITNESS RECOMMENDATIONS")
    print("=" * 60)

    ignored_facts = {
        "muscle_gain", "weight_loss", "maintenance",
        "beginner", "intermediate", "gym", "home_workout",
        "active", "very_active", "sedentary", "light",
        "moderate", "six_days_training"
    }

    recommendations = [
        fact.replace("_", " ").title()
        for fact in sorted(system.facts)
        if fact not in ignored_facts
    ]

    if recommendations:
        for recommendation in recommendations:
            print(f"• {recommendation}")
    else:
        print("No specific recommendations generated.")


def display_reasoning(system):
    print("\n" + "=" * 60)
    print("          AI INFERENCE / REASONING LOG")
    print("=" * 60)

    if not system.inference_log:
        print("No rules were triggered.")
    else:
        for i, step in enumerate(system.inference_log, start=1):
            print(f"{i}. {step}")


# ============================================================
# MAIN PROGRAM
# ============================================================

def main():
    print("=" * 60)
    print("       AI FITNESS & NUTRITION EXPERT SYSTEM")
    print("=" * 60)
    print("\nEducational AI project demonstration.")
    print("Calculations are estimates for general fitness guidance.")
    print("They should not be treated as medical advice.")

    print("\n" + "-" * 60)
    print("              PERSONAL PROFILE")
    print("-" * 60)

    age = get_age()
    gender = get_gender()
    height = get_positive_number("Enter your height (cm): ")
    weight = get_positive_number("Enter your weight (kg): ")
    activity_level = get_activity_level()
    goal = get_goal()
    experience = get_experience()
    environment = get_training_environment()
    training_days = get_training_days()

    bmi = calculate_bmi(weight, height)
    bmi_category = get_bmi_category(bmi)
    bmr = calculate_bmr(age, gender, weight, height)
    tdee = calculate_tdee(bmr, activity_level)
    calorie_target = calculate_goal_calories(tdee, goal)
    protein = calculate_protein(weight, goal)
    protein, carbohydrates, fat = calculate_macros(calorie_target, protein)

    system = ExpertSystem()
    system.add_fact(goal)
    system.add_fact(experience)
    system.add_fact(environment)
    system.add_fact(activity_level)

    if training_days == 6:
        system.add_fact("six_days_training")

    system.forward_chain()

    display_fitness_analysis(
        age, gender, height, weight, bmi, bmi_category,
        bmr, tdee, activity_level, goal
    )

    display_nutrition(
        tdee, calorie_target, protein, carbohydrates, fat, goal
    )

    display_recommendations(system)

    display_workout_plan(
        goal, experience, environment, training_days
    )

    display_food_recommendations(
        goal, calorie_target, protein
    )

    fitness_score = calculate_fitness_score(
        bmi,
        activity_level,
        training_days,
        protein,
        weight,
        goal
    )

    display_fitness_score(
        fitness_score,
        bmi,
        activity_level,
        training_days,
        protein,
        weight
    )

    display_reasoning(system)

    print("\n" + "=" * 60)
    print("       END OF FITNESS EXPERT SYSTEM")
    print("=" * 60)


if __name__ == "__main__":
    main()
