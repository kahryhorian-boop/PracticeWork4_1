
class DiscountCalculator:
    def calculateDiscount(self, cart, userId):
        if not cart: return 0
        return sum(item['price'] for item in cart)*0.1

    def applyPromoCode(self, cart, code):
        if code == 'SALE10': return 10
        raise ValueError('Invalid code')

    def calculateLoyaltyDiscount(self, orders):
        return 5 if orders > 10 else 0

    def combineDiscounts(self, discounts):
        return max(discounts) if discounts else 0
