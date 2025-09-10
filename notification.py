import time 
from plyer import notification
def remind_water():
    notification.notify(
        title = 'اشرب مية',
        message = 'اشرب ميه صحتك اهم ',
        timeout = 10 )
while True:
    remind_water()
    time.sleep(60)