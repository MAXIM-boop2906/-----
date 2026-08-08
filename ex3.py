import email
import imaplib
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


class EmailClient:
    """Клиент для отправки и получения почты."""

    GMAIL_SMTP = "smtp.gmail.com"
    GMAIL_IMAP = "imap.gmail.com"

    def __init__(self, login, password, smtp_host=GMAIL_SMTP,
                 imap_host=GMAIL_IMAP):
        self.login = login
        self.password = password
        self.smtp_host = smtp_host
        self.imap_host = imap_host

    def send_message(self, recipients, subject, message):
        """Отправляет письмо списку получателей."""
        msg = MIMEMultipart()
        msg["From"] = self.login
        msg["To"] = ", ".join(recipients)
        msg["Subject"] = subject
        msg.attach(MIMEText(message))

        server = smtplib.SMTP(self.smtp_host, 587)
        server.ehlo()
        server.starttls()  # шифруем соединение
        server.ehlo()
        server.login(self.login, self.password)
        server.sendmail(self.login, recipients, msg.as_string())
        server.quit()

    def receive_message(self, subject=None):
        """Возвращает последнее письмо из inbox.

        Если задан subject — ищет по заголовку Subject.
        """
        mail = imaplib.IMAP4_SSL(self.imap_host)
        mail.login(self.login, self.password)
        mail.list()
        mail.select("inbox")

        if subject:
            criterion = '(HEADER Subject "%s")' % subject
        else:
            criterion = "ALL"

        _, data = mail.uid("search", None, criterion)
        assert data[0], "There are no letters with current header"

        latest_email_uid = data[0].split()[-1]
        _, data = mail.uid("fetch", latest_email_uid, "(RFC822)")
        raw_email = data[0][1]
        email_message = email.message_from_bytes(raw_email)
        mail.logout()
        return email_message


if __name__ == "__main__":
    client = EmailClient("login@gmail.com", "qwerty")

    client.send_message(
        ["vasya@email.com", "petya@email.com"],
        "Subject",
        "Message",
    )

    print(client.receive_message())