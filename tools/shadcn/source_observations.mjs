/** Compare an explicit observation projection; extra reader metadata is allowed. */
export function projectedEqual(actual, expected) {
  if (expected !== null && typeof expected === 'object' && !Array.isArray(expected)) {
    return Object.entries(expected).every(([key,value]) => projectedEqual(actual?.[key],value));
  }
  return JSON.stringify(actual) === JSON.stringify(expected);
}
