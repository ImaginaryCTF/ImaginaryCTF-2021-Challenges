# Chimaera
**Category:** Forensics
**Difficulty:** Medium
**Author:** Robin_Jadoul

## Description

Hmmm, it clearly says on the tin it's supposed to be a PDF. I don't trust it, though. Can you check it for me?

## Distribution

- `chimaera.pdf`

## Deploy notes

N/A

## Solution

Upon first inspection, looking at the file in a pdf viewer, we can only see a fake flag. Running the file through `strings` shows some odd and unexpected results.

We see strings appear such as `.text`, which would be more likely seen in binary/executable, and filenames with the string `PK`, which in turn would point towards zip files. We also again see some more fake flags.

Digging deeper, and trying things out some things, we conclude this is a polyglot file consisting of 3 file types:

- PDF
- ELF
- ZIP

The flag is split into 3 different parts, each embedded in one of the filetypes.

### The ELF flag

We can see a fake flag in the data segment of the binary, but nothing immediately obvious otherwise. Before we start reverse engineering this, let's just try to run it. This easily gives us the first part of the flag.

### The PDF flag

This part of the flag is hidden in white text, with a 1pt font size in the lower left corner of the page. We could either find this by selecting everything and noticing that something is highlighted there, running the file through some utility like `pdftotext` and seeing the flag there, or potentially by inspecting the streams of the pdf in depth.

### The ZIP flag

Opening the file as a zip archive doesn't give us anything useful. Interestingly enough, we see the original (mostly) pdf is embedded in the archive, but we don't find anything new in there. Besides a fake flag, there doesn't seem to be a lot to be found through regular means.

Going deeper, we can find a local header that is not referenced by the archive's central directory. This is a file that's been compressed with lzma and turns out to have an empty filename.
Extracting and decompressing this gives us the final missing part of our flag.

