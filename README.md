# Password Generator & Encryptor

A secure password generator with encryption/decryption capabilities using Python and the `cryptography` library.

## Features

✨ **Generate Strong Passwords**
- Customizable length (6-18 characters)
- Configurable special character count (2-4)
- Uppercase, lowercase, digits, and special characters
- Enforces max 2 consecutive identical characters for better security

🔐 **Encrypt & Decrypt**
- Uses Fernet symmetric encryption (industry-standard)
- Saves encrypted passwords to file
- Load and decrypt saved passwords
- Persistent encryption keys

🔄 **Interactive Menu**
- Generate new passwords
- Decrypt saved passwords
- Infinite loop until user exits

## Requirements

- Python 3.10+ (uses `match/case` statement)
- `cryptography` library

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/password-generator-encryptor.git
cd password-generator-encryptor
```

2. Create a virtual environment:
```bash
python -m venv .venv
```

3. Activate virtual environment:
   - **Windows (PowerShell):**
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
   - **Windows (CMD):**
     ```cmd
     .venv\Scripts\activate.bat
     ```
   - **Mac/Linux:**
     ```bash
     source .venv/bin/activate
     ```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the script:
```bash
python password.py
```

### Menu Options:
- **Option 1:** Generate a new password and encrypt it
  - Enter desired password length (6-18)
  - Enter number of special characters (2-4)
  - Password is generated and automatically encrypted
  
- **Option 2:** Decrypt a saved password
  - Enter the encrypted password string
  - Decrypted password is displayed
  
- **Option 3:** Exit the program

## Example

```
What you want to do?
1. Generate a password and encrypt it to the file
2. Decrypt a password
3. Exit
Enter your choice (1/2/3): 1

Password Generator
Enter the desired length of the password (minimum 6, maximum 18): 12
Enter the number of special characters (minimum 2, maximum 4): 3

Generated password: aB3$cD9@eF2!

Password encrypted and saved to password.txt!
```

## Project Structure

```
password-generator-encryptor/
├── password.py              # Main script
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── LICENSE                 # License
├── .gitignore             # Git ignore rules
├── secret.key             # (Generated) Encryption key (don't commit!)
└── password.txt           # (Generated) Encrypted password (don't commit!)
```

## Security Notes

⚠️ **Important:**
- `secret.key` contains your encryption key — keep it safe and **never commit it to GitHub**
- The `.gitignore` file excludes `.key` files automatically
- Each encrypted password uses a different random nonce (secure by design)
- Never share your encryption key or encrypted passwords in insecure channels

## How It Works

1. **Password Generation:**
   - Generates random characters from uppercase, lowercase, digits, and special chars
   - Validates that no more than 2 identical characters appear consecutively
   - Shuffles characters for randomness

2. **Encryption:**
   - Uses Fernet (symmetric encryption from `cryptography` library)
   - Generates and saves a unique encryption key
   - Each encryption adds a random nonce (salt) for extra security

3. **Decryption:**
   - Loads the saved encryption key
   - Decrypts the encrypted password
   - Returns plaintext password

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

## Author

Created with ❤️ by [Your Name]

## Support

If you encounter issues, please open an [Issue](https://github.com/yourusername/password-generator-encryptor/issues) on GitHub.

---

**Last Updated:** December 5, 2025
