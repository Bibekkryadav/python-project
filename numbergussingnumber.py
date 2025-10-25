import random
a=random.randint(1,100)
while True:
 try:
  guess=int(input('Enter a number between 1 and 100:'))
  if guess< a:
     print('to low')
  elif guess> a:
       print('to high')
  else:
      print('congrats you are correct')
      break
 except ValueError:
   print('please enter a correct variable:')