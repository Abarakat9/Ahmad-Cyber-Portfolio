# Tor Browser Anonymity

**Tool:** Tor Browser | **Topic:** anonymity and IP attribution

Tor sends your traffic through three volunteer relays before it reaches the site, so the site only sees the last relay (the exit node) instead of you.

## What I did

I checked my public IP on an IP lookup site in Chrome and Edge, then did the same thing in Tor Browser and compared the results.

## What I found

In Chrome and Edge the site pinned me to my real ISP (Google Fiber) in Kansas City. I blurred the actual address.

![Real IP lookup in Chrome showing Kansas City](images/real-ip-chrome.jpg)
*Normal browser: my real ISP and city are exposed*

In Tor Browser the same site showed a totally different address belonging to a hosting provider in Norway, and even flagged it as a VPN. Nothing about my real location came through.

![Tor exit node in Norway](images/tor-exit-norway.jpg)
*Tor Browser: the site only sees the exit node*

HTTPS alone didn't hide anything. HTTPS encrypts the content, but the site still sees exactly where the connection comes from.

## Takeaway

For a SOC, a login from a Tor exit node means the source IP tells you nothing about who the user really is. That's why a lot of orgs flag or block known Tor exit IPs on sensitive logins.
