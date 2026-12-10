# Python-Keylogger

## **Overview/Objective**

A keylogger is a type of malware or malicious software that is used to capture keyboard keytrokes and output them to a text file. Attackers tend to use keyloggers for capturing sensitive information such as login credentials. 

In this project, I plan to create a Python keylogger and demonstrate how it can be used for malicious actions, this is for educational purposes only. The outcome of this project will result in a working keylogger coded in Python. I am demonstrating this to show how Python can be used create a tool in the context of cybersecurity and to learn how these tools can be created with a programming language.

## **Tools** **& Technologies Utilized**

VSCode, Python, python-pip, and python-pynput.

## **Steps Taken** **to Achieve Objective**

To create the keylogger, I followed a YouTube tutorial to learn how to create a simple keylogger in Python and added a few modifications. As I followed the tutorial, I carefully examined each line of code to understand what it's doing. Below is a screenshot of the 16 lines of code.

<img width="672" height="369" alt="Keylogger code" src="https://github.com/user-attachments/assets/fe48160f-e123-44f4-a78d-073cf44cd42f" />

Next, I needed to confirm that the script works. To demonstrate this, I ran the script and typed in "password123" as a sample password that someone might type in to log into a personal account. It is worth noting that any sort keystrokes are captured, regardless of what program the user is using or where they are typing.

<img width="764" height="361" alt="Running the script" src="https://github.com/user-attachments/assets/5e88d62b-a99b-4c6e-b922-f880893f7fe6" />

Finally, I needed verify that the script successfully outputs keystrokes to a text file. In the screenshot below, it shows that the script created a text file called "keyfile.txt" automatically and outputted the captured password to it. 

<img width="622" height="128" alt="Captured Password" src="https://github.com/user-attachments/assets/2d556862-4074-4a00-a56c-8cb6765134e0" />

## **What I Learned & Challenges Overcome**

From this project, I learned how a keylogger can be created with the Python programming language. This also expanded my knowledge on Python as well as I learned what each line of code exactly does and how it contributes to the keylogger's functionality.

Majority of the challenges I faced while doing this project was setting up the required tools and using them as I don't have much experience with them. For example, I had to switch from Wayland to X11 as Wayland prevented the capture of keystrokes.

## **Results/Conclusion**

In conclusion, I was able to successfully create a working Python keylogger and demonstrate it. This project was important as it helped me learn more about Python, how malware like keyloggers can be created with Python, and how they work from a code perspective. 

## **Sources**

- https://www.youtube.com/watch?v=mDY3v2Xx-Q4
