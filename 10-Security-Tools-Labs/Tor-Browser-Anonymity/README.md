# Tor Browser Anonymity

Tools: Tor Browser, Google Chrome, Microsoft Edge

I checked my public IP address in normal browsers and then in Tor Browser to see what a website can really tell about where I am. Topic: anonymity and IP attribution.

Tor sends your traffic through three volunteer relays before it reaches the site, so the site only sees the last relay (the exit node) instead of you.

## What I did

I opened an IP lookup site in Chrome and Edge, then did the same thing in Tor Browser and compared the results.

## What I found

### Normal browsers

In both Chrome and Microsoft Edge, the IP address finder was able to locate me in Kansas City through my public Google Fiber IP, which is my real IP. I blurred the actual address.

![Real IP lookup in Chrome showing Kansas City](images/real-ip-chrome.jpg)
*Normal browser: my real ISP and city are exposed*

### Tor Browser

In Tor Browser, the same site showed a completely different IP address, `185.243.218.226`, in Norway.

![Tor exit node in Norway](images/tor-exit-norway.jpg)
*Tor Browser: the site only sees the exit node*

| | Chrome and Edge | Tor Browser |
|---|---|---|
| IP address | My real one (blurred) | `185.243.218.226` |
| Provider | Google Fiber | Gigahost AS, a hosting provider |
| Location | Kansas City, Missouri | Sandefjord, Norway |
| Site's message | "Your location may be exposed!" | "Looks like you're using a VPN!" |

The site guessed I was on a VPN, but Tor isn't one. A VPN sends everything through a single provider that knows who you are. Tor passes it through several relays, so no single one knows both who you are and where you're going. Either way, nothing about my real location came through.

### HTTPS doesn't mean anonymous

This proves that HTTPS doesn't give you anonymity. HTTPS encrypts the content, but the site still sees exactly which IP address the connection comes from.

## Takeaway

For a SOC, a login from a Tor exit node means the source IP tells you nothing about who the user really is. That's why a lot of orgs flag or block known Tor exit IPs on sensitive logins.

## Threat model

Tor can reduce direct network visibility of the destination and source address, but account sign-ins, downloaded files, browser changes and endpoint compromise can undermine anonymity. HTTPS still matters for end-to-end protection.

## Evaluation

Test only benign destinations; compare observed exit IP and HTTPS indicators. Record limitations and avoid representing Tor as a guarantee of anonymity.
