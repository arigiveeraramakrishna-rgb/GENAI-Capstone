# SSH Key Setup for GitHub Push

## ✅ SSH Key Generated Successfully!

Your SSH key has been generated on your machine:
```
~/.ssh/id_ed25519 (private key - keep secret!)
~/.ssh/id_ed25519.pub (public key - share with GitHub)
```

## 🔑 Your Public SSH Key

Copy this entire key:

```
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIGda9/SZuSpgUfdM6OOqKliA3666jtEKcUb2Hsa+uosN arigiveeraramakrishna@gmail.com
```

## 📋 Add SSH Key to GitHub (3 Steps)

### Step 1: Go to GitHub SSH Settings
1. Open: **https://github.com/settings/keys**
2. Or click: GitHub Profile → Settings → SSH and GPG keys

### Step 2: Add New SSH Key
1. Click: **"New SSH key"** button
2. Title: `Linux Dev Machine` (or any name)
3. Key type: **Authentication Key**
4. Paste the SSH key (the entire `ssh-ed25519 AAAA...` line above)
5. Click: **"Add SSH key"**

### Step 3: Verify & Test
1. GitHub may ask for password confirmation
2. Enter your GitHub password if prompted
3. Done!

## 🚀 Push to GitHub with SSH

Once you've added the SSH key to GitHub, run:

```bash
cd /home/ubuntu/Desktop/GenAI/loan-project

# First time setup - add SSH remote
git remote remove origin
git remote add origin git@github.com:arigiveeraramakrishna-rgb/GENAI-Capstone.git

# Push!
git push -u origin main
```

## ✅ Verify SSH Connection Works

Before pushing, test SSH connection:

```bash
ssh -T git@github.com
```

Expected output:
```
Hi arigiveeraramakrishna-rgb! You've successfully authenticated, but GitHub does not provide shell access.
```

## 🔒 Security Notes

- Your private key (`~/.ssh/id_ed25519`) stays on your machine - NEVER share it
- Only your public key (`~/.ssh/id_ed25519.pub`) goes to GitHub
- If you lose access, you can delete the key from GitHub and generate a new one

## 📝 Full Push Command (All-in-One)

After adding SSH key to GitHub:

```bash
cd /home/ubuntu/Desktop/GenAI/loan-project
git remote remove origin
git remote add origin git@github.com:arigiveeraramakrishna-rgb/GENAI-Capstone.git
git push -u origin main
```

## ❓ Troubleshooting

### "Permission denied (publickey)"
- SSH key not added to GitHub yet
- Check: https://github.com/settings/keys
- Make sure you copied the ENTIRE key

### "Connection refused" or "Could not resolve hostname"
- Network issue
- Check internet connection
- Try: `ping github.com`

### "Key already in use"
- This key is already added to another account
- Go to: https://github.com/settings/keys
- Find and delete any existing keys
- Add your new key

---

**Once SSH key is added to GitHub, your next push will succeed!** ✅
