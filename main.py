import requests
import smtplib
import time
from datetime import datetime, UTC


MY_EMAIL = "tum390730@gmail.com"
MY_PASSWORD = "wibt ldhe rrxk xdrl"
MY_LAT = -8.238017 # Your latitude
MY_LONG = -35.764471 # Your longitude


def is_iss_overhead():
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])

    # Your position is within +5 or -5 degrees of the ISS position.

    return (
        iss_latitude - 5 <= MY_LAT <= iss_latitude + 5
        and
        iss_longitude - 5 <= MY_LONG <= iss_longitude + 5
    )


def is_night():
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

    time_now = datetime.now(UTC)
    hours_now = time_now.hour

    if hours_now >= sunset or hours_now <= sunrise:
        return True
    return None


#If the ISS is close to my current position
# and it is currently dark
while True:
    # BONUS: run the code every 60 seconds.
    time.sleep(60)
    if is_iss_overhead() and is_night():
        # Then send me an email to tell me to look up.
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=MY_EMAIL, password=MY_PASSWORD)
            connection.sendmail(
                from_addr=MY_EMAIL,
                to_addrs="testando299@yahoo.com",
                msg="Subject: Just look up!!\n\nThe ISS is above of you in the sky!."
            )




