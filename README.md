# Python Programming Exercises

## Instructions

- You may declare variables directly in your code.
- Using `input()` is optional.
- Complete all exercises using the specified Python concepts.
- Ensure your code runs without errors.

---

## Exercise 1: Positive, Negative or Zero

Given a number, use `match-case` to determine and print whether the number is:

- Positive
- Negative
- Zero

## Exercise 2: Coordinate Quadrants

Given the values of `x` and `y`, use `match-case` to determine which quadrant the coordinate belongs to.

Your program must also handle:

- X-axis
- Y-axis
- Origin (0, 0)

## Exercise 3: Age-Based Entry Benefits

Given a person's age, use `if-elif-else` statements to determine their entry benefits.

| Age Range | Benefits                                     |
| --------- | -------------------------------------------- |
| Below 5   | No entry                                     |
| 5–15      | Free ticket                                  |
| 16–35     | Free entry and voucher                       |
| 36–60     | Free entry, voucher and umbrella             |
| Above 60  | Free entry, voucher, umbrella and free lunch |

**Requirements:**

- Do not use `AND` or `OR` operators.
- Test your program using the following ages:
  - 5
  - 12
  - 17

## Exercise 4: Function – Print the Sum

Write a function named `show()` that:

1. Takes two numbers as arguments.
2. Calculates their sum.
3. Prints the result.

Call the function to test your implementation.

## Exercise 5: Function – Return the Sum

Write a function named `show()` that:

1. Takes two numbers as arguments.
2. Calculates their sum.
3. Returns the result.

Call the function and print the returned value.

## Exercise 6: Reverse List Using Negative Indexing

Given the following list:

```python
a = [1, 3, 4, 6, 8, 9]
```

Use a `for` loop and negative indexing to print the list elements backwards.

**Requirement:**

- Start printing from the second-last element.

## Exercise 7: Inheritance and Method Overriding

Create a parent class named `Employee` with the following properties:

- `name`
- `salary`

Create two child classes:

1. `Manager`
2. `Developer`

**Requirements:**

- Override the `calculate_bonus()` method in both child classes.
- A `Manager` receives a 20% bonus.
- A `Developer` receives a 10% bonus.
- Create objects for both classes.
- Display their respective bonuses.

## Exercise 8: Bank Account – Encapsulation

Create a class named `BankAccount` with a private `balance` property.

Implement the following methods:

| Method             | Description                          |
| ------------------ | ------------------------------------ |
| `deposit(amount)`  | Deposits money into the account.     |
| `withdraw(amount)` | Withdraws money from the account.    |
| `get_balance()`    | Returns the current account balance. |

**Requirements:**

- Ensure users cannot directly modify the private balance.
- Prevent users from withdrawing more money than the available balance.
- Use appropriate encapsulation techniques to protect the account balance.

---

## End of Exercises

**Good luck and happy coding!** 🐍
