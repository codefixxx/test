import { CartItem, computeCartTotal } from "../lib/totals";

export function handleCartRequest(body: { items?: CartItem[] }): { total: number } {
  if (!Array.isArray(body.items)) {
    throw new Error("items array is required");
  }
  return { total: computeCartTotal(body.items) };
}
