#!/usr/bin/env bash

# Install md-to-pdf first so it exists even if apt has problems
npm install -g md-to-pdf

# Don't let a broken third-party apt repo stop the script
sudo apt-get update || true

# Install each package individually; use the t64 name if it exists
install_pkg() {
  for p in "$@"; do
    if apt-cache show "$p" >/dev/null 2>&1; then
      sudo apt-get install -y "$p" || echo "WARNING: failed to install $p"
      return
    fi
  done
  echo "WARNING: none of these packages found: $*"
}

for pkg in fonts-liberation libnss3 libdrm2 libgbm1 libxcomposite1 libxdamage1 \
           libxfixes3 libxrandr2 libxkbcommon0 libxss1 libpango-1.0-0 libcairo2; do
  install_pkg "$pkg"
done

install_pkg libasound2t64 libasound2
install_pkg libatk1.0-0t64 libatk1.0-0
install_pkg libatk-bridge2.0-0t64 libatk-bridge2.0-0
install_pkg libcups2t64 libcups2
install_pkg libgtk-3-0t64 libgtk-3-0
