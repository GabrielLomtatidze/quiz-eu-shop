
# საწყისი კოდი და მასში არსებული დარღვევები

# დარღვევა 1: კლასის სახელი order არღვევს PEP 8 სტანდარტს.
# კლასების სახელები უნდა იწერებოდეს PascalCase სტილით.

# დარღვევა 2: კლასი ერთდროულად მართავს შეკვეთას
# და აგზავნის შეტყობინებას, რაც არღვევს SRP პრინციპს.

# დარღვევა 3: მეთოდების სახელები Add, Total, Send
# არ შეესაბამება PEP 8-ს. უნდა გამოიყენებოდეს snake_case.

# დარღვევა 4: l, n, p, q, s, t სახელები არაინფორმაციულია.
# ეს არღვევს კოდის წაკითხვადობისა და კარგი დასახელების პრაქტიკას.

# დარღვევა 5: 100, 0.1 და 0.18 მაგიური რიცხვებია.
# მათი გამოყენება კონსტანტების გარეშე ართულებს კოდის შეცვლას.

# დარღვევა 6: Send მეთოდში email და sms შემოწმება
# არღვევს Open/Closed პრინციპს, რადგან ახალი ტიპის
# დამატებისთვის არსებული მეთოდის შეცვლაა საჭირო.

# დარღვევა 7: შეტყობინების ლოგიკა კონკრეტულ ტიპებზეა
# დამოკიდებული და არა აბსტრაქციაზე, რაც ეწინააღმდეგება DIP-ს.


class order:
    def __init__(self):
        self.l = []

    def Add(self, n, p, q):
        self.l.append([n, p, q])

    def Total(self):
        s = 0
        for i in self.l:
            s = s + i[1] * i[2]
        if s > 100:
            s = s - s * 0.1
        s = s + s * 0.18
        return s

    def Send(self, t):
        if t == "email":
            print("email: " + str(self.Total()))
        elif t == "sms":
            print("sms: " + str(self.Total()))




#სწორი კოდი


from config import DISCOUNT_RATE, DISCOUNT_THRESHOLD, VAT


class Order:
    """შეკვეთის მონაცემებისა და თანხის მართვა."""

    def __init__(self):
        self.items = []

    def add_item(self, name, price, quantity):
        """შეკვეთაში პროდუქტის დამატება."""
        self.items.append({
            "name": name,
            "price": price,
            "quantity": quantity,
        })

    def calculate_total(self):
        """შეკვეთის საბოლოო თანხის გამოთვლა."""
        total = sum(
            item["price"] * item["quantity"]
            for item in self.items
        )

        if total > DISCOUNT_THRESHOLD:
            total -= total * DISCOUNT_RATE

        total += total * VAT

        return total
