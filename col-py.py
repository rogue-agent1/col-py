#!/usr/bin/env python3
"""Extract or rearrange columns from text."""
import sys,argparse
def main():
    p=argparse.ArgumentParser();p.add_argument("columns",help="Column spec e.g. 1,3,2")
    p.add_argument("file",nargs="?");p.add_argument("-d","--delimiter",default=None);p.add_argument("-o","--output-delimiter",default="\t")
    a=p.parse_args();cols=[int(c)-1 for c in a.columns.split(",")]
    for line in (open(a.file) if a.file else sys.stdin):
        parts=line.rstrip("\n").split(a.delimiter)
        print(a.output_delimiter.join(parts[c] if c<len(parts) else "" for c in cols))
if __name__=="__main__": main()
