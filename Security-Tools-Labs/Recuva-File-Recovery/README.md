# Recuva File Recovery

**Tool:** Recuva 1.54 | **Topic:** file recovery and forensics

Recuva scans a drive for files that were deleted but not yet overwritten, and tries to bring them back. It works on hard drives, USB drives and memory cards.

## What I did

I ran Recuva against my own drive to see what deleted files it could still find.

## What I found

The quick scan listed a pile of deleted files, mostly browser cache and old program files. It fully recovered one file and partly recovered another.

![Recuva first scan](images/recuva-first-scan.jpg)
*First scan: 2 files recovered, 1 fully and 1 partly*

A second run with every file selected took about 50 seconds. It partly recovered one file and skipped the other 119,647. The free version wouldn't let me open the recovered files without upgrading.

![Recuva deeper scan](images/recuva-deep-scan.jpg)
*Second run: 1 file partly recovered, 119,647 skipped*

## Takeaway

Deleted doesn't mean gone. This is the other side of the Eraser lab: forensics teams use recovery tools like this to pull back evidence, and it's why drives need a proper wipe before they're reused or thrown out.
