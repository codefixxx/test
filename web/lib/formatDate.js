export function formatIsoDate(value) {
  if (value === null || value === undefined || value === "") {
    return null;
  }
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) {
    throw new RangeError("Invalid date value");
  }
  return date.toISOString().slice(0, 10);
}
