# Converting Duolingo Vocabulary to Anki

This repository contains a script that converts Duolingo vocabulary into a format that can be imported into Anki, a popular flashcard application.

## 1. Scrape Duolingo Vocabulary:
- Run this in the browser console while on the Duolingo vocabulary page to scrape the vocabulary data:

```javascript
const words = document.querySelectorAll(".AeY9P");

const vocab = new Map();

for (const word of words) {
    const german = word.querySelector("h3")?.textContent.trim();
    const english = word.querySelector("p")?.textContent.trim();

    if (german && english) {
        vocab.set(german, english);
    }
}

const json = JSON.stringify(Object.fromEntries(vocab), null, 2);
const blob = new Blob([json], { type: "application/json" });
const url = URL.createObjectURL(blob);

const a = document.createElement("a");
a.href = url;
a.download = "vocabulary.json";
a.click();

URL.revokeObjectURL(url);
```

## 2. Save that and export your current Anki Deck 
- File > Export 
- Select "Cards in Plain Text (*.txt)"
- Select the deck you want to export

## 3. Create a json file with the vocabulary you scraped from Duolingo
- I used `https://www.vertopal.com/` to convert the JSON to a text file, but you can also do it manually.
- Make sure you select use delimiter 
- set the key value delimiter to `\t` (tab)
- set the pair delimiter to `\n` (newline)

# 4. Run the script to convert the Duolingo vocabulary to Anki format
- Make sure you have Python installed on your system.
- Run the following command in your terminal:
```bash
python main.py
```
