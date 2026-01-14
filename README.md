🛡️ AI-Based Cyberbullying Detection & Bystander Intervention System

An intelligent web-based cybersecurity system that detects, classifies, and prevents cyberbullying in real time using Machine Learning, NLP, and community-driven bystander intervention, built with Flask.

📌 Problem Statement

With the rapid growth of social media, online learning platforms, and digital communities, cyberbullying has become a serious social and cybersecurity issue.
Manual reporting systems are slow, reactive, and ineffective in preventing harm at an early stage.

This project addresses the need for an automated, real-time cyberbullying detection and prevention system that can protect users, assist moderators, and promote healthy digital communication.

🎯 Objectives

Detect cyberbullying content instantly using AI

Classify messages based on severity (Low, Medium, High)

Take automatic preventive actions (Warning, Block, Report)

Enable Bystander Intervention for community support

Provide admin-level monitoring and analytics

Improve user safety and trust in online platforms

🚀 Key Features
🔍 AI Moderation

Pretrained NLP model (toxic-bert) for text analysis

Confidence-based severity classification

Real-time message evaluation

⚠️ Automated Enforcement

Official warnings

Account blocking

Cybercrime escalation (demo)

Risk score calculation

🤝 Bystander Intervention System

Community members can:

Support affected users

Flag harmful content

Request moderator review

All actions are logged and visible to admins

👮 Admin Dashboard

View all users and violation counts

Monitor bystander activities

Identify high-risk users

📄 Legal Awareness

Downloadable official warning PDF (demo)

Display of cyber laws and consequences

Cybercrime helpline information

🎨 User Interface

Professional, clean, and readable UI

Alerts, risk meters, counters, and animations

User-friendly and non-intimidating design

🧠 Technology Stack
Layer->Technology
Frontend->HTML, CSS
Backend->Python, Flask
Authentication->Flask-Login
AI / NLP->Hugging Face Transformers
ML Model->unitary/toxic-bert
Database->SQLite
PDF Generation->ReportLab
Deployment Ready->Render

📂 Project Structure
cyberbullying_detector/
│
├── app.py
├── model.py
├── database.db
│
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── result.html
│   └── admin.html
│
├── static/
│   ├── style.css
│   └── siren.mp3
│
└── README.md

⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/your-username/cyberbullying-detector.git
cd cyberbullying-detector

2️⃣ Install Dependencies
pip install flask flask-login transformers torch reportlab

3️⃣ Run the Application
python3 app.py

4️⃣ Open in Browser
http://127.0.0.1:5000/login

🧪 How the System Works

User logs in and submits a message

AI model analyzes the text

Severity and confidence are calculated

System updates user risk score

Preventive action is taken automatically

Bystander intervention options appear

Admin can review all activities

🎓 Academic & Real-World Relevance

Suitable for AI, ML, NLP, Cybersecurity, and Web Development projects

Demonstrates AI + human-in-the-loop moderation

Addresses a real social problem

Easily extendable to real platforms

🔮 Future Enhancements

Anonymous bystander support

Auto-escalation after multiple flags

Email notifications to admins

Multi-language detection

Victim support chat integration

Mobile-responsive UI

⚠️ Disclaimer

This project is developed for educational and demonstration purposes only.
Legal actions, FIRs, and cybercrime reporting shown in the system are simulated and not real.

👨‍💻 Author

Samyuktha Jakkula
Student