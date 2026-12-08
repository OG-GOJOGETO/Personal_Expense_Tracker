class Budget:
    def __init__(self):
        self.category_budgets = {
            "Food": 5000,
            "Travel": 3000,
            "Shopping": 2000,
            "Education": 4000,
            "Entertainment": 1500
        }

    def show_budgets(self):
        print("\nCATEGORY BUDGETS")
        for category in self.category_budgets:
            print(category, ":", self.category_budgets[category])

    def check_budget(self, category, spent):
        if category in self.category_budgets:
            limit = self.category_budgets[category]
            print("\nBudget for", category, ":", limit)
            print("Total spent:", spent)

            if spent > limit:
                print("WARNING: Budget limit crossed!")
                print("Extra spending:", spent - limit)
            elif spent == limit:
                print("Alert: You have reached your budget limit.")
            else:
                print("Remaining budget:", limit - spent)
        else:
            print("No budget is set for this category.")
