expenses = []


def add_expense(expenses):
    description = input("توضیح هزینه: ")
    amount = float(input("مبلغ: "))
    category = input("دسته بندی: ")

    expense = {
        "description": description,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    print("هزینه اضافه شد ✅")
    print("--------------------------")


def show_expenses(expenses):
    if len(expenses) == 0:
        print("هیچ هزینه‌ای ثبت نشده ❌")
        print("-----------------------------")
    else:
        print("لیست هزینه‌ها:")

        for expense in expenses:
            print("----------")
            print("توضیح:", expense["description"])
            print("مبلغ:", expense["amount"])
            print("دسته:", expense["category"])


def show_category_totals(expenses):
    if len(expenses) == 0:
        print("هیچ هزینه‌ای ثبت نشده ❌")
        print("---------------------------")
    else:
        category_totals = {}

        for expense in expenses:
            category = expense["category"]
            amount = expense["amount"]

            if category in category_totals:
                category_totals[category] += amount
            else:
                category_totals[category] = amount

        print("جمع هزینه‌ها بر اساس دسته:")
        print("-------------------------------")

        for category, total in category_totals.items():
            print(category, ":", total)


def check_budget(expenses):
    budget = float(input("بودجه خود را وارد کن: "))
    print("----------------------------------")

    total = 0
    for expense in expenses:
        total += expense["amount"]

    print("مجموع هزینه‌ها:", total)

    if total > budget:
        print("⚠️ از بودجه بیشتر خرج کردی!")
        print("----------------------------------")
    else:
        print("✅ داخل بودجه هستی")
        print("----------------------------------")


while True:
    print("----- مدیریت هزینه ها -----")
    print("1)  افزودن هزینه ها")
    print("2) نمایش هزینه ها")
    print("3)  دسته بندی هزینه ها")
    print("4) بودجه")
    print("5) خروج از برنامه")

    choice = input("انتخاب کن: ")

    if choice == "1":

        add_expense(expenses)

    elif choice == "2":

        show_expenses(expenses)

    elif choice == "3":

        show_category_totals(expenses)

    elif choice == "4":

        check_budget(expenses)

    elif choice == "5":

        print("خروج از برنامه")

        break

    else:
        print("گزینه نامعتبره")
