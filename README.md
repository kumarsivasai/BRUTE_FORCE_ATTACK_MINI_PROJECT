# Brute-Force Attack on Password  Mini Project

## **Project Overview**
This mini project demonstrates a **safe and legal brute-force attack** on local user passwords using Python.  
The project is designed **for educational purposes only** and simulates how brute-force attacks work,  
emphasizing the importance of strong passwords and ethical hacking practices.


## **Project detailed view with Screenshot**
For a visual demonstration of the brute-force attack simulation, click [Here to see more information](https://kumarsivasai.github.io/Tools/BRUTE_FORCE_ATTACK).





## **Project Structure**

```
BRUTE_FORCE_ATTACK/
│
├── code.py # Python code for brute-force simulation
├── password.txt # Stores usernames and actual passwords
├── wordlist.txt # Stores possible password guesses
├── requirements.txt # Lists required dependencies
├── report.md # Step-by-step process with screenshots
└── README.md # Project documentation and report
```


## **How the Project Works**
1. The script reads all **usernames and passwords** from `password.txt`.  
2. It asks the user to **enter a username**.  
3. If the username exists, the script will try each password from `wordlist.txt` until it finds a match.  
4. It prints:
   - Failed attempts (`[-] Tried`)  
   - The successful password when found (`[+] Password found`)  
   - The total number of attempts  
   - The total time taken for the attack.  
5. If the password is not found in the wordlist, it reports failure.






## Installation & Running


1. Clone the project from github:
   ```bash
   git clone https://github.com/kumarsivasai/BRUTE_FORCE_ATTACK_MINI_PROJECT.git
   ```


2. Install dependencies in your main Folder:
   ```bash
   pip install -r requirements.txt
   ```



3. List the files :
   ```bash
   tree
   ```
   

4. output may be like this :
   ```bash
   ├── brute_force.py
   ├── password.txt
   └── wordlist.txt

   1 directory, 3 files
   ```


5. next run the file:
   ```bash
   python3 brute_force.py
   ```

6. Then enter the username:
   ```
   enter the username : arjunkumar
   ```
7. output may like this:
   ```
   [+] Username: arjunkumar
   [+] Password found: 7ZGP(W7dp%X4@(Cfjw[r in 89 attempts
   Time taken: 0.0 seconds
   ```                     


## **Files in the Project**
1. **`code.py`**  
   - Contains the Python code that simulates the brute-force attack.  
   - Reads usernames and passwords from `password.txt`.  
   - Tries password guesses from `wordlist.txt` for the given username.


2. **`password.txt`** *(to be created by the user)*  
   - Stores the actual usernames and passwords in the format:
     ```
     username:password
     ```

3. **`wordlist.txt`** *(to be created by the user)*  
   - Stores a list of possible password guesses.  
   - Each line contains a single password.  


---

4. **`requirements.txt`**  
   - This file contains dependencies required to run the project.  
   - Since this project uses only Python's built-in libraries, it can simply specify the Python version:
     ```
     python>=3.8
     ```


## **Disclaimer**
- This project is **for educational purposes only**.  
- Do **NOT** use this code on unauthorized systems or accounts.  
- Practicing brute-force attacks on others' devices or accounts **without permission is illegal**.  
- The author of this script is **not responsible** for any misuse or damages caused by using this script.  
- **Use it  your own risk.**





## **Conclusion**

This project successfully demonstrates the brute-force technique in a **safe and controlled environment**.  
It highlights why users must create **strong and unique passwords** to protect their accounts from being compromised.



## **Final Notes**
- Before running, ensure you have Python 3 installed.  
- This project requires **no external libraries** — it works out of the box.  
- For academic purposes, include this README, the script, and supporting files (`password.txt` and `wordlist.txt`) in the final submission folder.