def validate_employee(data, is_update=False):

    errors = {}

    required_fields = [
        "name",
        "email",
        "department",
        "salary"
    ]

    if not is_update:

        for field in required_fields:

            if field not in data or data[field] in ("", None):

                errors[field] = f"{field} is required"

    if "name" in data:

        if not isinstance(data["name"], str):

            errors["name"] = "Name must be a string"

    if "email" in data:

        if not isinstance(data["email"], str) or "@" not in data["email"]:

            errors["email"] = "Enter a valid email"

    if "salary" in data:

        try:
            salary = float(data["salary"])

            if salary < 0:
                errors["salary"] = "Salary cannot be negative"

        except (ValueError, TypeError):
            errors["salary"] = "Salary must be a valid number"

    return errors


def validate_member(data):
    errors = {}
    required_fields = [
        "name"
    ]
    for field in required_fields:
        if field not in data or data[field] in ("", None):
            errors[field] = f"{field} is required"
    return errors

def validate_transaction(data):
    errors = {}
    required_fields = [
        "member_details",
        "name",
        "phone"
    ]
    for field in required_fields:
        if field not in data or data[field] in ("", None):
            errors[field] = f"{field} is required"
    return errors

def validate_my_contribution(data):
    errors = {}
    required_fields = [
        "transaction_details",
        "amount",
        "payment_method",
        "others_function"
    ]
    for field in required_fields:
        if field not in data or data[field] in ("", None):
            errors[field] = f"{field} is required"
    return errors