FROM node:24-alpine

WORKDIR /app

# package.json だけ先にコピー
COPY package*.json ./

# 依存関係インストール
RUN npm install

# ソースコードコピー
COPY . .

# Next.js の開発サーバーポート
EXPOSE 3000

# 開発モードで起動
CMD ["npm", "run", "dev"]
