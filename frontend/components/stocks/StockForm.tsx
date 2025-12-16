"use client";

import { useState } from "react";
import { Stock } from "@/types/stock";

type Props = {
  onAdd: (stock: Stock) => void;
};

export default function StockForm({ onAdd }: Props) {
  const [name, setName] = useState("");
  const [quantity, setQuantity] = useState(1);
  const [unit, setUnit] = useState("");
  const [category, setCategory] = useState("");
  const [expiryDate, setExpiryDate] = useState("");

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();

    if (!name || !expiryDate) return;

    const newStock: Stock = {
      id: crypto.randomUUID(), // 仮ID
      name,
      quantity,
      unit,
      category,
      expiryDate,
    };

    onAdd(newStock);

    // フォームをリセット
    setName("");
    setQuantity(1);
    setUnit("");
    setCategory("");
    setExpiryDate("");
  };

  return (
    <form onSubmit={handleSubmit} className="border p-4 rounded space-y-3">
      <h2 className="font-bold">在庫を追加</h2>

      <input
        className="border p-2 w-full"
        placeholder="食材名"
        value={name}
        onChange={(e) => setName(e.target.value)}
      />

      <input
        type="number"
        className="border p-2 w-full"
        value={quantity}
        onChange={(e) => setQuantity(Number(e.target.value))}
      />

      <input
        className="border p-2 w-full"
        placeholder="単位（個・本など）"
        value={unit}
        onChange={(e) => setUnit(e.target.value)}
      />

      <input
        className="border p-2 w-full"
        placeholder="カテゴリ"
        value={category}
        onChange={(e) => setCategory(e.target.value)}
      />

      <input
        type="date"
        className="border p-2 w-full"
        value={expiryDate}
        onChange={(e) => setExpiryDate(e.target.value)}
      />

      <button
        type="submit"
        className="bg-blue-600 text-white px-4 py-2 rounded"
      >
        追加
      </button>
    </form>
  );
}
