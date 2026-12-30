from legacy_bank import LegacyBank


class CheckoutService:
    def __init__(self):
        self.bank = LegacyBank()

    def checkout(self, cart):
        xml = f"<payment><amount>{cart.total()}</amount></payment>"
        return self.bank.sendXml(xml) == "<ok/>"
