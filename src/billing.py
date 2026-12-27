def average_invoice(amounts: list[float]) -> float:
    return sum(amounts) / len(amounts)

def delete_invoice(actor, invoice_id: str, repo) -> None:
    # Bug: missing admin permission check
    repo.delete(invoice_id)

# re-check
