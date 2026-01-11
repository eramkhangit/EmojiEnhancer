"""
Emoji enhancer for messages :

Create a python script that takes a message and add emoji in after a specific keyword to make it more expressive.

Your program should :
1- Ask the user to input message
2- Add emojis after certain keywords like ("happy", "love", "sad" etc)
3- Print the updated message with emoji

Example :
Input : I love code and drink tea when I'm happy.

3- Print updated message with emoji

Bonus : 
- Make it case-insensitive
- handle punctuation and commas.

"""
# dictionary of emoji
emoji_map = {
    "happy": "😊",
    "love": "❤️",
    "sad": "😢",
    "angry": "😠",
    "excited": "🤩",
    "tired": "😴",
    "coffee": "☕",
    "code": "💻",
    "tea": "🍵"
}

# take user statement
user_msg = input("What's your message ? ").strip()

updated_msg = []

for p in ".,!?":
  user_msg = user_msg.replace(p," ")

# process each word
for word in user_msg.split(" "):
#   cleaned_word = word.lower().strip(".,!?") [Other method]
  cleaned_word = word.lower()
  print("cleaned :", cleaned_word)
  emoji = emoji_map.get(cleaned_word, "")
  if emoji:
    updated_msg.append(f'{word} {emoji}')
  else:
    updated_msg.append(f'{word}')
    
print(" "*20)       
print(" ".join(updated_msg))