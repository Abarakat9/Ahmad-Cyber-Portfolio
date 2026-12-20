# Eraser Secure Deletion

**Tool:** Eraser 6.2 | **Topic:** data remanence and anti-forensics

Emptying the Recycle Bin doesn't really delete a file. Windows just marks the space as free, and the data sits there until something overwrites it. Eraser overwrites that space so the file can't be recovered.

## What I did

I set up an Eraser task to wipe the unused disk space on my C: drive and ran it manually.

## What I found

The task finished "with errors." The log showed the program didn't have the permissions it needed to erase the unused space, so it has to run as administrator to wipe free space.

![Eraser task log with a permissions error](images/eraser-log.jpg)
*Eraser log: the wipe failed without admin rights*

## Takeaway

This works both ways. It's how you properly dispose of sensitive data, and it's also an anti-forensics tool. If an investigator finds Eraser or a similar wiper run on a suspect machine right before an incident, that's evidence someone was covering their tracks.
