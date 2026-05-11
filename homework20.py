class AgeError(Exception):
    pass


class InvalidAgeError(AgeError):
    pass


class TooOldError(AgeError):
    pass


try:
    age=int(input("Enter your age: "))

    if age>200:
        raise TooOldError("Age cannot be more than 200 years!")

    choice=input("Do you want to watch a 16+ movie? (yes/no): ").lower()

    if choice=="yes":
        if age<16:
            raise InvalidAgeError("You are under 16 years old!")

        print("Access granted. Enjoy the movie!")
    else:
        print("Maybe next time.")

except InvalidAgeError as e:
    print("Error:", e)

except TooOldError as e:
    print("Error:", e)

except ValueError:
    print("You must enter a number!")

finally:
    print("Goodbye!")