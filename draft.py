##################### Extra Hard Starting Project ######################

# 1. Update the birthdays.csv

# 2. Check if today matches a birthday in the birthdays.csv

# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv

# 4. Send the letter generated in step 3 to that person's email address.


import smtplib  # to connect to smt protocol
from _datetime import datetime
import random
import csv

now = datetime.now()
year = now.year
month = now.month
day_of_week = now.weekday()
today_date = now.date()


#print(today_date)
#wish =""
def SendEmail(msg, email):
    #subject = "Subject:"

    # connect to the email server
    connection = smtplib.SMTP("smtp.gmail.com")
    # You can use the with statement to connecr
    connection.starttls()  # TLS stands for Transport Layer Security to stop interceptiom of email and it will encrypt the
    # email
    # login to your email.
    connection.login(user=my_email, password=my_password)
    #slash are to seperate subject and message
    connection.sendmail(from_addr=my_email, to_addrs=email,
                        msg=f"Subject:Happy Birthday!\n\n{msg}")

    connection.close()


def CheckDay():
    files = ["letter_1", "letter_2", "letter_3"]
    random_bday_wish = random.choice(files)
    filepath = "letter_templates/" + random_bday_wish + ".txt"

    with open("birthdays.csv") as birthdays:
        birthday = csv.reader(birthdays)
        date_string = "2018/08/09"

        # specifify the format of the date_string.

        for line in birthday:
            b_date = line[2]
            email = line[1]
            date_format = "%Y-%m-%d"
            # convert the date to string
            b_date = datetime.strptime(b_date, date_format)
            # extract only the date otherwise it will give you date with time hour, minutes and seconds.
            b_date = b_date.date()
            # print(b_date, b_date == today_date, today_date)

            if b_date == today_date:
                try:
                    wish_list = []
                    with open(filepath, "r") as birthday_letter:
                        wish = birthday_letter.readlines()

                        for row in wish:
                            row = row.strip()
                            if row:
                                wish_list.append(row)
                                # print(wish)

                        for column in wish_list:
                            c = column.split(",")

                            wish_list[0] = "Dear " + c[0]


                except FileNotFoundError:
                    print("The  file does not exist check if file is deleted")
                modified_wish = str(wish_list).replace('[', '').replace(']', '')

                print(modified_wish)

                SendEmail(modified_wish, email)


#ReadQoute()

CheckDay()
