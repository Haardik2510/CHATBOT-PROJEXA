students = {}
expenses = []
bills = []

while True:
    print("\n====== MAIN MENU ======")
    print("1. Register Student")
    print("2. Attendance Management")
    print("3. Grading System")
    print("4. Expense Management")
    print("5. Billing System")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if not choice.isdigit() or int(choice) < 1 or int(choice) > 6:
        print("Please enter a number between 1 and 6.")
        continue

    choice = int(choice)

    # 1. STUDENT REGISTRATION
    if choice == 1:
        roll = input("Enter student roll number: ").strip()

        if roll == "":
            print("Roll number cannot be empty.")
        elif roll in students:
            print("This roll number already exists.")
        else:
            name = input("Enter student name: ").strip()

            if name == "":
                print("Name cannot be empty.")
            else:
                students[roll] = {"name": name, "present": 0, "marks": []}
                print("Student registered successfully.")

    # 2. ATTENDANCE MANAGEMENT
    elif choice == 2:
        if len(students) == 0:
            print("Please register students first.")
        else:
            total_days_text = input("Enter total working days: ")

            while not total_days_text.isdigit() or int(total_days_text) < 1 or int(total_days_text) > 365:
                print("Enter working days between 1 and 365.")
                total_days_text = input("Enter total working days: ")

            total_days = int(total_days_text)

            for roll in students:
                present_text = input("Days present for " + students[roll]["name"] + " (" + roll + "): ")

                while not present_text.isdigit() or int(present_text) < 0 or int(present_text) > total_days:
                    print("Enter a value between 0 and", total_days)
                    present_text = input("Days present for " + students[roll]["name"] + " (" + roll + "): ")

                students[roll]["present"] = int(present_text)

            eligible = 0
            warning = 0
            shortage = 0
            total_percentage = 0

            print("\nROLL NO.   NAME             ATTENDANCE     STATUS")
            print("-" * 55)

            for roll in students:
                name = students[roll]["name"]
                present = students[roll]["present"]
                percentage = (present / total_days) * 100
                total_percentage += percentage

                if percentage >= 75:
                    status = "Eligible"
                    eligible += 1
                elif percentage >= 60:
                    status = "Warning"
                    warning += 1
                else:
                    status = "Shortage"
                    shortage += 1

                print(f"{roll:<10} {name:<16} {percentage:>8.2f}%     {status}")

            average = total_percentage / len(students)
            print("-" * 55)
            print(f"Average attendance : {average:.2f}%")
            print("Eligible students  :", eligible)
            print("Warning students   :", warning)
            print("Shortage students  :", shortage)

    # 3. GRADING SYSTEM
    elif choice == 3:
        if len(students) == 0:
            print("Please register students first.")
        else:
            roll = input("Enter student roll number: ").strip()

            if roll not in students:
                print("Roll number not found. Register the student first.")
            else:
                print("Enter marks of 5 subjects separated by spaces.")
                marks_text = input("Enter 5 marks: ").split()

                valid_marks = False
                while not valid_marks:
                    marks = []
                    valid_marks = True

                    if len(marks_text) != 5:
                        print("Please enter exactly 5 marks.")
                        valid_marks = False
                    else:
                        for mark_text in marks_text:
                            if mark_text.replace(".", "", 1).isdigit():
                                mark = float(mark_text)
                                if mark < 0 or mark > 100:
                                    valid_marks = False
                                marks.append(mark)
                            else:
                                valid_marks = False

                        if not valid_marks:
                            print("Enter exactly 5 numbers between 0 and 100.")

                    if not valid_marks:
                        marks_text = input("Enter 5 marks: ").split()

                students[roll]["marks"] = marks

                total = sum(marks)
                average = total / 5
                percentage = (total / 500) * 100

                if percentage >= 90:
                    grade = "A+"
                elif percentage >= 80:
                    grade = "A"
                elif percentage >= 70:
                    grade = "B"
                elif percentage >= 60:
                    grade = "C"
                elif percentage >= 50:
                    grade = "D"
                elif percentage >= 35:
                    grade = "E"
                else:
                    grade = "F"

                passed = True
                for mark in marks:
                    if mark < 35:
                        passed = False

                if passed:
                    result = "PASS"
                else:
                    result = "FAIL"

                print("\n========== REPORT CARD ==========")
                print("Roll Number :", roll)
                print("Student     :", students[roll]["name"])
                for i in range(5):
                    print("Subject", i + 1, ":", f"{marks[i]:.2f}")
                print("---------------------------------")
                print(f"Total       : {total:.2f} / 500")
                print(f"Average     : {average:.2f}")
                print(f"Percentage  : {percentage:.2f}%")
                print("Grade       :", grade)
                print("Result      :", result)
                print("=================================")

            # GRADING SUMMARY
            print("\n====== GRADING SUMMARY ======")
            if len(students) == 0:
                print("No students registered.")
            else:
                print("\nROLL NO.   NAME             TOTAL       GRADE    RESULT")
                print("-" * 65)

                pass_count = 0
                fail_count = 0
                total_class_percentage = 0
                graded_count = 0

                for student_roll in students:
                    student_marks = students[student_roll]["marks"]

                    if len(student_marks) == 5:
                        student_total = sum(student_marks)
                        student_percentage = (student_total / 500) * 100
                        graded_count += 1
                        total_class_percentage += student_percentage

                        if student_percentage >= 90:
                            student_grade = "A+"
                        elif student_percentage >= 80:
                            student_grade = "A"
                        elif student_percentage >= 70:
                            student_grade = "B"
                        elif student_percentage >= 60:
                            student_grade = "C"
                        elif student_percentage >= 50:
                            student_grade = "D"
                        elif student_percentage >= 35:
                            student_grade = "E"
                        else:
                            student_grade = "F"

                        student_passed = True
                        for mark in student_marks:
                            if mark < 35:
                                student_passed = False

                        if student_passed:
                            student_result = "PASS"
                            pass_count += 1
                        else:
                            student_result = "FAIL"
                            fail_count += 1

                        print(f"{student_roll:<10} {students[student_roll]['name']:<16} "
                              f"{student_total:>7.2f}     {student_grade:<7} {student_result}")
                    else:
                        print(f"{student_roll:<10} {students[student_roll]['name']:<16} "
                              "Marks not entered")

                if graded_count > 0:
                    print("-" * 65)
                    print(f"Class average percentage: {total_class_percentage / graded_count:.2f}%")
                    print("Pass count:", pass_count)
                    print("Fail count:", fail_count)
                else:
                    print("No marks have been entered yet.")

    # 4. EXPENSE MANAGEMENT
    elif choice == 4:
        print("\n1. Add Expense")
        print("2. View Expense Summary")
        sub_choice = input("Enter choice (1-2): ")

        if sub_choice == "1":
            description = input("Enter expense description: ").strip()
            category = input("Enter category (Food/Travel/Utilities/Stationery/Other): ").strip().title()

            categories = ["Food", "Travel", "Utilities", "Stationery", "Other"]

            if category not in categories:
                print("Invalid category.")
            else:
                amount_text = input("Enter amount: ")

                while not amount_text.replace(".", "", 1).isdigit() or float(amount_text) <= 0:
                    print("Enter a valid amount greater than 0.")
                    amount_text = input("Enter amount: ")

                amount = float(amount_text)
                expenses.append({"description": description, "category": category,
                                 "amount": amount})
                print("Expense added successfully.")

        elif sub_choice == "2":
            if len(expenses) == 0:
                print("No expenses recorded.")
            else:
                category_total = {
                    "Food": 0, "Travel": 0, "Utilities": 0,
                    "Stationery": 0, "Other": 0
                }
                grand_total = 0

                print("\nDESCRIPTION          CATEGORY        AMOUNT")
                print("-" * 50)

                for item in expenses:
                    print(f"{item['description']:<20} {item['category']:<15} "
                          f"{item['amount']:>8.2f}")
                    category_total[item["category"]] += item["amount"]
                    grand_total += item["amount"]

                print("-" * 50)
                for category in category_total:
                    print(f"{category:<20} {category_total[category]:.2f}")
                print(f"GRAND TOTAL: {grand_total:.2f}")
        else:
            print("Please enter 1 or 2.")

    # 5. BILLING SYSTEM
    elif choice == 5:
        customer = input("Enter customer name: ").strip()

        if customer == "":
            print("Customer name cannot be empty.")
        else:
            items = []
            subtotal = 0

            while True:
                item_name = input("Enter item name (or done to finish): ").strip()

                if item_name.lower() == "done":
                    break

                if item_name == "":
                    print("Item name cannot be empty.")
                    continue

                price_text = input("Enter unit price: ")
                while not price_text.replace(".", "", 1).isdigit() or float(price_text) <= 0:
                    print("Enter a valid price greater than 0.")
                    price_text = input("Enter unit price: ")
                price = float(price_text)

                quantity_text = input("Enter quantity: ")
                while not quantity_text.isdigit() or int(quantity_text) < 1 or int(quantity_text) > 100000:
                    print("Enter a quantity between 1 and 100000.")
                    quantity_text = input("Enter quantity: ")
                quantity = int(quantity_text)

                line_total = price * quantity
                items.append((item_name, price, quantity, line_total))
                subtotal += line_total

            if len(items) == 0:
                print("No items added. Bill not created.")
            else:
                if subtotal >= 10000:
                    discount_rate = 0.15
                elif subtotal >= 5000:
                    discount_rate = 0.10
                elif subtotal >= 1000:
                    discount_rate = 0.05
                else:
                    discount_rate = 0

                discount = subtotal * discount_rate
                taxable = subtotal - discount
                tax = taxable * 0.18
                grand_total = taxable + tax

                print("\n============== INVOICE ==============")
                print("Customer:", customer)
                print("-------------------------------------")
                print(f"{'Item':<15}{'Price':>9}{'Qty':>6}{'Total':>10}")

                for item_name, price, quantity, line_total in items:
                    print(f"{item_name:<15}{price:>9.2f}{quantity:>6}{line_total:>10.2f}")

                print("-------------------------------------")
                print(f"Subtotal          : {subtotal:.2f}")
                print(f"Discount          : {discount:.2f}")
                print(f"Taxable amount    : {taxable:.2f}")
                print(f"Tax (18%)         : {tax:.2f}")
                print(f"GRAND TOTAL       : {grand_total:.2f}")
                print("=====================================")

                bills.append({"customer": customer, "total": grand_total})

    # 6. EXIT
    elif choice == 6:
        print("Thank you for using the system. Goodbye!")
        break
