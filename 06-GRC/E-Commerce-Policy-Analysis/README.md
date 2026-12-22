# E-commerce security policy analysis

Original academic work by Ahmad Barakat. Text export, with formatting normalized. Historical references and claims are retained as coursework, not current assurance statements.

Ahmad Barakat | ITEC 454 | IT Security Law and Policy Analysis

Keeping E-Commerce Safe

The safety of being able to purchase whatever you like online without any worry of your information being stolen by an outside party is an essential in the cyber security sector. In today’s digital age, millions of people shop online daily, trusting that their financial and personal data will stay secure. It is scary that someone could get your credit card information during checkout as you purchase something you’ve wanted for so long. This is where cryptography, the science of secure communication, plays a large role in protecting E-commerce transactions. It’s like a digital lock and key that keeps transactions private and safe. We’ll explore a few things like how cryptography is crucial for online shopping, digital signatures for proof, a real cyberattack and how it could have been stopped. 
As online shopping continues to grow, so do the methods of cyber attacks and threats, making strong robust cryptographic systems more important than ever. Encryption protocols like digital certificates, and digital signatures safeguard sensitive data, and help verify identities and create a sense of trust between the consumer and the online provider. We will explore the importance of cryptography in online shopping, how digital signatures can provide authenticity and non-repudiation, and take a look at a real world cyber attack that could have been prevented with proper cryptographic measures.

Cryptography in E-Commerce

Benefits:
* Hiding data - Encryption scrambles credit card number so that hackers can’t read into the code during transmission. This means that even if hackers intercept the data, they still can’t understand or use it. 
Example: When you purchase something on Amazon, your credit card details are protected using SSL/TLS encryption, which blocks attackers from seeing your actual card number even if they somehow eavesdrop on the connection.
* Prevents tampering - No one can change the order details while in transaction, this includes items, prices, and shipping address. With cryptographic hashing these details cannot be altered while the data is being sent from the buyer to the seller. Even trying to change a single letter the system will be able to detect such a change. 
Example: If a hacker tries to change the price of a product while it’s being sent to the payment processing, the system will detect the transaction hash isn’t the same as the original, so the transaction will ultimately be rejected.
* Identity verification - Digital signatures and certificates confirm that a person is really who they are in online checkout.This prevents scammers from setting up fake stores to look real. This can trick many people into thinking they’re logging into their banking account and can end up giving their personal data to a cyberhacker who is then able to exploit that. 
Example: When you log into PayPal, the browser checks for a valid digital certificate issued to the real site. If the certificate is forged or missing, the browser will warn you before you continue.
* Stopping Denials - Digital signatures can also prove that a transaction occurred, making it hard for a seller or a buyer to deny their actions later. 
Example: If a seller tries claiming that they never received an order, the cryptographic log and digital receipt with timestamps can prove that the transaction occurred and was acknowledged by the seller. 
Challenges:
* Legal gray area - While encryption protects individuals during online transactions, it also creates controversy when governments ask for backdoor access for criminal investigations. 
Example: In the FBI vs Apple case (2016), the FBI demanded Apple to unlock an iPhone linked with a terrorist. Apple refused and argued that creating a backdoor would compromise the security of all users, which ultimately created a huge debate over privacy and national security.
* Performance trade-off - Strong encryption slows down transaction when there are multiple layers involved.This can be frustrating for online shoppers
Example: An online store using high-level encryption without optimized servers may experience delays during peak traffic, causing customers to leave their carts without completing the transaction.
* Key management - Losing or leaking encryption keys can be very detrimental. If the key is lost or stolen, the encrypted data becomes inaccessible or exposed.
Example: In an attack on the software company Kaseya. Attackers encrypted user files and held them hostage, while the company needed the decryption key.
* Future threats - Quantum computers have the potential to overwhelm today’s encryption. If quantum computing becomes powerful and accessible enough, the foundational encryption methods we use in online shopping could become useless.
Example: RSA encryption could be broken in minutes by a quantum computer using Shor’s algorithm. This is why big companies like Google are working on post-quantum cryptography, with new algorithms to defend against quantum attacks.

