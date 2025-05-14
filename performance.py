import json
from deepdiff import DeepDiff

import os

def compare_json_files(file1, file2):
    try:
        with open(file1, 'r') as f1, open(file2, 'r') as f2:
            data1 = json.load(f1)
            data2 = json.load(f2)
        diff = DeepDiff(data1, data2, ignore_order=True, get_deep_distance=True)
        return diff
    except json.JSONDecodeError as e:
        print(f"Erreur de décodage JSON dans {file1} ou {file2}: {e}")
        return None
    except FileNotFoundError:
        print(f"Erreur : Fichier non trouvé ({file1} ou {file2})")
        return None

def print_diff(diff):
    if not diff:
        print("The JSON files are identical.")
    else:
        print("Differences found:")
        for key, value in diff.items():
            print(f"{key}: {value}")

def compare_models(*args):
    json_list = []

    for json in args:
        json_list.append(json)
    
    distance = [[0 for i in (range(len(json_list)))] for i in (range(len(json_list)))]
    for i in range(len(json_list)):
        for j in range(len(json_list)):
            if (i != j):
                distance[i][j] = compare_json_files(json_list[i], json_list[j]).get('deep_distance', None)
    print(distance)

def test_results(results_directory, test_directory):
    test = os.fsencode(test_directory)
    results = os.fsencode(results_directory)

    for test_file in os.listdir(test):
        test_file_path = os.path.join(test, test_file)
        results_file_path = os.path.join(results, test_file)

        if os.path.isfile(test_file_path) and os.path.isfile(results_file_path):
            diff = compare_json_files(test_file_path, results_file_path)
            print_diff(diff)
        else:
            print(f"File {test_file} not found in results directory.")
            
def compare_json_files_in_directory(directory1, directory2):
    moy = 0
    n=0
    for filename in os.listdir(directory1):
        file1 = os.path.join(directory1, filename)
        file2 = os.path.join(directory2, filename)
        if os.path.isfile(file1) and os.path.isfile(file2):
            diff = compare_json_files(file1, file2)
            if diff is not None:  # Vérifier si diff n'est pas None
                print_diff(diff)
                print(f"File: {filename}")
                moy += diff.get('deep_distance', 0)
                n += 1
            else:
                print(f"Ignorer le fichier {filename} en raison d'une erreur de traitement JSON.")
    
    print(f"Average distance: {moy/n if n > 0 else 0}")
    return moy/n if n > 0 else 0

compare_json_files_in_directory('/home/edepoix/Documents/TPS/PI-Signaletique/signaletique/tests/results InternVL/siemens', '/home/edepoix/Documents/TPS/PI-Signaletique/signaletique/tests/Siemens test')
