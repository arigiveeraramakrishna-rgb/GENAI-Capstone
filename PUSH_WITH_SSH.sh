#!/bin/bash

# GitHub Push Script using SSH
# This script will push your code using SSH (more reliable than HTTPS token)

set -e

echo "╔══════════════════════════════════════════════════════════════════════════════╗"
echo "║          PUSHING AGENTIC AI LOAN APPROVAL SYSTEM TO GITHUB (SSH)            ║"
echo "╚══════════════════════════════════════════════════════════════════════════════╝"
echo ""

# Configuration
USERNAME="arigiveeraramakrishna-rgb"
REPO="GENAI-Capstone"
EMAIL="arigiveeraramakrishna@gmail.com"

echo "📋 Configuration:"
echo "   Repository: $REPO"
echo "   Username: $USERNAME"
echo "   Email: $EMAIL"
echo ""

# Check SSH key exists
echo "🔐 Checking SSH key..."
if [ ! -f ~/.ssh/id_ed25519 ]; then
    echo "❌ SSH key not found at ~/.ssh/id_ed25519"
    echo ""
    echo "Please generate SSH key first:"
    echo "  ssh-keygen -t ed25519 -C \"$EMAIL\" -f ~/.ssh/id_ed25519 -N \"\""
    echo ""
    echo "Then add it to GitHub:"
    echo "  https://github.com/settings/keys"
    exit 1
fi
echo "   ✅ SSH key found"
echo ""

# Test SSH connection
echo "🔗 Testing SSH connection to GitHub..."
if ssh -T git@github.com 2>&1 | grep -q "successfully authenticated"; then
    echo "   ✅ SSH connection successful"
else
    echo "   ⚠️  SSH connection test output:"
    ssh -T git@github.com || true
fi
echo ""

# Configure git
echo "🔧 Configuring Git..."
git config user.name "Veera Ramakrishna Arigi"
git config user.email "$EMAIL"
echo "   ✅ Git configured"
echo ""

# Update remote to SSH
echo "🔗 Updating remote to SSH..."
git remote remove origin 2>/dev/null || true
git remote add origin git@github.com:$USERNAME/$REPO.git
echo "   ✅ Remote updated"
echo ""

# Show git status
echo "📊 Local repository status:"
git log --oneline -2
echo ""

# Attempt push
echo "🚀 Pushing to GitHub..."
echo "   Repository: git@github.com:$USERNAME/$REPO.git"
echo ""

if git push -u origin main 2>&1; then
    echo ""
    echo "╔══════════════════════════════════════════════════════════════════════════════╗"
    echo "║                    ✅ SUCCESS! CODE PUSHED TO GITHUB                        ║"
    echo "╚══════════════════════════════════════════════════════════════════════════════╝"
    echo ""
    echo "🎉 Your capstone project is now live on GitHub!"
    echo ""
    echo "📍 View your repository:"
    echo "   https://github.com/$USERNAME/$REPO"
    echo ""
    echo "📦 Contents pushed:"
    echo "   • 55 files (10,900+ lines of code)"
    echo "   • 4 agents + 4 MCP servers"
    echo "   • FastAPI backend + Streamlit UI"
    echo "   • 50+ test cases"
    echo "   • 25+ documentation files"
    echo "   • Capstone evaluation report (8.5/10)"
    echo ""
    echo "✨ Next steps:"
    echo "   1. Check https://github.com/$USERNAME/$REPO"
    echo "   2. Verify all files are present"
    echo "   3. Submit for evaluation"
    echo ""
else
    echo ""
    echo "❌ Push failed! Troubleshooting steps:"
    echo ""
    echo "Issue 1: SSH key not added to GitHub"
    echo "  → Go to: https://github.com/settings/keys"
    echo "  → Add your SSH public key"
    echo "  → Public key location: ~/.ssh/id_ed25519.pub"
    echo "  → Run: cat ~/.ssh/id_ed25519.pub (to see your key)"
    echo ""
    echo "Issue 2: SSH connection not working"
    echo "  → Test: ssh -T git@github.com"
    echo "  → Expected: Hi $USERNAME! You've successfully authenticated..."
    echo ""
    echo "Issue 3: Repository access denied"
    echo "  → Check: https://github.com/$USERNAME/$REPO"
    echo "  → Make sure you have access to this repository"
    echo ""
    echo "Issue 4: Need help?"
    echo "  → See: SSH_SETUP_FOR_GITHUB.md"
    echo ""
    exit 1
fi
