print("\nShopping Discount Calculator\n")

while True:
    try:
        bill = float(input("\nBill amount: "))
        discount = float(input("\nDiscount percent: "))
        people = int(input("\nNumber of people: "))

        discount_amount = bill * discount / 100
        final_bill = bill - discount_amount
        each = final_bill / people
    except ValueError:
        print("\nPlease type numbers only.")
    except ZeroDivisionError:
        print("\nPeople cannot be 0.")
    else:
        print("\nFinal bill:", final_bill)
        print("\nEach person pays:", each)
        break
    finally:
        print("\nAttempt finished.")

print("\nProgram Terminated\n")