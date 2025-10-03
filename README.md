# 🎓 Student Data Collection System with Email OTP Verification

A Python desktop application that collects student information and securely stores it in a CSV file after email verification through OTP. Built using **Tkinter** for GUI and **Selenium, smtplib, dotenv, pandas** for backend functionality.

> Developed by **Muhammad Hammad Ashraf**, the face of **coreXmanzoid**

---

## 🧰 Features

- 📋 Collects student data: Name, Department, CNIC, Email
- 📧 Sends **OTP to email** before allowing form submission
- ✅ Verifies OTP before saving the data
- 💾 Stores submitted data in a CSV file (`data.csv`)
- 🔒 Uses `.env` for secure email credentials
- 💻 Clean and user-friendly interface built with Tkinter

---

## 📸 Screenshot

> Here's how the application looks:

![App Screenshot](https://i.ibb.co/5XrH9y9n/Student-csv.jpg)


---

## 🚀 Getting Started

### Prerequisites

- Python 3.7+
- Gmail account with **App Passwords** enabled
- Required Python libraries:

```bash
pip install pandas python-dotenv
```

---

### 📂 File Structure

```
student-data-otp-system/
│
├── main.py               # GUI application logic
├── data.py               # Handles CSV file updates
├── send_mail.py          # Email OTP logic
├── .env                  # Stores email credentials securely
├── data.csv              # CSV data file (created automatically if not present)
└── README.md
```

---

### 🔐 .env File Setup

Create a `.env` file in your project root and add the following:

```
MY_EMAIL=your_email@gmail.com
password=your_gmail_app_password
```

> 💡 Use [Gmail App Passwords](https://support.google.com/accounts/answer/185833?hl=en) if 2FA is enabled on your account.

---

### 💻 How to Run

1. Make sure your environment and `.env` file are set up.
2. Run the main application:

```bash
python main.py
```

---

## 🖥️ How It Works

### 🔐 OTP Verification Flow

1. Enter your name, department, CNIC, and email.
2. Click **"Send OTP"** – an OTP will be sent to your email.
3. Enter the OTP in the provided field and click **"Verify OTP"**.
4. Once verified, the **Submit** button becomes active.
5. Click **Submit** to save your data.

---

## 📝 Example CSV Output

After successful form submission, the `data.csv` file will look like:

| Name         | Department   | CNIC           | Email              |
|--------------|--------------|----------------|--------------------|
|  Manzoid     | Computer Sci | 12345-6789012  | coreXmanzoid@gmail.com  |

---

## ⚠️ Notes

- The OTP is a random 6-digit code prefixed with `S-` (e.g., `S-123456`).
- The application does not allow submission unless the email is verified via OTP.
- The script sends an email using the `smtplib` SMTP connection.
- The CSV file is updated on each submission.

---

## 📬 Troubleshooting

- **Email not sending?**
  - Check your `.env` variables.
  - Ensure Gmail App Passwords are used.
  - Check internet connection or Gmail SMTP availability.

- **OTP verification failed?**
  - Check for typos or expired session.
  - OTPs are single-session only.

---

## 👤 Developed By

**Muhammad Hammad Ashraf**  
The Face of [coreXmanzoid](https://coreXmanzoid.com)  
Email: coreXmanzoid@gmail.com

---

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

