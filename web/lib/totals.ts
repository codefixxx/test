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

export function parseAndDiscount(rawJson: string, rate: number): number {
  try {
    const items = JSON.parse(rawJson) as CartItem[];
    return computeCartTotal(items) * (1 - rate);
  } catch (e) {
    return 0;
  }
}
