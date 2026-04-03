# ATM System (Version 3)

## Description
This version improves the ATM system by using dictionaries to manage user data more effectively.

## Features
- User registration with unique usernames
- Login system with 3-attempt limit
- Deposit and withdraw functions
- Balance checking with formatted output
- Transaction history per user

## How It Works
The program uses a dictionary:

accounts = {
    "username": {
        "pin": 1234,
        "balance": 0,
        "history": []
    }
}

Each user has their own stored data, making the system more organized and scalable.

## Lessons Learned
- Using dictionaries for structured data
- Associating multiple values with one key
- Using flags (`logged_in`) to control loops
- Improving program structure and readability
- Formatting output (e.g., currency display)

## Challenges Encountered
- Handling multiple loops and exits
- Managing login attempts
- Input errors when user presses Enter without input
- Understanding and fully utilizing dictionaries

## Improvements from Version 2
- Replaced lists with dictionaries (cleaner design)
- Transaction history is now user-specific
- Better data organization
- Added login attempt limit

## Limitations
- Still no input validation (can crash on invalid input)
- No persistent storage (data resets when program ends)
- Some loop flow issues when exiting menus

## Future Improvements
- Add `try-except` for input validation
- Save accounts to a file (JSON or database)
- Improve UI/UX of command-line interface
- Refactor into functions for cleaner code