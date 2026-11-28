# Sort to Sell Mudae character

A python script that interactively asks whether you want to keep a character from the inventory or sell it. 

## How to use?

1. **Provide characters:** Input a list of Mudae characters you want to review.
2. **Choose to keep or sell:** The script retrieves and displays each character's image. Then you are prompted to either keep or sell it. With 'k' you add it to the list for characters to sell and with 's' to the other.
3. **Copy generated commands**\

\*There is a chance you get an error when trying to display an image. In most cases, this happens
because Mudae doesn't allow you to access pages that are rated 18+ without an account.\
\**Images are resized so that they fit in the console. I believe it should work on windows too.
## Requirements
- Python
- Firefox or Chrome
- Libraries: pillow, selenium, requests. One can install them with the command bellow. ***On externally managed environments (like Arch Linux), they are installed differently.

## How to run?

Firstly, one needs to download it and it's libraries. On **Linux**, you could do it like this***:
```bash
git clone https://github.com/Bogo25/SSM
cd SSM
pip install selenium pillow requests
```

And run it with:
```bash
python main.py
```
On **Windows**, download the zip, extract it and run **run.bat**
<img width="1280" height="910" alt="image" src="https://github.com/user-attachments/assets/3f64bf7c-868b-4ba3-94e8-bae6e570ba8b" />

