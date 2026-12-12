def valid_order(data):
    return (
        isinstance(data, dict)
        and isinstance(data.get("product"), str)
        and bool(data["product"].strip())
        and type(data.get("quantity")) == int
        and data["quantity"] > 0
    )
