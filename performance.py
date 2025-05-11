import json
from deepdiff import DeepDiff

import os

def compare_json_files(file1, file2):
    with open(file1, 'r') as f1, open(file2, 'r') as f2:
        data1 = json.load(f1)
        data2 = json.load(f2)

    diff = DeepDiff(data1, data2, ignore_order=True, get_deep_distance=True)
    return diff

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
            