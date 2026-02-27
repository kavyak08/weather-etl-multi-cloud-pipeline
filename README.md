# 🌦 Weather ETL Cloud Pipeline (AWS)

This project implements an end-to-end ETL pipeline that extracts weather data, transforms it, and loads it into an AWS RDS PostgreSQL database.

## 🚀 Features

- Extraction : Fetches live weather data for Kochi from Open-Meteo API.
- Transformation : Cleans and structures the weather data using Pandas.
- Loading : Inserts the cleaned data into an AWS RDS PostgreSQL database.
- Secure Credentials : All sensitive information (like passwords, endpoints) are kept in environment variables for security.

## 🛠 Tech Stack

- Python (3.x)
- Pandas
- SQLAlchemy
- AWS RDS (PostgreSQL)
- Azure SQL Database
- Environment Variables for Credentials
- Logging with Python’s logging module

## ▶️ How to Run

1. Set environment variables for secure credentials:
   - `AWS_RDS_ENDPOINT`: The endpoint of your AWS RDS instance.
   - `AWS_RDS_DATABASE`: Your RDS database name.
   - `AWS_RDS_USERNAME`: Your master username for RDS.
   - `AWS_RDS_PASSWORD`: Your master password for RDS.

   - `AZURE_SQL_SERVER` : your-server-name
   - `AZURE_SQL_DATABASE` : your-database-name
   - `AZURE_SQL_USERNAME` : your-username
   - `AZURE_SQL_PASSWORD` : your-password



   Ensure these are set in your environment before running.

2. Run the ETL process by specifying the target database:
   - For AWS:
     ```bash
     python load_weather.py aws
     ```
   - (Optional) For Azure:
     ```bash
     python load_weather.py azure
     ```

## 🔐 Security

Credentials (such as usernames, passwords, and endpoints) are managed securely via environment variables. No sensitive information is stored in the code or repository.

---

## 👩‍💻 Author

Kavya K