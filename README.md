# 🏦 SecureBank
### Smart Digital Banking Platform with AI Assistant

<p align="center">
  A full-stack digital banking application designed to simulate modern banking services with secure authentication, financial transactions, and AI-powered assistance.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/Django-5.0-darkgreen?logo=django" />
  <img src="https://img.shields.io/badge/React-Frontend-61DAFB?logo=react" />
  <img src="https://img.shields.io/badge/JavaScript-ES6-yellow?logo=javascript" />
  <img src="https://img.shields.io/badge/Status-Active-success" />
  <img src="https://img.shields.io/badge/License-MIT-blue" />
</p>

---

## 🚀 About The Project

**SecureBank** is a full-stack online banking simulation that brings essential digital banking services into one platform.

The application provides customer account management, secure transactions, KYC verification, debit card services, ATM banking, bill payments, loan management, and an AI-powered banking assistant.

The project is built using Django 5 for backend operations and a React-based frontend with HTML, CSS, and JavaScript.

## ✨ Key Features

### 👤 User & Account Management
- User Registration and Login
- Token-Based Authentication
- Customer Dashboard
- Account Management
- Mobile OTP Verification

### 💳 Digital Banking
- Money Transfer (UPI ID / IFSC)
- Account Balance Management
- Transaction History
- Deposit and Withdrawal
- PDF Bank Statements
- Fixed Deposit Management

### 🔐 Security & Verification
- KYC Document Upload
- Admin KYC Approval
- Debit Card Approval Workflow
- OTP Verification
- Transaction Restrictions Until KYC Approval

### 🏧 Banking Services
- Debit Card Management
- ATM Banking Simulator
- Bill Payments and Mobile Recharge
- Loan Application and EMI Management
- Cheque Book Requests

### 🤖 AI & Administration
- Claude-Powered AI Banking Assistant
- WhatsApp Banking Module
- Admin Dashboard
- Customer Management
- Transaction and KYC Monitoring

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Django 5 | Backend Framework |
| React | Frontend UI |
| HTML5 | Web Structure |
| CSS3 | Styling |
| JavaScript | Frontend Functionality |
| REST APIs | Frontend-Backend Communication |
| SQLite | Local Development Database |
| Git & GitHub | Version Control |

## 📂 Project Structure

```text
SecureBank/
│
├── backend/
│   ├── api/
│   ├── manage.py
│   └── ...
│
├── frontend/
│   ├── css/
│   ├── js/
│   ├── index.html
│   └── ...
│
├── analysis/
├── docs/
├── .gitignore
├── README.md
├── SECURITY_CHANGES.md
└── run.bat
```

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.x
- Git
- Visual Studio Code

### Step 1: Clone the Repository

```bash
git clone https://github.com/Shashank-coder739/SecureBank.git
```

### Step 2: Open Project Folder

```bash
cd SecureBank
```

### Step 3: Run the Application (Windows)

```bash
.\run.bat
```

The startup script prepares the Python environment, installs dependencies, runs database migrations, seeds demo data, and starts the application.

### Step 4: Open in Browser

**Customer Application:**

http://127.0.0.1:8000/app/

**Django Admin:**

http://127.0.0.1:8000/admin/

For detailed setup instructions, refer to `docs/STEPS.md`.

## 🧪 Testing

Run backend API tests using:

```bash
cd backend
python manage.py test api
```

The repository documents 94 API test cases.

## 🔒 Security Notice

- This project is intended for educational and demonstration purposes.
- It is not connected to a real bank or live payment network.
- Configure your own API credentials and environment variables.
- Never use demo credentials or development settings in production.

## 🔮 Future Enhancements

- Enhanced fraud detection
- Advanced transaction analytics
- Improved mobile banking experience
- More banking integrations
- Enhanced security monitoring

## 👨‍💻 Developer

**Shashank Rajput**

B.Tech – Computer Science & Engineering

- GitHub: [@Shashank-coder739](https://github.com/Shashank-coder739)
- LinkedIn: [Connect with me](https://linkedin.com/in/shashank-rajput-384a9934a)

---

<p align="center">
  ⭐ If you find this project interesting, consider giving it a star!
</p>

<p align="center">
  **Built with ❤️ by Shashank Rajput**
</p>
