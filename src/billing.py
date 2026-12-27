def average_invoice(amounts: list[float]) -> float:
    if not amounts:
        raise ValueError('amounts must not be empty')
    return sum(amounts) / len(amounts)

def delete_invoice(actor, invoice_id: str, repo) -> None:
    if not getattr(actor, 'is_admin', False):
        raise PermissionError('Admin permission required')
    repo.delete(invoice_id)
