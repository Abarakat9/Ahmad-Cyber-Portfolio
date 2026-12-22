# Eraser Secure Deletion

Tools: Eraser 6.2 (Windows)

I set up Eraser to wipe the unused space on my drive, and learned from the log why it failed. Topic: data remanence and anti-forensics.

## What Eraser does

Emptying the Recycle Bin doesn't really delete a file. Windows just marks the space as free, and the data sits there until something overwrites it.

Eraser helps you completely remove files you don't need. Whether it's junk or just a file you don't want, it overwrites the data instead of just tossing it into the Recycle Bin. You can also have it erase everything already in the Recycle Bin, which frees up space and gets rid of all the files you don't even want to think about bringing back.

It can also wipe unused disk space, which is where files you deleted earlier are still sitting.

One limit: overwriting is most reliable on traditional hard drives. SSDs move data around internally, so an old copy can survive.

## What I did

I set up an Eraser task to wipe the unused disk space on my C: drive and ran it manually.

## What I found

The task finished "with errors." The log showed the program didn't have the permissions it needed to erase the unused space, so it has to run as administrator to wipe free space.

![Eraser task log with a permissions error](images/eraser-log.jpg)
*Eraser log: the wipe failed without admin rights*

It's also a good reminder to read the log. "Completed" in the status column didn't mean anything had been wiped.

## Takeaway

This works both ways. It's how you properly dispose of sensitive data, and it's also an anti-forensics tool. If an investigator finds Eraser or a similar wiper run on a suspect machine right before an incident, that's a sign someone may have been covering their tracks.

## Media-specific limitations

Overwriting may be appropriate for some magnetic media, but SSD wear leveling, cloud replicas and snapshots can retain inaccessible copies. Select sanitization based on the media type and sensitivity rather than a fixed number of passes.

## Verification

Record asset identity, selected method, completion status and independent verification. Include replicas and backups in retention review. The lab demonstrates a software deletion workflow, not certified sanitization of all media.
