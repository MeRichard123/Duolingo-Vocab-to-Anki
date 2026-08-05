import json

def load_json_file(file_path):
    try:
        with open(file_path, 'r') as file:
            data = json.load(file)
        return data
    except FileNotFoundError:
        print(f"Error: The file {file_path} was not found.")
        return None
    except json.JSONDecodeError:
        print(f"Error: The file {file_path} is not a valid JSON file.")
        return None

def swap_values_and_keys(dictionary):
    if not isinstance(dictionary, dict):
        print("Error: Input is not a dictionary.")
        return None
    return {value: key for key, value in dictionary.items()}

all_vocab = load_json_file('./vocabulary.json')
current_deck = load_json_file('./current.json')
current_deck = swap_values_and_keys(current_deck)

def filter_vocab_for_words_not_in_current_deck(vocab, current_deck):
    if vocab is None or current_deck is None:
        return None
    return {word: definition for word, definition in vocab.items() if word not in current_deck}

print(len(all_vocab))

new_vocab = filter_vocab_for_words_not_in_current_deck(all_vocab, current_deck)

print(len(new_vocab))

def convert_to_csv(dictionary, file_path):
    if not isinstance(dictionary, dict):
        print("Error: Input is not a dictionary.")
        return
    try:
        with open(file_path, 'w') as file:
            for key, value in dictionary.items():
                file.write(f"{key};{str(value)}\n")
        print(f"CSV file created at {file_path}")
    except Exception as e:
        print(f"Error writing to CSV file: {e}")

convert_to_csv(new_vocab, './new_vocab.csv')