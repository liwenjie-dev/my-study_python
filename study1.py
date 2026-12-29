def grade_inquiry_system():
    while True:
        print("======== Grade Inquiry System ========")
        choice = input("Do you want to check your grades?(yes/no):").strip().lower()

        if choice == "yes":
            while True:
                try:
                    grade = float(input("please enter a grade:"))
                except ValueError:
                    print("Please enter a valid number")
                    continue

                if 90 <= grade <= 100:
                    print("Excellent")
                elif 80 <= grade <= 89:
                    print("Good")
                elif 60 <= grade <= 79:
                    print("Pass")
                elif 0 <= grade <= 59:
                    print("Fail")
                else:
                    print("invalid score, please enter a grade from 0 to 100.")
                    

                again = input("Do you want to check your grades again?(yes/no):").strip().lower()
                if again == "yes":
                    continue
                elif again == "no":
                    print("Good bye!")
                    return
                else:
                    print("please enter yes or no!")

        elif choice == "no":
            print("Good bye!")
            return
        else:
            print("please enter yes or no!")
            continue


grade_inquiry_system()
