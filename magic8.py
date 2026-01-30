# The Magic 8 Ball program can respond to any Yes or No question with a different answer each time it executes.

import random

question = input('Question:     ')

number = random.randint(1,9)

if number == 1:
  print('Magic 8 Ball:    Yes - definitely.')
elif number == 2:
  print("Magic 8 Ball:    It is decidedly so.")
elif number == 3:
  print("Magic 8 Ball:    Without a doubt.")
elif number == 4:
  print("Magic 8 Ball:    Reply hazy, try again.")
elif number == 5:
  print("Magic 8 Ball:    Ask again later.")
elif number == 6:
  print("Magic 8 Ball:    Better not tell you now.")
elif number == 7:
  print("Magic 8 Ball:    My sources say no.")
elif number == 8:
  print("Magic 8 Ball:    Outlook not so good.")
elif number == 9:
  print("Magic 8 Ball:    Very doubtful.")
else:
  print("Error.")