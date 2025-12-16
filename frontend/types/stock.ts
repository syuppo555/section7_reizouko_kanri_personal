export type Stock = {
  id: string;
  name: string; // 食材名（例：牛乳）
  quantity: number; // 数量
  unit: string; // 単位（本・個など）
  category: string; // カテゴリ
  expiryDate: string; // 賞味期限（YYYY-MM-DD）
  memo?: string; // メモ（任意）
};
