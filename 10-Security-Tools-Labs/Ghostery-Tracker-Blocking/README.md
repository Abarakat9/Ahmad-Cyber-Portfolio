# Ghostery Tracker Blocking

Tools: Ghostery browser extension

I installed Ghostery and visited a few different kinds of sites to compare how much each one tracks. Topic: tracking and privacy.

## What Ghostery does

Ghostery blocks trackers and advertisements, for people who want to be more careful about their web browsing. It also shows you which trackers a page is trying to load.

- **It blocks ads**, which helps protect you from clicking on malicious links disguised as advertisements on legitimate websites (malvertising).
- **It blocks trackers**, which is the main point. It keeps companies from following your movement from one website to the next.

If they can't track what you're doing, they have less to work with.

## What I found

| Site | Trackers seen | Blocked |
|---|---|---|
| cnn.com | 36 | 30 |
| microsoft.com | 13 | 12 |
| longwood.edu | 9 | 3 |

### microsoft.com

Microsoft's home page loaded 13 trackers, mostly advertising (7) and site analytics (3).

![Ghostery on microsoft.com](images/ghostery-microsoft.jpg)
*microsoft.com: 13 trackers, 12 blocked*

### cnn.com

CNN was much worse, with 36 trackers, 15 of them advertising. It had many more blocked than Microsoft, and more than the other news sites I looked at.

![Ghostery on cnn.com](images/ghostery-cnn.jpg)
*cnn.com: 36 trackers, 30 blocked*

### longwood.edu

Longwood University's site was the lightest, with 9. None were advertising: 5 were hosting, 2 site analytics and 2 utilities. That's probably why Ghostery only blocked 3.

![Ghostery on a university site](images/ghostery-university-site.jpg)
*longwood.edu: 9 trackers, 3 blocked*

## Takeaway

Most trackers are another third party's code running on the page. Fewer third parties means less data leaking about users and a smaller attack surface, including fewer chances for a malicious ad to slip through.

## Evaluation method

Compare the same page with and without tracking protection using a clean browser profile. Inspect network requests, resource categories and page functionality. Browser caching and content changes can affect comparisons.

## Limitations

Blocking trackers does not prevent all collection or fingerprinting. Review extension permissions, publisher trust and business requirements; use a layered privacy approach.
