# ☁️ AWS Services Flashcard App

A cloud study tool built in Python using `tkinter` and `pandas`. Test your knowledge of AWS services by flipping through flashcards — each card shows a service name on the front and its definition on the back. The app tracks what you already know and removes it from your study deck so you can focus on what you still need to learn.

## Features

- Displays an AWS service name on the front of the card
- Automatically flips to reveal the service definition after 3 seconds
- Mark services as known with the ✅ button — they are removed from future sessions
- Unknown cards stay in the deck for continued practice
- Progress is saved so the app picks up where you left off

## How to Run

**Requirements:** Python 3.x with `pandas` installed.

```bash
pip install pandas
python main.py
```

## How to Use

1. An AWS service name appears on the flashcard
2. After 3 seconds the card flips to show the service definition
3. Click ✅ if you knew it — it will be removed from the deck
4. Click ❌ if you didn't know it — it stays in the deck for next time
5. Progress is automatically saved to `services_to_learn.csv`

## Example Cards

| Service | Definition |
|---|---|
| Amazon S3 | Object storage service for storing and retrieving any amount of data |
| AWS Lambda | Serverless compute service that runs code in response to events |
| Amazon DynamoDB | Fully managed NoSQL database service |
| Amazon EC2 | Scalable virtual servers in the cloud |
| AWS IAM | Service for managing access to AWS resources securely |

## Project Structure

```
aws-flashcard-app/
│
├── main.py                      # All app logic and UI in a single script
├── data/
│   ├── aws_services.csv         # Original full list of AWS services and definitions
│   └── services_to_learn.csv    # Auto-generated file tracking remaining cards
└── images/
    ├── card_front.png           # Front of the flashcard
    ├── card_back.png            # Back of the flashcard
    ├── right.png                # ✅ Known button image
    └── wrong.png                # ❌ Unknown button image
```

## About

Built as part of **Dr. Angela Yu's 100 Days of Code: The Complete Python Pro Bootcamp** and customised with AWS services and definitions. This project covers GUI development with `tkinter`, data handling with `pandas`, reading and writing CSV files, and building a spaced-repetition style learning tool.

A practical study aid for anyone preparing for AWS certifications.
