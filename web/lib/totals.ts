export interface CartItem {
  sku: string;
  price: number;
  qty: number;
}

export function computeCartTotal(items: CartItem[]): number {
  if (items.length === 0) {
    return 0;
  }
  return items.reduce((sum, item) => sum + item.price * item.qty, 0);
}
