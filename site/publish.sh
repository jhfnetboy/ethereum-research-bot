#!/usr/bin/env bash
# 以太坊日报发布：在 git clone 里构建、密钥扫描、commit、push，再把同一个 commit 部署到 Cloudflare Pages。
# 只有 push 成功后才部署。
#
# GitHub jhfnetboy/ethereum-research-bot 是唯一可信来源。本脚本直接在它所在的 git clone 里工作，
# 不再从任何 store 镜像，也不再使用单独的 git 目录或构建目录。
# 工作副本：/workspace/ethereum-research-bot
#
# 用法（在仓库内或任意目录）：
#   bash site/publish.sh "日报 2026-12-05"        # pull --rebase + build + commit + push + deploy
#   bash site/publish.sh --no-deploy "message"    # 同上，但不部署
#
# Env:
#   CLOUDFLARE_API_TOKEN    部署必需；只从环境读取，绝不写入文件。缺失时：已推送、未部署，退出码 3
#   PAGES_PROJECT           default: ethereum-research-bot
#   PAGES_BRANCH            default: main
set -euo pipefail

unset GIT_DIR GIT_WORK_TREE   # 避免外部环境变量把 git 指到旧的分离 git 目录
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
PAGES_PROJECT="${PAGES_PROJECT:-ethereum-research-bot}"
PAGES_BRANCH="${PAGES_BRANCH:-main}"

DEPLOY=1
if [[ "${1:-}" == "--no-deploy" ]]; then DEPLOY=0; shift; fi
MSG="${1:-update $(TZ=Asia/Bangkok date +%F)}"

if [[ ! -d "$ROOT/.git" ]]; then
  echo "not a normal git clone (no .git directory): $ROOT" >&2; exit 1
fi

echo "==> pull --rebase origin main"
if [[ -n "$(git status --porcelain)" ]]; then
  git stash push -q -u -m "publish.sh autostash" && STASHED=1 || STASHED=0
else
  STASHED=0
fi
git pull -q --rebase origin main
if [[ "$STASHED" == "1" ]]; then git stash pop -q; fi

echo "==> build"
( cd "$ROOT/site" && python3 build.py )

echo "==> secret scan"
git add -A
if git diff --cached --name-only | grep -E '(^|/)\.env|\.pem$|\.key$|(^|/)secrets|(^|/)site/dist/' ; then
  echo "refusing: sensitive or build-output path staged" >&2; git reset -q; exit 1
fi
if git diff --cached -U0 -- ':(top)' ':(top,exclude)site/publish.sh' | grep -E '^\+' | grep -Eiq \
   'CLOUDFLARE_API_TOKEN=|account_id\s*[:=]|ghp_[A-Za-z0-9]{20,}|github_pat_|xox[bap]-|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY|[0-9a-f]{32}\.workers'; then
  echo "refusing: possible secret in staged diff" >&2; git reset -q; exit 1
fi
for v in CLOUDFLARE_API_TOKEN GH_TOKEN GITHUB_TOKEN; do
  val="${!v:-}"
  if [[ -n "$val" ]] && git diff --cached -U0 | grep -F -- "$val" >/dev/null; then
    echo "refusing: staged diff contains the value of $v" >&2; git reset -q; exit 1
  fi
done

if git diff --cached --quiet; then
  echo "==> nothing new to commit"
else
  git commit -q -m "$MSG"
fi
SHA="$(git rev-parse HEAD)"

echo "==> push $SHA"
git push -q origin HEAD:main
REMOTE_SHA="$(git ls-remote origin refs/heads/main | cut -f1)"
if [[ "$REMOTE_SHA" != "$SHA" ]]; then
  echo "push check failed: remote main is $REMOTE_SHA, local is $SHA" >&2; exit 1
fi

if [[ "$DEPLOY" == "1" ]]; then
  if [[ -z "${CLOUDFLARE_API_TOKEN:-}" ]]; then
    echo "CLOUDFLARE_API_TOKEN not set; pushed but not deployed (exit 3)" >&2; exit 3
  fi
  # wrangler 缓存写到最近的 node_modules/.cache；盒子上 /node_modules 属于 root，所以用本地目录（已被 .gitignore 忽略）。
  mkdir -p "$ROOT/site/node_modules"
  echo "==> deploy $SHA to Pages project $PAGES_PROJECT"
  ( cd "$ROOT/site" && npx --yes wrangler pages deploy dist \
      --project-name "$PAGES_PROJECT" --branch "$PAGES_BRANCH" \
      --commit-hash "$SHA" --commit-message "$(git log -1 --format=%s "$SHA")" --commit-dirty=true )
fi
echo "==> done: $SHA"
