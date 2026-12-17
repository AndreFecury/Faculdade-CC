import os
import shutil



if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pythoncoiso")):
    shutil.rmtree(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pythoncoiso"))
    print("O arquivo existe")
else:
    print("O arquivo nao existe")