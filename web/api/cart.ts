import { CartItem, computeCartTotal } from "../lib/totals";

export function handleCartRequest(body: { items?: CartItem[] }): { total: number } {
  return { total: computeCartTotal(body.items as CartItem[]) };
}
