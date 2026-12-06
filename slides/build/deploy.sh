#!/bin/sh
# 把 slides/ 裡的網站檔案部署到 Cloudflare Pages（直接上傳）。
# 內容有改的話，先跑 python3 slides/build/build.py 再部署。
# 用法：sh slides/build/deploy.sh
# 需要：先執行過 npx wrangler login；專案名稱可用 WM_PAGES_PROJECT 覆寫。
set -e
cd "$(dirname "$0")/.."
PROJECT="${WM_PAGES_PROJECT:-glp1-weight-maintenance}"
SITE="$(mktemp -d)"
cp index.html notes.html weight-maintenance-talk.html weight-maintenance-talk.pptx weight-maintenance-talk-static.pptx "$SITE/"
# 在暫存資料夾裡執行，wrangler 的快取（含帳號資訊）才不會留在 repo 裡
cd "$SITE"
npx --yes wrangler@latest pages deploy . --project-name "$PROJECT" --branch main --commit-dirty=true
