import re,sys
t=open(sys.argv[1],encoding="utf-8").read().split("\n")
secs={};cur="title"
for l in t:
    m=re.match(r"^(\d-\d)\.",l)
    if m: cur=m.group(1); secs[cur]=""; continue
    secs[cur]=secs.get(cur,"")+l+"\n"
tot=0;totnl=0
for k,v in secs.items():
    b=v.strip(); n=len(b.replace("\n","")); nl=len(b)
    if k!="title": tot+=n; totnl+=nl
    print(k,n,"(줄바꿈 포함",nl,")")
print("합계",tot,"줄바꿈 포함",totnl)
