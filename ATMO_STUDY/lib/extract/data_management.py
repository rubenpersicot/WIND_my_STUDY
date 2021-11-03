import os, shutil
import subprocess
from extract_parameters import *


def extract_data_base():
    subprocess.call(str.split(
        "7za x -y " +
        str(archive_path) +
        " -o" +
        str(path_temp_database)
    ))


def delete_data_base():
    folder = str(path_temp_database)
    for filename in os.listdir(folder):
        file_path = os.path.join(folder, filename)
        try:
            if os.path.isfile(file_path) or os.path.islink(file_path):
                os.unlink(file_path)
            elif os.path.isdir(file_path):
                shutil.rmtree(file_path)
        except Exception as e:
            print('Failed to delete %s. Reason: %s' % (file_path, e))

