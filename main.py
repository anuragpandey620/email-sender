import smtplib

my_email = "anuragxitachi18@gmail.com" # put before the @ is your gmail account and part after the@ s the gmail provider.
password = "msrczfrjsmjabetm"
connection = smtplib.SMTP("smtp.gmail.com") # this for gmail service provider.
connection.starttls()   # this line will make our email secure.
connection.login(user = my_email ,password=password)

# this line is used to send the email from sender to receiver.
connection.sendmail(from_addr=my_email,to_addrs="anuragx48@myyahoo.com",msg= "i am pro")
connection.close()
