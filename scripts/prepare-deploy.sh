#!/usr/bin/env bash
set -euo pipefail

rm -rf dist
mkdir -p dist

python3 scripts/sync-free-tools.py --if-available
python3 scripts/render-free-tools.py

cp index.html dist/
cp 404.html dist/
cp launch.css dist/
cp home.css dist/
cp launch.js dist/
cp analytics.js dist/
cp site-header.css dist/
cp site-header.js dist/
cp docs.css dist/
cp _headers dist/
cp _redirects dist/
cp _routes.json dist/
cp robots.txt dist/
cp llms.txt dist/
cp sitemap.xml dist/
cp site.webmanifest dist/
cp favicon.ico dist/
cp favicon-16.png dist/
cp favicon-32.png dist/
cp apple-touch-icon.png dist/
cp icon-256.png dist/
cp icon-512-maskable.png dist/

mkdir -p dist/.well-known
cp .well-known/mcp-client.json dist/.well-known/

mkdir -p dist/assets/{brand,fonts,hero,og,product,storyboard,video}
cp assets/video/agentworks-demo.mp4 assets/video/agentworks-demo-poster.jpg assets/video/agentworks-dev-walkthrough.mp4 assets/video/agentworks-dev-preview.gif assets/video/agentworks-dev-walkthrough-poster.jpg assets/video/agentworks-teams-multiplayer.mp4 assets/video/agentworks-teams-multiplayer-poster.jpg dist/assets/video/
if [ -d assets/video/guides ]; then
  mkdir -p dist/assets/video/guides
  cp -R assets/video/guides/. dist/assets/video/guides/
fi
cp assets/brand/agentworks-logo.svg dist/assets/brand/
mkdir -p dist/assets/brand/ai
cp assets/brand/ai/antigravity.svg dist/assets/brand/ai/
cp -R assets/fonts/. dist/assets/fonts/
mkdir -p dist/assets/docs/guides
cp assets/docs/guides/*.webp dist/assets/docs/guides/
cp assets/hero/goal-loop-1600x900.mp4 assets/hero/goal-loop-1600x900.webm assets/hero/goal-loop-mobile-900x1200.mp4 assets/hero/goal-loop-poster.jpg assets/hero/goal-loop-poster-mobile.jpg dist/assets/hero/

# Keep the public payload limited to assets referenced by production pages.
cp assets/og/agentworks-*.jpg dist/assets/og/

product_assets=(
  agentworks-product-auto-improve-panel.png
  agentworks-product-browser-access.png
  agentworks-product-schedules.png
  agentworks-product-workspace.png
  agentworks-coding-cli-480.webp
  agentworks-coding-cli-760.webp
  agentworks-coding-cli-1440.webp
  agentworks-bot-connectors-retina.webp
  agentworks-coding-cli-retina.webp
  agentworks-shared-learnings-480.webp
  agentworks-shared-learnings-760.webp
  agentworks-shared-learnings-1440.webp
  agentworks-shared-learnings-retina.webp
  agentworks-workflow-multi-llm-480.webp
  agentworks-workflow-multi-llm-760.webp
  agentworks-workflow-multi-llm-1440.webp
  agentworks-workflow-multi-llm-retina.webp
  automation-workspace.png
  bots-connector.png
  browser-integrations.png
  chief-of-staff.png
  global-secrets.png
  global-skills.png
  generated-report-dashboard.jpg
  live-terminal-tmux.png
  model-catalog.png
  multi-cli-management-demo-poster.jpg
  multi-cli-management-demo.mp4
  operating-loop-demo-poster.jpg
  operating-loop-demo.mp4
  org-dashboard-agentworks-480.webp
  org-dashboard-agentworks-760.webp
  org-dashboard-agentworks-1440.webp
  org-dashboard-agentworks-retina.webp
  org-dashboard-scale.png
  org-goals.png
  reporting-dashboard.png
  trading-plan-laptop.png
  workflow-automation-demo-poster.jpg
  workflow-automation-demo.mp4
  workflow-cost-analysis.jpg
)
for asset in "${product_assets[@]}"; do
  cp "assets/product/${asset}" dist/assets/product/
done

# Launch-page screenshots (optional until captured).
if [ -d assets/product/launch ]; then
  cp -R assets/product/launch dist/assets/product/
fi

storyboard_assets=(
  improve-auto-agent.webp
  improve-goal-advisor.webp
  learn-decision.webp
  learn-question.webp
  measure-cost.webp
  run-health.webp
  run-workflows.webp
)
for asset in "${storyboard_assets[@]}"; do
  cp "assets/storyboard/${asset}" dist/assets/storyboard/
done
mkdir -p dist/docs
cp -R solutions dist/solutions
cp -R privacy dist/privacy
cp -R terms dist/terms
cp -R refunds dist/refunds
cp -R pricing dist/pricing
cp -R agents dist/agents
cp -R agentbridge dist/agentbridge
cp -R about dist/about
cp -R book dist/book
cp -R brain dist/brain
cp -R vault dist/vault
cp -R security dist/security
cp -R download dist/download
cp -R free-tools dist/free-tools
cp -R blog dist/blog
cp -R harness-engineering dist/harness-engineering
cp -R platform dist/platform
cp -R ai-teammates dist/ai-teammates
mkdir -p dist/assets/blog
cp -R assets/blog/. dist/assets/blog/

python3 scripts/render-site-footer.py

node scripts/generate-agent-content.js

find dist -name ".DS_Store" -delete
