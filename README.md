# 📂 NeatFiles — Smart File Organizer

**NeatFiles** is a **fast and simple Python script** that automatically organizes files in any directory.  
It sorts files by **extension**, creating corresponding folders (e.g., `.jpg` → `JPG/`) while **ignoring existing directories**.

Perfect for **cleaning up your Desktop, Downloads, or project folders**.

---

## ✨ Key Features

- 🗂️ **Automatically organizes files** by extension  
- 🚫 **Skips existing directories** (folders are not moved)  
- 🔁 **Handles duplicate file names automatically** (`file.txt`, `file (1).txt`, `file (2).txt`)  
- 💻 **Works on Windows, Linux, and macOS**  
- ⚡ **Supports all file types**, including `.lnk` shortcuts  
- ⚡ **Fast execution**, even for directories with many files  

---

## 🚀 How to Use

### 1️⃣ Clone the repository

```bash
git clone https://github.com/nika-todua/NeatFiles.git
cd NeatFiles
```
### 2️⃣ Enter the directory path

Type the full path of the folder you want to organize.  
Replace `John` with your Windows username and adjust the path to the folder you want to clean:

```bash
Enter the full path of the directory: C:/Users/YourUsername/OneDrive/Desktop
```

### 3️⃣ Example 📂
Before:
```bash
Desktop/
  photo.jpg
  doc1.pdf
  shortcut.lnk
  notes.txt
```
After:
```bash
Desktop/
  JPG/
    photo.jpg
  PDF/
    doc1.pdf
  LNK/
    shortcut.lnk
  TXT/
    notes.txt
```