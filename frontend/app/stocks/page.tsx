"use client";

import { useState } from "react";
import { mockStocks } from "@/features/stocks/mockStocks";
import { isExpiringSoon } from "@/lib/date";
import { Stock } from "@/types/stock";
import StockForm from "@/components/stocks/StockForm";

/**
 * 冷蔵庫の在庫一覧ページ
 * URL: /stocks
 */
export default function StocksPage() {
  // 在庫一覧を state で管理
  const [stocks, setStocks] = useState<Stock[]>(mockStocks);

  // 在庫追加処理
  const handleAddStock = (stock: Stock) => {
    setStocks((prev) => [stock, ...prev]);
  };

  return (
    <div className="p-6 space-y-6">
      <h1 className="text-2xl font-bold">冷蔵庫の在庫一覧</h1>

      {/* 在庫追加フォーム */}
      <StockForm onAdd={handleAddStock} />

      <ul className="space-y-3">
        {stocks.map((stock) => {
          const expiringSoon = isExpiringSoon(stock.expiryDate);

          return (
            <li key={stock.id} className="border rounded p-3 space-y-1">
              <div className="flex items-center gap-2">
                <span className="font-semibold">{stock.name}</span>

                {expiringSoon && (
                  <span className="text-red-600 font-bold">⚠️ 期限間近</span>
                )}
              </div>

              <div className="text-sm text-gray-700">
                {stock.quantity}
                {stock.unit} / {stock.category}
              </div>

              <div className="text-sm text-gray-600">
                賞味期限：{stock.expiryDate}
              </div>
            </li>
          );
        })}
      </ul>
    </div>
  );
}
