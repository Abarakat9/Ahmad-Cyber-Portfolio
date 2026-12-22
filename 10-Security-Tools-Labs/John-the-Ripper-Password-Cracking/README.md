# John the Ripper Password Cracking

Tools: John the Ripper 1.9.0 (jumbo, Windows)

I ran John the Ripper against a practice file of password hashes to see how fast weak passwords fall. Topic: password strength.

John recovers passwords from hashed values by guessing: it hashes each guess and checks for a match. The file I attacked, `hackme.txt`, is a practice file of old DES crypt hashes, not real accounts.

## What I did

### Dictionary attack

I started with a dictionary attack using John's default `password.lst` wordlist, which is a list of passwords people commonly use:

```powershell
john.exe --wordlist=password.lst hackme.txt
```

John detected the hash type (descrypt), loaded 584 hashes with 127 different salts, and started cracking right away.

![Dictionary attack results](images/john-dictionary-attack.jpg)
*Dictionary attack: 13 passwords cracked in under a second (results blurred)*

### Longer run

Then I let it run in its default mode, which works through wordlist rules and then incremental brute force, and stopped it myself after 53 seconds.

```powershell
john.exe hackme.txt
```

![Incremental run results](images/john-incremental-run.jpg)
*The longer run kept cracking: 73 passwords in under a minute (results blurred)*

### Where the results go

John saves everything it cracks in a file called `john.pot`, with each hash next to its plain password. I opened it to check the results. I left that screenshot out because it's nothing but recovered passwords.

## What I found

- It shows how easily common passwords can be cracked. Common words and short letter-plus-number combos fell almost instantly.
- Passwords with only numbers or only letters aren't safe, especially short ones. That's why most companies ask for a combination of both, and most of the time a special character too.
- A dictionary attack is quick but only finds what's on the list. Brute force takes longer, but it gets to the ones that aren't.

## Takeaway

This is why password policy and hashing choice matter. Old, fast hashes plus common passwords crack in seconds, so length, complexity, MFA and modern hashing (bcrypt, Argon2) are what actually slow an attacker down.
