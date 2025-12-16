// lib/date.ts

export function isExpiringSoon(expiryDate: string): boolean {
  const today = new Date();
  today.setHours(0, 0, 0, 0);

  // ★ ローカル時間として Date を作る
  const expiry = new Date(`${expiryDate}T00:00:00`);
  expiry.setHours(0, 0, 0, 0);

  const diffDays = (expiry.getTime() - today.getTime()) / (1000 * 60 * 60 * 24);

  return diffDays >= 0 && diffDays <= 3;
}
