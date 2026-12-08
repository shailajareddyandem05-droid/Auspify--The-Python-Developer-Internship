# Password Generator using Python

## Project Description

The Password Generator is a simple Python application developed as part of my Python Developer Internship at Auspify Technologies.

I created this project to make password generation easier and more convenient. Instead of creating passwords manually, users can enter their preferred password length and generate a random password containing uppercase letters, lowercase letters, numbers, and special characters.

The application also allows users to generate multiple passwords without restarting the program. I have included input validation to handle incorrect entries and password length restrictions.

## Features

- Generates random and secure passwords.
- Allows users to choose their password length.
- Includes uppercase and lowercase letters.
- Includes numbers and special characters.
- Ensures at least one character from each character group.
- Allows users to generate multiple passwords.
- Handles invalid inputs and incorrect password lengths.
- Provides a simple and easy-to-use interface through the terminal.

## Technologies Used

- **Programming Language:** Python
- **Editor:** Visual Studio Code
- **Modules:** `string`, `random`
- **Concepts:** Functions, Lists, Loops, Conditional Statements, Exception Handling and String Manipulation.

## How to Run the Application

Follow these steps to run the project on your computer.

**Step 1: Install Python**

Download and install Python from the official website:

https://www.python.org/downloads/

**Step 2: Open the project**

Open the `Task_1_Password_Generator` folder in Visual Studio Code.

**Step 3: Open the terminal**

Select Terminal → New Terminal in VS Code.

**Step 4: Run the program**

Enter the following command:

```bash
python password_generator.py
```

**Step 5: Generate your password**

- Enter the required password length (minimum 4 and maximum 128).
- The application generates a random password.
- Choose whether you want to generate another password.
- Enter `no` to exit the application.

## Sample Output

```text
========================================
       PASSWORD GENERATOR
========================================

Enter password length (minimum 4): 12

Generated Password: A7@kP2#mX9$q

Generate another password? (yes/no): yes

Enter password length (minimum 4): 16

Generated Password: xT8@pL4#qW2$mN6!

Generate another password? (yes/no): no

Thank you for using Password Generator!
```

*Note: The passwords shown above are examples. Actual passwords will be different each time the application runs.*

## What I Learned

While developing this project, I improved my understanding of Python fundamentals, random password generation, string manipulation, functions, loops, and exception handling.

I also learned how to validate user input and use Python's secure random number generator for creating passwords.

## Conclusion

This project helped me apply my basic Python knowledge to a practical application. It was a good opportunity to improve my programming skills and understand how small applications can solve everyday problems.

**Internship:** Python Developer Internship  
**Organization:** Auspify Technologies  
**Task:** Task 1 – Password Generator
