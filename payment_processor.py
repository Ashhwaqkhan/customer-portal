def process_payment(customer_id, amount):
    """
    Process customer payment.
    """
    return {
        "customer_id": customer_id,
        "amount": amount,
        "status": "success"
    }

def generate_invoice(customer_id):
    """
    Generate customer invoice.
    """
    return f"Invoice generated for {customer_id}"

def refund_payment(transaction_id):
    """
    Process refund request.
    """
    return True
