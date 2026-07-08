# 🔐 Password Manager (Python)

A simple command-line Password Manager built using **Python**. This project allows users to save, generate, and retrieve passwords for different websites. Passwords are stored locally in a JSON file for easy access.

## 🚀 Features

* 💾 Save your own password for any website
* 🔑 Create a custom password
* 🎲 Generate a secure random password
* 👀 View saved passwords
* 📂 Store passwords in a JSON file (`Password.json`)
* 🔄 Automatically saves changes

## 🛠️ Technologies Used

* Python
* JSON
* Random Module
* String Module

## 📁 Project Structure

```
Password-Manager/
│── password_manager.py
│── Password.json
└── README.md
```

## ▶️ How to Run

1. Clone the repository:

```bash
git clone https://github.com/your-username/your-repository.git
```

2. Navigate to the project folder:

```bash
cd your-repository
```

3. Run the program:

```bash
python password_manager.py
```

## 📋 Menu

```
1) Save password
2) Generate password
3) View password
```

### Save Password

* Enter the website name.
* Enter your own password.
* The password is saved in `Password.json`.

### Generate Password

Choose between:

* Create your own password.
* Generate a random 8-character password containing:

  * Uppercase & lowercase letters
  * Numbers
  * Special characters (# $ % &)

### View Password

* Enter the website name.
* The saved password for that website is displayed.

## 📌 Example

```
1) Save password
2) Generate password
3) View password

Enter your choice: 2

A) Create your own password
B) Generate password

Enter option: B

Generated password is: A7#gP2%m
```

## 📚 Concepts Used

* Object-Oriented Programming (Classes & Objects)
* File Handling
* JSON Storage
* Dictionaries
* Exception Handling
* Random Password Generation
* Python Modules

## 🔮 Future Improvements

* Encrypt stored passwords for better security.
* Add a master password for authentication.
* Password strength checker.
* Copy password directly to the clipboard.
* Delete and update saved passwords.
* Search for saved websites.
* Generate passwords of custom length.

## 👩‍💻 Author

**Vanshika Jain**

If you found this project useful, consider giving the repository a ⭐ on GitHub!
