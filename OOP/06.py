# ' Product '
# ' لمنصه تسوق زي امازون مثلا بيتعامل مع المنتجات المعروضه علي انها اوبجكت كل اوبجكت 
#  بيكون عندة اتربييوتس زي الاسم السعر الوصف التقييم '
class Product:
    def __init__(self, name, price,description, meet):
        self.name = name
        self.price = price
        self.description = description
        self.meet = meet
