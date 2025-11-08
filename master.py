import subprocess

# List of scripts to run with their respective interpreters
scripts_to_run = [
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\public.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\publicImage.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\pointsLines.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\playerScrape.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\ncaabPointsProp.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\astLines.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\ncaabAstProps.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\ncaabAstImage.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\rebLines.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\ncaabRebProps.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\ncaabRebImage.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\ncaabPtsImage.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\atsHome.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\atsAway.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\atsImage.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\firsthlines.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\firsthstats.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\firsthalfimage.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\nov1.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\scrapev4.py"),
    ("python", "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\ncaabCover.py")
]

# Run each script
for interpreter, script in scripts_to_run:
    try:
        subprocess.run([interpreter, script], check=True)
        print(f"{script} ran successfully")
    except subprocess.CalledProcessError as e:
        print(f"Error occurred while running {script}: {e}")
