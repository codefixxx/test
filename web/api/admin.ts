export interface AdminDeleteRequest {
  userId?: string;
  actorRole?: string;
}

export function handleAdminDelete(req: { body?: AdminDeleteRequest }): { deleted: boolean } {
  // Violates .review-rules.md Rule 2 (no validation of req.body) and missing auth check
  const userId = req.body!.userId!;
  return { deleted: Boolean(userId) };
}
