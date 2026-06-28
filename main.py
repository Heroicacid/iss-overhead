import smtplib
import requests
from datetime import datetime
import time

my_email = "danakarimi00@gmail.com"
my_pass = "oxzo mewk iixe twi"

MY_LAT = 35.689198
MY_LONG = 51.388973

def near_me():
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])

    if -5 <= MY_LAT - iss_latitude <= 5 and -5 <= MY_LONG - iss_longitude <= 5:
        if time_now.hour >= sunset or time_now.hour <= sunrise:
            #it's dark
            return True
    else:
        return False

while True:
    time.sleep(5)
    parameters = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0,
    }

    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

    time_now = datetime.now()

    if near_me():
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user= my_email, password= my_pass)
            connection.sendmail(from_addr= my_email,
                                to_addrs= my_email,
                                msg="Subject:ISS ABOVE YOU!!\n\nHey! Look up!!")
    else:
        print("Fuck!")