Digital Signatures & Certificates

Digital signature is like a wax seal on a letter, where it proves who sent it and that it hasn’t been passed around or interfered with. Signing creates a unique fingerprint (hash) of the order and locks it with the private key. To verify a signature, you must use the seller’s public key to unlock it, if the fingerprint matches, then the message is authentic. 
Digital certificates are important because they act as a digital passport, issued by a trusted authority. These certificates stop fake websites, without them, scammers can pretend they’re amazon or paypal or even your bank. There are also laws that require certificates for securing payments in the PCI DSS. If a website has a fake or an expired certificate, the browser will warn you.

Legal and Policy Considerations

Industries can have different security needs, where a bank needs to secure credit cards, and healthcare where they have to protect patient data. Let's take a look at how the encryption laws work in these industries, and a few examples of each.
1. Banking
* PCI DSS requires strong encryption for credit card data
* Problem: Banks have to balance privacy with government surveillance demands
*  In 2016, the FBI tried to force Apple into unlocking a terrorist’s phone which created a huge argument for company access controls (2016).
2. Healthcare
* HIPAA  requires patient records to be encrypted to prevent leaks
* Older hospitals would have many breaches due to lack of encryption
* A ransomware attack hit a major hospital company in 2023, locking patient records until a certain amount was paid.
3. Government
* The U.S. requires FIPS 140-2 encryption for federal systems
* Certain laws force tech companies to build backdoors for police, but hackers are also able to exploit them

Case Study: Real Estate Wealth Network 

In December of 2023, one of the largest leaks in U.S. history took place, a New York based real estate education platform, Real Estate Wealth Network, exposed over 1.5 million records to the public (2024). The data included property history, names, addresses, phone numbers. This property ownership data exposed large social media names like Floyd Mayweather, Kylie Jenner, and many more.

Cause: 
The database was completely unprotected, they didn’t use passwords, encryption or access control mechanisms, essentially leaving the door wide open to anyone who came across the data. The database which was hosted on the publicly accessible server was not configured properly. Where normally, these servers should have strict permissions settings and protocols by default or during setup. In this case, the Real Estate Wealth Network platform failed to take even the most basic steps in database security.

Impact of the Breach

* Risk of Identity Theft - cyber criminals could impersonate homeowners for fraud 
* Celebrity Targeting  - High net worth individuals faced heightened social engineering risk, where hackers could have used their information to manipulate others into letting them do more than they should be allowed. 
* Legal Damage - Real Estate Wealth Network could face lawsuits or regulatory fines for their negligence
* Financial Fraud - Mortgages and taxes could be used for scam as cyberhackers can access a lot of detail for any individual through these means

Mitigation: 
* Encryption at rest and in transit - AES-256 encryption should have been applied to all store data.
* TLS for Data Transfers - Ensures secure communication between servers
* Access control and authentication:
 - Implementing role-based access (RBAC) - controls limits database access to authorized users only. 
- Multi-Factor Authentication (MFA) - To prevent unauthorized logins even if passwords leak.
* Data masking and tokenization - Tokenization replaces real data with random tokens, this is essentially for payment processors to use for credit cards, as well as partial data redaction to display only the last 4 digits of social security number or tax ID.
* Digital signatures - signed audit trails - cryptographic logs that prove if and when the data was accessed or modified.
References

Kharpal, A. (2016, March 29). Apple vs FBI: All you need to know. CNBC. https://www.cnbc.com/2016/03/29/apple-vs-fbi-all-you-need-to-know.html 
Chin, K. (2024, December 30). Biggest data breaches in US history (updated 2025): Upguard. RSS. https://www.upguard.com/blog/biggest-data-breaches-us
