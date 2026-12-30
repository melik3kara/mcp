# Design notes

- CheckoutService is the only class that starts a payment.
- Today it calls LegacyBank.sendXml() directly (see src/checkout.py).
- The new provider, FastPay, has the method charge(cents, currency).
- Open question: how do we support both without changing CheckoutService again?
