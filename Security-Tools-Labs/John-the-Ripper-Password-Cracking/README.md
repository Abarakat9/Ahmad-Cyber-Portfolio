# John the Ripper Password Cracking

**Tool:** John the Ripper (jumbo, Windows) | **Topic:** password strength

John the Ripper recovers passwords from hashes by hashing guesses and checking for a match. The file I attacked, `hackme.txt`, is a practice file of old DES crypt hashes, not real accounts.

## What I did

I started with a dictionary attack using John's default `password.lst` wordlist:

```
john.exe --wordlist=password.lst hackme.txt
```

John detected the hash type (descrypt), loaded 584 hashes and started cracking right away.

![Dictionary attack results](images/john-dictionary-attack.jpg)
*Dictionary attack: 13 passwords cracked in under a second (results blurred)*

Then I let it run in its default mode, which works through wordlist rules and then incremental brute force.

![Incremental run results](images/john-incremental-run.jpg)
*The longer run kept cracking: 73 passwords in under a minute (results blurred)*

## What I found

Common words and short letter-plus-number combos fell almost instantly. Anything that's only letters or only numbers didn't stand a chance.

## Takeaway

This is why password policy and hashing choice matter. Old unsalted or weak hashes plus common passwords crack in seconds, so length, complexity, MFA and modern hashing (bcrypt, Argon2) are what actually slow an attacker down.
