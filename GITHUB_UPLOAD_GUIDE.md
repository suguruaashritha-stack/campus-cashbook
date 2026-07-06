# GitHub Upload Guide

This guide explains how to upload the Campus Cashbook project to GitHub.

## 1. Check Project Files

Recommended files to upload:

```text
index.html
first.py
requirements.txt
README.md
poster.html
GITHUB_UPLOAD_GUIDE.md
PYTHON_REPORT_GUIDE.md
```

Optional files:

```text
student_expenses.csv
```

Upload `student_expenses.csv` only if you want to include sample expense data. Do not upload it if it contains personal data.

Avoid uploading:

```text
__pycache__/
*.log
streamlit-*.log
run_streamlit.ps1
```

## 2. Create a GitHub Repository

1. Go to GitHub.
2. Click the plus button or New repository.
3. Repository name suggestion:

```text
campus-cashbook
```

4. Add a short description:

```text
A student expense tracker with monthly analytics, budget tracking, pie charts, and spending trends.
```

5. Choose Public or Private.
6. Do not add another README if your local folder already has `README.md`.
7. Click Create repository.

## 3. Upload Using Git Commands

Open PowerShell or terminal in this project folder:

```powershell
cd "C:\Users\sandeeps\OneDrive\Desktop\python"
```

Check current status:

```powershell
git status
```

Add the project files:

```powershell
git add index.html first.py requirements.txt README.md poster.html GITHUB_UPLOAD_GUIDE.md PYTHON_REPORT_GUIDE.md .gitignore
```

Commit the files:

```powershell
git commit -m "Add Campus Cashbook expense tracker project"
```

Connect the local project to GitHub:

```powershell
git remote add origin https://github.com/YOUR_USERNAME/campus-cashbook.git
```

Push the project:

```powershell
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username.

## 4. If Remote Already Exists

If Git says remote origin already exists, check it:

```powershell
git remote -v
```

If it points to the wrong repository, update it:

```powershell
git remote set-url origin https://github.com/YOUR_USERNAME/campus-cashbook.git
```

Then push again:

```powershell
git push -u origin main
```

## 5. Upload Without Git Commands

If you do not want to use terminal:

1. Open your GitHub repository.
2. Click Add file.
3. Click Upload files.
4. Drag these files into GitHub:

```text
index.html
first.py
requirements.txt
README.md
poster.html
GITHUB_UPLOAD_GUIDE.md
PYTHON_REPORT_GUIDE.md
```

5. Add commit message:

```text
Add Campus Cashbook project
```

6. Click Commit changes.

## 6. Enable GitHub Pages for Browser Version

GitHub Pages lets others open your `index.html` directly as a website.

1. Open your repository on GitHub.
2. Go to Settings.
3. Go to Pages.
4. Under Build and deployment, choose:

```text
Source: Deploy from a branch
Branch: main
Folder: /root
```

5. Click Save.

After a short time, GitHub will give you a website link like:

```text
https://YOUR_USERNAME.github.io/campus-cashbook/
```

## 7. Good Repository Description

Use this in the GitHub About section:

```text
Campus Cashbook is a student expense tracker that records daily expenses, calculates monthly analytics, shows category-wise spending, and visualizes trends using charts.
```

## 8. Suggested Topics

Add these repository topics:

```text
expense-tracker
student-project
streamlit
pandas
matplotlib
html-css-javascript
budget-tracker
data-visualization
```

## 9. Final Checklist

- README is clear.
- Project runs in browser using `index.html`.
- Python version runs using `streamlit run first.py`.
- Requirements file is included.
- Personal expense data is removed or anonymized.
- Logs and cache files are ignored.
- GitHub Pages is enabled if you want a live website.

