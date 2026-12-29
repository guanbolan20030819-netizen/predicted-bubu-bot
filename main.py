import os,shutil
# Sandbox entry: deterministic, no network. Copies bind receipt to /output.
src=os.path.join(os.path.dirname(os.path.abspath(__file__)),"PREDICTED.json")
if os.path.exists(src):
    os.makedirs("/output",exist_ok=True)
    shutil.copyfile(src,"/output/PREDICTED.json")
