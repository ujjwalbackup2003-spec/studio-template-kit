"""Make a copy of every template that uses Google Sans in place of Product Sans."""
import glob, os, sys, zipfile
src, out = sys.argv[1:3]
for f in glob.glob(src + "/*.p?tx"):
    with zipfile.ZipFile(f) as a, zipfile.ZipFile(os.path.join(out, os.path.basename(f)), "w", zipfile.ZIP_DEFLATED) as b:
        for i in a.infolist():
            d = a.read(i.filename)
            if i.filename.endswith(".xml"): d = d.replace(b'typeface="Product Sans" panose="020B0403030502040203"', b'typeface="Google Sans"').replace(b'typeface="Product Sans"', b'typeface="Google Sans"')
            b.writestr(i, d)
