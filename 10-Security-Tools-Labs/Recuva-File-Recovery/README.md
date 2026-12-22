# Recuva File Recovery

Tools: Recuva 1.54 (Windows)

I ran Recuva against my own drive to see what deleted files it could still find. Topic: file recovery and forensics.

## What Recuva does

Recuva restores deleted files from a computer, USB drives or memory cards. It can recover things like documents, photos and videos, even after they've been emptied from the Recycle Bin. The catch is that the file can't have been overwritten yet.

## What I found

### First recovery

The scan listed a pile of deleted files, mostly browser cache and old program files. I recovered two: one was fully recovered and the other was partially recovered.

![Recuva first scan](images/recuva-first-scan.jpg)
*First recovery: 2 files, 1 fully and 1 partly*

I couldn't click into the recovered files from that window. All it offered was an upgrade to Recuva Professional.

### Trying everything

Then I selected every file on the list and tried again. It took about 50 seconds, partly recovered one file, and skipped the other 119,647.

![Recuva recovery with every file selected](images/recuva-deep-scan.jpg)
*Second recovery: 1 file partly recovered, 119,647 skipped*

So a file showing up in the list doesn't mean you can get it back.

## Takeaway

Deleted doesn't mean gone. This is the other side of [Eraser](../Eraser-Secure-Deletion/): forensics teams use recovery tools like this to pull back evidence, and it's why drives need a proper wipe before they're reused or thrown out.

## Evidence handling

File recovery depends on filesystem metadata, overwrite activity and storage technology. Avoid writing recovered files back to the source disk. When formal evidence preservation is required, work from a verified forensic image.

## Interpretation

Record file name, recovery destination, condition and hash if available. Successful recovery shows residual data in that test; a failure does not establish that all copies are irrecoverable.
