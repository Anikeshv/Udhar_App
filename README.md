🏠 Society Khata

A digital udhar (credit ledger) management system designed for residential societies, local grocery shops, milk vendors, and small businesses. The platform provides transparency between shopkeepers and customers by maintaining a shared digital record of all credit transactions.

📌 Problem Statement

In many residential societies, local vendors maintain customer credit (udhar) using paper notebooks.

This creates several challenges:

Manual record keeping
Risk of lost or damaged records
Disputes regarding outstanding balances
No transparency for customers
Time-consuming monthly calculations

Society Khata digitizes this entire process and provides real-time transaction visibility to both parties.

🚀 Features
Shopkeeper Features

✅ Customer Management

Add customer
Update customer details
View customer profile

✅ Credit Transaction Management

Add udhar entries
View transaction history
Update transaction
Delete transaction

✅ Due Management

View total outstanding amount
View customer-wise balance
Mark dues as paid

✅ Dashboard

Total customers
Total pending amount
Total transactions
Customer Features

✅ Secure Login

✅ View Current Outstanding Balance

✅ View Transaction History

✅ Payment Status

✅ Payment Confirmation

✅ Real-Time Notifications on New Udhar Entries

🔔 Transparency System

Whenever a shopkeeper adds a new transaction:

Transaction is stored in the database.
Customer receives an instant notification.
Both parties see the same transaction record.
Any payment update is reflected instantly.

This reduces disputes and builds trust.

🛠️ Tech Stack
# Frontend
* Flutter
* Dart
Backend
* FastAPI
* Python
Database
* PostgreSQL
Authentication
* Firebase Authentication
Notifications
* Firebase Cloud Messaging (FCM)
Deployment
Backend
* Render
Database
* Supabase

📂 Project Structure
Plain Text
Society-Khata/
│
├── backend/
│ ├── app/
│ ├── routes/
│ ├── models/
│ ├── schemas/
│ ├── services/
│ └── main.py
│
├── frontend/
│ ├── lib/
│ ├── screens/
│ ├── widgets/
│ ├── services/
│ └── main.dart
│
├── docs/
│
├── README.md
│
└── requirements.txt
