import os

print("Welcome to Robo Speaker 1.1")
while True:
    user_input = input("Enter what you want to speak:")
    if user_input == 'q':
        os.system(f"say 'Bye Bye'")
        break
    command = f"say {user_input}"
    os.system(command)
