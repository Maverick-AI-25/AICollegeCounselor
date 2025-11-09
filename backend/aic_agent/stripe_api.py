import stripe
import os

# TODO: Set your secret key. Remember to switch to the live key in production.
# See your keys here: https://dashboard.stripe.com/apikeys
stripe.api_key = os.environ.get("STRIPE_SECRET_KEY", "YOUR_SECRET_KEY")

def create_customer_and_subscription(email, payment_method_id):
    """Creates a new customer and a subscription for that customer."""
    try:
        # Create a new customer
        customer = stripe.Customer.create(
            email=email,
            payment_method=payment_method_id,
            invoice_settings={"default_payment_method": payment_method_id},
        )

        # Create a new subscription
        subscription = stripe.Subscription.create(
            customer=customer.id,
            items=[{"price": "YOUR_PRICE_ID"}],  # TODO: Replace with your price ID
            expand=["latest_invoice.payment_intent"],
        )
        return subscription
    except Exception as e:
        return {"error": str(e)}
