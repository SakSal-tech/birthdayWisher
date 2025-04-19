# Birthday Wisher Automation

An automated Python application that sends birthday emails to friends and family based on stored birthday data. The project was created to remove the need for manual birthday tracking and ensure greetings are sent reliably on the correct date.

## Overview

This application runs on a scheduled basis and checks a list of birthdays each day. If a birthday matches the current date, a personalized email message is automatically sent to the recipient.

The project was deployed and run in production on PythonAnywhere and is designed to execute unattended.

## Features

- Reads birthday data from a CSV file
- Automatically detects birthdays based on the current date
- Sends email greetings via SMTP
- Uses environment variables for sensitive credentials
- Designed for scheduled daily execution
- Deployed on PythonAnywhere

## Technologies Used

- Python
- SMTP (email sending)
- CSV data handling
- Environment variables (`python-dotenv`)
- PythonAnywhere (hosting and scheduling)

## Configuration & Security

Sensitive information such as email credentials is **not stored in the codebase**.

The application uses environment variables for configuration:
- `EMAIL_ADDRESS`
- `EMAIL_PASSWORD`
- `SMTP_SERVER`
- `SMTP_PORT`

A `.env` file is used for local development and is excluded from version control.  
Personal data files (such as the real birthday list) are also excluded for privacy reasons.

A sample CSV file can be used to demonstrate the required data format.

## Intended Use

This project is intended as a practical automation and backend learning exercise, demonstrating:
I designed this to send birthday wishes auto text/email to friends and family.
- scheduled task execution
- secure configuration handling
- real-world automation with Python

It also serves as a portfolio project showcasing applied Python skills in a production-like setup.

## Techniques Used

- **Date-based automation** using `datetime` to determine when emails should be sent
- **CSV data processing** with `pandas` to manage birthday records efficiently
- **Randomized content selection** using `random` to vary email message templates
- **Email delivery via SMTP** using Python’s built-in `smtplib`
- **Environment-based configuration** using `os` and `python-dotenv` to securely manage credentials
- **Scheduled execution** designed to run daily in an unattended environment (PythonAnywhere)

## Future Improvements

- Add logging instead of console output
- Support multiple email providers
- Add retry logic for email delivery failures
- Move data storage to a database
