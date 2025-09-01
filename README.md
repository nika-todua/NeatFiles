# 📂 File Organizer

A **fast and simple Python script** to automatically organize files by extension in any directory.  
It moves all files into subfolders named after their file extensions (e.g., `.jpg` → `JPG/`) while **ignoring existing folders**.

This is perfect for cleaning up messy directories such as **Desktop**, **Downloads**, or project folders.

---

## ✨ Features

- ✅ Organizes files into folders by their extensions  
- ✅ Skips existing directories (does not move folders)  
- ✅ Automatically handles duplicate file names (`file.txt`, `file (1).txt`, `file (2).txt`)  
- ✅ Works on **Windows, Linux, and macOS**  
- ✅ Supports `.lnk` (shortcuts) and all file types  
- ✅ Fast execution for directories with many files  

---

## 🚀 How to Use

### 1. Clone this repository

```bash
git clone https://github.com/nika-todua/NeatFiles.git
cd NeatFiles
```
### 2. Enter the folder path

```bash
Enter the full path of the directory: C:\Users\John\Desktop
```
### 📂 Example
Before running:
```bash
Desktop/
  photo.jpg
  doc1.pdf
  shortcut.lnk
  notes.txt
```
After running:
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