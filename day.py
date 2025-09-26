import smtplib
import datetime as dt
import random

MY_EMAIL = "anuragxitachi18@gmail.com"
MY_PASSWORD = "msrczfrjsmjabetm"

now = dt.datetime.now()
weekday = now.weekday()
if weekday == 0 :
    with open("quotes.txt") as quote_file :
        all_quotes = quote_file.readlines()   # this line will read all of the lines,
        quote = random.choice(all_quotes)

    with smtplib.SMTP("smtp.gmail.com") as connection :
        connection.starttls()
        connection.login(MY_EMAIL,MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs = "anuragx48@myyahoo.com",
            msg= f"subject : monday motivation \n\n{quote}"
        )
