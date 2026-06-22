#!/bin/bash

# GitHub Upload Script for GENAI-Capstone
# This script pushes your local repository to GitHub

set -e

echo "╔══════════════════════════════════════════════════════════════════════════════╗"
echo "║          PUSHING AGENTIC AI LOAN APPROVAL SYSTEM TO GITHUB                  ║"
echo "╚══════════════════════════════════════════════════════════════════════════════╝"
echo ""

# Token and repository details
TOKEN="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"
USERNAME="arigiveeraramakrishna-rgb"
REPO="GENAI-Capstone"
EMAIL="arigiveeraramakrishna@gmail.com"

echo "📋 Configuration:"
echo "   Repository: $REPO"
echo "   Username: $USERNAME"
echo "   Email: $EMAIL"
echo ""

# Configure git
echo "🔧 Configuring Git..."
git config user.name "Veera Ramakrishna Arigi"
git config user.email "$EMAIL"
git config user.password "$TOKEN"
echo "   ✅ Git configured"
echo ""

# Check remote
echo "🔗 Checking remote configuration..."
git remote -v
echo ""

# Show commit status
echo "📊 Local repository status:"
git log --oneline -2
echo ""

# Attempt push
echo "🚀 Pushing to GitHub..."
echo "   Repository: https://github.com/$USERNAME/$REPO.git"
echo ""

if git push -u origin main 2>&1; then
    echo ""
    echo "╔══════════════════════════════════════════════════════════════════════════════╗"
    echo "║                         ✅ SUCCESS! CODE PUSHED                             ║"
    echo "╚══════════════════════════════════════════════════════════════════════════════╝"
    echo ""
    echo "🎉 Your capstone project is now live on GitHub!"
    echo ""
    echo "📍 View your repository:"
    echo "   https://github.com/$USERNAME/$REPO"
    echo ""
    echo "📦 Contents pushed:"
    echo "   • 50 files (10,700+ lines of code)"
    echo "   • 4 agents + 4 MCP servers"
    echo "   • FastAPI backend + Streamlit UI"
    echo "   • 50+ test cases"
    echo "   • 20+ documentation files"
    echo "   • Capstone evaluation report (8.5/10)"
    echo ""
    echo "✨ Next steps:"
    echo "   1. Check https://github.com/$USERNAME/$REPO"
    echo "   2. Verify all files are present"
    echo "   3. Submit for evaluation"
    echo ""
else
    echo ""
    echo "❌ Push failed! Possible issues:"
    echo ""
    echo "Issue 1: Repository doesn't exist on GitHub yet"
    echo "  → Solution: Create repository at https://github.com/new"
    echo "     Name it: $REPO"
    echo "     Then run this script again"
    echo ""
    echo "Issue 2: Token permission denied"
    echo "  → Solution: Check token scopes at https://github.com/settings/tokens"
    echo "     Token must have 'repo' scope enabled"
    echo ""
    echo "Issue 3: Internet connectivity"
    echo "  → Solution: Check internet connection and try again"
    echo ""
    exit 1
fi
