# Sort to Sell Mudae character

A python script that interactively asks whether you want to keep a character from the inventory or sell it. 

## How to use?

1. **Provide characters:** Input a list of Mudae characters you want to review.
2. **Choose to keep or sell:** The script retrieves and displays each character's image. Then you are prompted to either keep or sell it. With 'k' you add it to the list for characters to sell and with 's' to the other.
3. **Copy generated commands**

## Requirements
- Python
- Firefox or Chrome
- Libraries: pillow, selenium, requests. One can install them with the command bellow. On externally managed environments (like Arch Linux), they are installed differently.

## How to run?

Firstly, install it with:
```bash
git clone https://github.com/Bogo25/SSM
cd SSM
pip install selenium pillow requests
```

And run it with:
```bash
python main.py
```
