import requests
import smtplib
from email.mime.text import MIMEText

# ===== CONFIG =====
NEWS_API_KEY = "10fe93cc4de74cafbab26afad78648ab"

SENDER_EMAIL = "chouhanpankaj6261@gmail.com"
SENDER_PASSWORD = "Pankaj@#81"

RECIPIENTS = [
    "email1@gmail.com",
    "email2@gmail.com"
]

# ==================

def get_news():
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={NEWS_API_KEY}"
    response = requests.get(url)
    data = response.json()
    articles = data["articles"][:5]

    news_text = ""
    for i, article in enumerate(articles):
        news_text += f"{i+1}. {article['title']}\n\n"

    return news_text


def send_email(news):
    msg = MIMEText(news)
    msg["Subject"] = "Daily Top India News"
    msg["From"] = SENDER_EMAIL

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(SENDER_EMAIL, SENDER_PASSWORD)

    for email in RECIPIENTS:
        server.sendmail(SENDER_EMAIL, email, msg.as_string())

    server.quit()


if __name__ == "__main__":
    news = get_news()
    send_email(news)