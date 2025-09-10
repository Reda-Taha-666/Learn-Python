# " كلاس لتطبيق دردشه زي واتس اب وتلجرام بيتعامل مع الرسايل ك اوبجكت من الكلاس ده وبيكون فيه
# معلومات زاي اسم المرسل اسم المستقبل محتوي الرساله "
class Message:
    def __init__(self, sender_name, future_name, message):
        self.Sender_name = sender_name
        self.Future_name = future_name
        self.message = message

message1 = Message('Reda','Jon','How are you tody')